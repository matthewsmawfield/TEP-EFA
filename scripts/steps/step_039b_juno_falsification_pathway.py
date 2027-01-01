#!/usr/bin/env python3
"""
Step 039b: Juno Falsification Pathway
=====================================

Computes the β₀ thresholds at which the TEP model's Juno prediction
would drop below observational significance levels.

The Juno flyby (2013-10-09, altitude 559.0 km) is a deterministic
fixed-amplitude warning case: the TEP model predicts a positive Δv at
universal β while the sensitivity-limited trajectory-reconstruction
bound is 0.0 ± 1.0 mm/s (Thompson, Abrahamson, Ardalan & Bordi 2014,
AAS 14-435, Adv. Astronaut. Sci. 152, 3229–3242; distinct from raw 60-s
X/Ka-band carrier Doppler point precision of 0.02 mm/s).

This script computes:
  1. β thresholds for 1σ, 2σ, and 3σ consistency with the null
  2. The tension metric at the current fitted β
  3. The β interval where TEP would be falsified by the Juno null

Output: results/step039b_juno_falsification_bounds.json
"""

import json
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

from scripts.utils.physics import R_EARTH
from scripts.utils.step_logger import StepLogger


def load_json(path: Path) -> dict:
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def compute_beta_threshold(dv_ref: float, beta_ref: float, target_dv: float) -> float:
    """
    Compute the β at which dv_tep = target_dv, given the reference.
    Scaling law: dv ∝ β (canonical linear response).
    """
    if dv_ref <= 0 or target_dv <= 0:
        return float("inf")
    return beta_ref * (target_dv / dv_ref)


def main():
    logger = StepLogger("step_039b_juno_falsification_pathway", PROJECT_ROOT)
    logger.header("STEP 039B: JUNO FALSIFICATION PATHWAY")

    results_dir = PROJECT_ROOT / "results"
    out_path = results_dir / "step039b_juno_falsification_bounds.json"

    # ------------------------------------------------------------------
    # Load prerequisite results
    # ------------------------------------------------------------------
    step007 = load_json(results_dir / "step007_tep_predictions.json")
    step008 = load_json(results_dir / "step008_fitting_results.json")

    juno_pred = step007["predictions"]["Juno"]
    juno_tep = juno_pred["tep_predictions"]
    dv_tep_ref = juno_tep["dv_tep_mm_s"]  # at beta_ref = 1e-4
    beta_ref = juno_tep["beta_reference"]
    altitude_km = juno_pred["perigee"]["altitude_km"]
    r_perigee_m = R_EARTH + altitude_km * 1e3

    # Observed asymptotic Δv_∞ reconstruction bound (Thompson et al. 2014; 0.02 mm/s is per-point 60-s Doppler precision)
    dv_obs = juno_pred["observed"]["dv_obs_mm_s"]  # 0.0
    sigma_obs = juno_pred["observed"]["sigma_mm_s"]  # 1.0

    # Current fitted β
    beta_stats = step008["overall_analysis"]["beta_statistics"]
    beta_weighted = beta_stats["weighted_mean"]
    beta_uncertainty = beta_stats["inflated_uncertainty"]
    dv_re = dv_tep_ref * beta_stats["random_effects_mean"] / beta_ref
    # ------------------------------------------------------------------
    # Compute falsification thresholds
    # ------------------------------------------------------------------
    scale_exponent = 1.0  # canonical linear response

    # At current β
    dv_current = dv_tep_ref * (beta_weighted / beta_ref) ** scale_exponent
    sigma_pred_se = dv_current * (beta_uncertainty / beta_weighted)
    re_pred_unc = beta_stats.get("random_effects_prediction_uncertainty", beta_uncertainty)
    sigma_pred_re = dv_current * (re_pred_unc / beta_weighted)
    sigma_total = (sigma_obs ** 2 + sigma_pred_se ** 2) ** 0.5
    sigma_total_re = (sigma_obs ** 2 + sigma_pred_re ** 2) ** 0.5
    tension_sigma_current = abs(dv_current - dv_obs) / sigma_total if sigma_total > 0 else float("inf")
    tension_sigma_obs_only = abs(dv_current - dv_obs) / sigma_obs if sigma_obs > 0 else float("inf")
    tension_sigma_re_pred = abs(dv_re - dv_obs) / sigma_total_re if sigma_total_re > 0 else float("inf")

    # β thresholds for consistency with null at 1σ, 2σ, 3σ
    thresholds = {}
    for nsigma in [1, 2, 3]:
        target_dv = nsigma * sigma_total
        beta_thresh = compute_beta_threshold(dv_tep_ref, beta_ref, target_dv)
        dv_at_thresh = dv_tep_ref * (beta_thresh / beta_ref) ** scale_exponent

        # Sign-gated threshold (conservative: require prediction < nsigma * sigma_total)
        falsified = beta_weighted > beta_thresh

        thresholds[f"{nsigma}sigma"] = {
            "target_dv_mm_s": round(target_dv, 4),
            "target_dv_obs_only_mm_s": round(nsigma * sigma_obs, 4),
            "beta_threshold": round(beta_thresh, 6),
            "dv_at_threshold_mm_s": round(dv_at_thresh, 4),
            "current_beta_exceeds_threshold": bool(falsified),
            "tension_at_current_beta_sigma": round(tension_sigma_current, 2)
            if falsified else None,
            "tension_obs_only_sigma": round(tension_sigma_obs_only, 2),
            "tension_with_between_flyby_tau_sigma": round(tension_sigma_re_pred, 2),
        }

    # ------------------------------------------------------------------
    # β interval where TEP is falsified by Juno null
    # ------------------------------------------------------------------
    beta_falsified_upper = thresholds["3sigma"]["beta_threshold"]
    beta_falsified_fraction = beta_weighted / beta_falsified_upper

    # If current β is above the 3σ threshold, TEP is in tension
    raw_pooled_tension = beta_weighted > beta_falsified_upper

    # ------------------------------------------------------------------
    # Compute what β would be needed to explain the *upper bound* as TEP
    # (i.e., treat sigma_obs = 1.0 mm/s as a 1σ TEP detection)
    # ------------------------------------------------------------------
    beta_explain_1sigma = compute_beta_threshold(dv_tep_ref, beta_ref, sigma_obs)
    beta_explain_2sigma = compute_beta_threshold(dv_tep_ref, beta_ref, 2 * sigma_obs)

    # If orbit determination retains fraction f of the raw signal, it also
    # scales its amplitude uncertainty by f. Solve |f dv| <= n sigma_total.
    if dv_obs != 0 or sigma_obs <= 0:
        raise ValueError("The recovery calculation assumes a zero-centred bound")
    def max_retained(dv, se, n):
        denom = dv**2 - (n * se)**2
        return min(1.0, n*sigma_obs/denom**0.5) if denom > 0 else 1.0

    output = {
        "maximum_retained_fraction_for_null": {
            str(n): {"pooled": max_retained(dv_current, sigma_pred_se, n),
                     "random_effects": max_retained(dv_re, sigma_pred_re, n)}
            for n in (1, 2, 3)
        },
        "spacecraft": "Juno",
        "flyby_date": "2013-10-09",
        "altitude_km": altitude_km,
        "perigee_radius_m": round(r_perigee_m, 1),
        "observed": {
            "dv_obs_mm_s": dv_obs,
            "sigma_mm_s": sigma_obs,
        },
        "reference_prediction": {
            "dv_tep_ref_mm_s": round(dv_tep_ref, 6),
            "beta_ref": beta_ref,
        },
        "current_fitted_beta": {
            "beta_weighted": round(beta_weighted, 6),
            "beta_uncertainty": round(beta_uncertainty, 6),
            "dv_prediction_mm_s": round(dv_current, 4),
            "random_effects_prediction_mm_s": round(dv_re, 5),
            "sigma_pred_se_mm_s": round(sigma_pred_se, 4),
            "sigma_total_mm_s": round(sigma_total, 4),
            "sigma_total_with_between_flyby_tau_mm_s": round(sigma_total_re, 4),
            "tension_sigma": round(tension_sigma_current, 2),
            "tension_with_between_flyby_tau_sigma": round(tension_sigma_re_pred, 2),
            "tension_obs_only_sigma": round(tension_sigma_obs_only, 2),
        },
        "falsification_thresholds": thresholds,
        "falsification_assessment": {
            "raw_pooled_tension_at_3sigma": bool(raw_pooled_tension),
            "raw_random_effects_tension_at_3sigma": bool(tension_sigma_re_pred > 3.0),
            "raw_compatible_interval": {
                "upper_bound": round(beta_falsified_upper, 6),
                "current_beta_fraction_of_threshold": round(beta_falsified_fraction, 2),
            },
            "beta_at_observational_bounds": {
                "beta_at_1sigma": round(beta_explain_1sigma, 6),
                "beta_at_2sigma": round(beta_explain_2sigma, 6),
            },
            "interpretation": (
                f"Raw fixed-effect prediction {dv_current:+.4f} mm/s ({tension_sigma_current:.2f}σ with Birge scaling). "
                f"Random-effects prediction {dv_re:+.4f} mm/s ({tension_sigma_re_pred:.2f}σ including between-flyby scatter). "
                "Both comparisons precede tracking-gap and orbit-determination corrections."
            ),
        },
        "notes": [
            "Scaling law: dv_tep ∝ β (canonical linear response from Step 008).",
            "Falsification requires independent minimal-OD reanalysis with TEP-inclusive force modeling.",
            "OD survival factors (F_OD) are withheld until mission OD configuration data are available.",
            "These bounds use the primary-source asymptotic Δv_∞ trajectory-reconstruction nondetection (0.0 ± 1.0 mm/s; Thompson et al. 2014, AAS 14-435, Adv. Astronaut. Sci. 152, 3229–3242) following post-perigee safe-mode entry, distinct from raw 60-s X/Ka-band carrier Doppler point precision (0.02 mm/s).",
        ],
    }

    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(output, f, indent=2)

    logger.info(f"✓ Saved Juno falsification bounds to: {out_path}")
    logger.info(f"  Current β = {beta_weighted:.4e} → Juno prediction = {dv_current:.3f} mm/s")
    logger.info(f"  Tension = {tension_sigma_current:.1f}σ vs published null")
    logger.info(f"  3σ raw tension for β > {beta_falsified_upper:.4e}")
    logger.info(f"  Raw Juno residual exceeds 3σ: {raw_pooled_tension}")

    logger.success("STEP 039B COMPLETE")
    return 0


if __name__ == "__main__":
    sys.exit(main())
