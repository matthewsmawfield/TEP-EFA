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
