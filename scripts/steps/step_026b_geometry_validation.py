"""Reconstruct asymptotes on separate arcs. Stress-test sign, integration and spacecraft holdouts."""
from pathlib import Path
import sys
import json
import numpy as np

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from scripts.steps import step_007_tep_model as core
from scripts.steps.step_026_stable_model_comparison import StableModelComparison


def asymptote(position, velocity):
    """Direction of motion at infinity, using the sign of radial velocity to select the branch."""
    h = np.cross(position, velocity)
    eccentricity = np.cross(velocity, h)/398600.4418 - position/np.linalg.norm(position)
    e = np.linalg.norm(eccentricity)
    if e <= 1 or np.dot(position, velocity) == 0:
        raise ValueError('A non-apsidal hyperbolic state is required')
    u = eccentricity/e
    w = np.cross(h/np.linalg.norm(h), u)
    direction = (-np.sign(position@velocity)*u + np.sqrt(e*e-1)*w)/e
    return float(np.degrees(np.arcsin(direction[2])))


def audit_geometry(series):
    r = np.stack([series['sc_r'+axis+'_km'] for axis in 'xyz'], axis=1)
    v = np.stack([series['v'+axis+'_km_s'] for axis in 'xyz'], axis=1)
    hours = np.array(series['hours_from_perigee'])
    checks = []
    for h in (0.5, 1, 2, 4):
        idx = [int(np.argmin(abs(hours-target))) for target in (-h, h)]
        if any(abs(hours[i]-t) > .05 or np.sign(r[i]@v[i]) != np.sign(t) for i,t in zip(idx,(-h,h))):
            raise ValueError('Trajectory does not bracket target times')
        a,b = [asymptote(r[i],v[i]) for i in idx]
        checks.append(dict(hours=h, incoming=a, outgoing=b,
                           asymmetry=float(np.cos(np.deg2rad(a))-np.cos(np.deg2rad(b)))))
    return checks


def main():
    def read(name):
        return json.loads((ROOT/'results'/name).read_text())
    series = read('step038_trajectory_series.json')['missions']
    predictions = read('step007_tep_predictions.json')['predictions']
    fit = StableModelComparison(None)
    rows = fit.load_full_catalog()['full_catalog_flybys']
    model = core.TEPTemporalTopologyModel(beta=1e-4)
    evidence = {}
    cases = {key: [] for key in ('perigee','states','independent_arcs','integrated','geocentric_speed','no_plasma_core')}
    for row in rows:
        name = row['name']
        pred = predictions[name]
        g = pred['geometry']
        data = pred['tep_predictions']
        plasma = data['geometry_envelope']
        checks = audit_geometry(series[name])
        _, _, arc, _, _ = core._declinations_from_horizons_raw(name, g['flyby_date'])
        evidence[name] = {'arcs':checks, 'catalogue_asymmetry':g['cos_dec_asymmetry'],
                          'cmb_speed_km_s':data['cmb_speed_km_s'],
                          'alignment':data['cmb_direction_cosine'], 'factor':data['disformal_factor']}
        for case, target in cases.items():
            geo = dict(g, ephemeris=arc)
            if case == 'states':
                state = g['state_vectors'][name]
                geo.update(v_perigee_m_s=1000*state['speed_km_s'], altitude_km=state['altitude_km'],
                           perigee_latitude_rad=float(np.deg2rad(state['dec_deg'])))
            if case in ('independent_arcs', 'states'):
                geo['cos_dec_asymmetry'] = checks[2]['asymmetry']
            grad = model.tep_velocity_shift(geo, plasma, integrate=case=='integrated', gradient_only=True)
            factor = model._geometry_context(geo, plasma)['s_disf']
            if case == 'geocentric_speed':
                factor = core.disformal_envelope_factor(geo['v_perigee_m_s'], geo['cos_dec_asymmetry'])
            if case == 'no_plasma_core':
                grad /= plasma['f_plasma_core']
            target.append(dict(row, dv_grad_base=grad, dv_disf_base=grad*(factor-1),
                               dv_pred_base=grad*factor, cos_asymmetry=geo['cos_dec_asymmetry']))
    summaries = {}
    for name, cohort in cases.items():
        result = fit.fractional_floor_model_comparison(cohort)
        hold = fit.fractional_leave_one_out(cohort, group_missions=True)
        summaries[name] = dict(flexible=result['fitted_parameters']['TEP_flexible'],
            fractional_scatter=result['amplitude_heterogeneity']['cv_amp'],
            bic={k:v['BIC'] for k,v in result['information_criteria'].items()},
            shared_holdout=fit.fractional_leave_one_out(cohort, group_missions=True, shared=True),
            folds=hold['folds'],
            spacecraft_scores=hold['sum_log_score'],
            galileo={k:v for k,v in hold['folds'].items() if k.startswith('Galileo')})
    path = ROOT/'results/step026b_geometry_validation.json'
    # Compare sign constraints at identical training scatter. Keep both Galileo rows blind.
    sign_tests = {}
    for group in ['all'] + sorted({r['name'].split('_')[0] for r in rows}):
        train = [row for row in rows if row['name'].split('_')[0] != group]
        fits = fit.component_sensitivity(train)
        sign_tests[group] = {}
        for model_name, fitted in fits.items():
            c = fitted['coefficients']
            def predict(row):
                if model_name.startswith('nominal'):
                    mu = c[0]*row['dv_pred_base']
                else:
                    mu = c[0]*row['dv_grad_base']
                    if not model_name.startswith('gradient'):
                        mu += c[1]*row['dv_disf_base']
                return mu + (c[-1] if model_name.endswith('_offset') else 0.)
            sign_tests[group][model_name] = dict(**fitted, omitted_mm_s={
                row['name']:predict(row) for row in rows if row not in train})
    from scipy.stats import spearmanr
    ranks = {}
    for label, subset in [('published', rows), ('nonzero', [row for row in rows if row['dv_obs'] != 0])]:
        for term in ['cos_asymmetry', 'dv_pred_base']:
            rho, p = spearmanr([abs(row[term]) for row in subset], [abs(row['dv_obs']) for row in subset])
            ranks[label+'_'+term] = dict(n=len(subset), rho=float(rho), p=float(p))
    path.write_text(json.dumps(dict(geometry=evidence, cases=summaries, ranks=ranks, sign_tests=sign_tests), indent=2, allow_nan=False)+'\n')


if __name__ == '__main__':
    main()
