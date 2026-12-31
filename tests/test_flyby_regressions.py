from pathlib import Path
import importlib.util
import sys
import numpy as np
import pytest
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / 'scripts/steps'))
def load(stem):
    spec = importlib.util.spec_from_file_location(stem, ROOT / 'scripts/steps' / (stem + '.py'))
    module = importlib.util.module_from_spec(spec)
    sys.modules[stem] = module
    spec.loader.exec_module(module)
    return module

m = load('step_026_stable_model_comparison')
v = load('step_038_extract_3d_vectors')

def test_negative_zero_declination_preserves_hemisphere():
    assert v.parse_dms('-00 24 38.7') == pytest.approx(-0.41075, abs=1e-6)
    assert v.parse_dms('-00 30 00') == pytest.approx(-.5)
    assert v.parse_dms('+00 30 00') == pytest.approx(.5)
    assert v.parse_dms('-01 30 00') == pytest.approx(-1.5)


def test_step038_trajectory_has_no_negative_zero_velocity_spikes():
    import json
    traj_path = ROOT / 'results' / 'step038_trajectory_series.json'
    traj = json.loads(traj_path.read_text())
    missions = traj['missions']
    assert len(missions) == 12
    for name, d in missions.items():
        spd = np.sqrt(
            np.asarray(d['vx_km_s'])**2
            + np.asarray(d['vy_km_s'])**2
            + np.asarray(d['vz_km_s'])**2
        )
        assert float(np.max(spd)) < 20.0, f"{name} has phantom speed spike {np.max(spd):.2f} km/s"
    assert float(np.max(np.sqrt(
        np.asarray(missions['OSIRIS-REx']['vx_km_s'])**2
        + np.asarray(missions['OSIRIS-REx']['vy_km_s'])**2
        + np.asarray(missions['OSIRIS-REx']['vz_km_s'])**2
    ))) == pytest.approx(8.52, abs=0.05)

def test_anderson_speed_weight_and_zero_offset():
    model=m.StableModelComparison(None)
    rows=[dict(vinf_km_s=s,cos_asymmetry=a,dv_obs=3.099*s*a,dv_unc=.1)
          for s,a in [(4,.2),(8,.2),(16,-.1),(6,.0)]]
    amplitude,offset,ll=model.fit_anderson(rows)
    assert amplitude == pytest.approx(3.099)
    assert offset == 0
    assert np.isfinite(ll)
    with pytest.raises(ValueError):model.log_likelihood_anderson(rows,amplitude,B=1)


def test_pooled_estimators_and_juno():
    import json
    data = json.loads((ROOT / 'results/step008_fitting_results.json').read_text())
    fits = [v['fit'] for v in data['individual_fits'].values()
            if v['fit']['beta_fitted'] is not None and not v['fit']['excluded']]
    x = np.array([f['beta_fitted'] for f in fits])
    w = np.array([f['uncertainty'] ** -2 for f in fits])
    mean = np.average(x, weights=w)
    q = np.dot(w, (x - mean)**2)
    df = len(x) - 1
    stats = data['overall_analysis']['beta_statistics']
    assert stats['weighted_uncertainty'] == pytest.approx(w.sum()**-0.5)
    assert data['beta'] == pytest.approx(mean)
    assert data['uncertainty'] == pytest.approx(np.sqrt(max(1, q/df)/w.sum()))
    tau2 = max(0, (q-df)/(w.sum()-w.dot(w)/w.sum()))
    wr = 1/(1/w+tau2)
    assert stats['random_effects_mean'] == pytest.approx(np.average(x, weights=wr))
    assert stats['random_effects_uncertainty'] == pytest.approx(wr.sum()**-0.5)
    j = json.loads(next((ROOT / 'results').glob('step039b*json')).read_text())
    current = j['current_fitted_beta']
    assert current['random_effects_prediction_mm_s'] == pytest.approx(
        current['dv_prediction_mm_s'] * stats['random_effects_mean']/mean, abs=0.0001)


def test_shared_beta_covariance():
    import json
    data = json.loads((ROOT / 'results/step039_flyby_prediction_table.json').read_text())
    score = data['full_catalog_raw_likelihood']
    rows = score['per_flyby']
    y = np.array([r['observed'] for r in rows])
    residual = np.array([r['tep_residual'] for r in rows])
    u = (y-residual)*data['metadata']['rel_unc_raw']
    precision = np.diag([r['sigma_obs']**-2 for r in rows])
    v = precision @ u
    precision -= np.outer(v, v)/(1+u@v)
    assert score['shared_beta_sensitivity']['delta_log_score'] == pytest.approx(
        (y@precision@y - residual@precision@residual)/2)


def test_juno_reference_and_catalogue_classes():
    import json
    results = ROOT / 'results'
    def read(name):
        return json.loads((results / name).read_text())
    rows = read('step039_flyby_prediction_table.json')['rows']
    juno = next(r for r in rows if r['flyby'] == 'Juno')
    tracking = read('step030_juno_dsn_reanalysis.json')
    if tracking['status'] == 'no_perigee_window_trk':
        assert tracking['raw_reference_mm_s'] == pytest.approx(juno['raw_tep_prediction_mm_s'])
        assert tracking['raw_classification'] == juno['raw_classification_uncertainty_aware']
        assert tracking['reference_geometry'] == read('step007_tep_predictions.json')['predictions']['Juno']['perigee']
    report = read('step036_final_report.json')
    summary = report['summary']['conclusion']
    assert summary['n_null_results'] == len(summary['published_nulls_or_bounds']) == 3
    assert not set(summary['no_public_anomaly_report']).intersection(summary['published_nulls_or_bounds'])


def test_flexible_fit_recovers_beta_above_old_ceiling():
    rows = [dict(dv_grad_base=x, dv_disf_base=y, dv_unc=.1,
                 dv_obs=120*(x-2.3*y)+.015)
            for x,y in [(.2,.03),(.01,-.002),(.09,.01),(-.02,.04)]]
    beta, ratio, offset, _ = m.StableModelComparison(None).fit_tep_flexible(rows)
    assert (beta, ratio, offset) == pytest.approx((.012, -2.3, .015))


def test_fractional_fit_normalization_and_scale():
    model = m.StableModelComparison(None)
    rows = model.load_full_catalog()['full_catalog_flybys']
    fit = model.fractional_floor_model_comparison(rows)
    cv = fit['amplitude_heterogeneity']['cv_amp']
    x = np.array([r['dv_pred_base'] for r in rows])
    y = np.array([r['dv_obs'] for r in rows])
    sigma = np.array([r['dv_unc'] for r in rows])
    beta = fit['fitted_parameters']['TEP_restricted']['beta']
    def score(b):
        mu = x*b/1e-4
        var = sigma**2 + (cv*mu)**2
        return -.5*np.sum(np.log(2*np.pi*var)+(mu-y)**2/var)
    assert score(beta) == pytest.approx(fit['log_likelihoods']['TEP_restricted'])
    assert score(beta) > max(score(beta*k) for k in (.999,1.001))
    scaled = [{**r, **{key: r[key]*.01 for key in ('dv_pred_base','dv_grad_base','dv_disf_base')}} for r in rows]
    assert model.fractional_floor_model_comparison(scaled)['log_likelihoods'] == pytest.approx(fit['log_likelihoods'])


def test_omitted_observation_does_not_change_prediction():
    model = m.StableModelComparison(None)
    rows = model.load_full_catalog()['full_catalog_flybys']
    name = rows[0]['name']
    before = model.fractional_leave_one_out(rows)['folds'][name]
    rows[0]['dv_obs'] += 1
    after = model.fractional_leave_one_out(rows)['folds'][name]
    assert before['training_cv'] == after['training_cv']
    assert before['prediction_mm_s'] == after['prediction_mm_s']
    assert before['log_score'] != after['log_score']


def test_component_constraints_and_mission_holdout():
    import json
    data = json.loads((ROOT / 'results/step026_stable_model_comparison.json').read_text())
    block = data['full_catalog_model_comparison']
    fits = block['component_sensitivity']
    def ll(k):
        return fits[k]['log_likelihood']
    assert ll('signed_offset') == pytest.approx(block['log_likelihoods']['TEP_flexible'])
    assert ll('nominal') == pytest.approx(block['log_likelihoods']['TEP_restricted'])
    for suffix in ['', '_offset']:
        assert fits['nonnegative'+suffix]['coefficients'][1] >= 0
        assert ll('signed'+suffix) >= ll('nonnegative'+suffix)-1e-6
        assert ll('nonnegative'+suffix) >= ll('gradient'+suffix)-1e-6
    folds = block['leave_mission_out']['folds']
    assert set(folds) == set(block['included_flybys'])
    for name, fold in folds.items():
        required = {k for k in folds if k.split('_')[0] != name.split('_')[0]}
        assert set(fold['training_names']) == required


def test_claim_consistency_and_table_sequence():
    audit_mod = load('step_027_claim_consistency_audit')
    auditor = audit_mod.ClaimConsistencyAuditor(ROOT)
    assert auditor.run_all_audits() is True, f"Step 027 violations: {auditor.violations}"

