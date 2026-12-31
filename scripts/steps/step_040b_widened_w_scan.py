#!/usr/bin/env python3
"""
Step 040b: Widened cosmographic weight scan
===========================================

Extends the Step 040 exploratory CMB-frame weight scan from [-2, +2] to
[-10, +10] and prices the maximum absolute correlation against a
grid-rescanning permutation null.

Input:  results/step040_cosmographic_shear.json
Output: results/step040b_widened_w_scan.json
"""

import json
import sys
from pathlib import Path

import numpy as np

PROJECT_ROOT = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

from scripts.utils.step_logger import StepLogger

W_MIN = -10.0
W_MAX = 10.0
N_GRID = 801
N_PERMUTATIONS = 20000
RANDOM_SEED = 42


def scan_max_abs_weighted_combination(sc_cmb_cos, earth_cmb_proj, ratios, wgrid):
    """Return (max |r|, best w, r at best w) for E = SC-CMB + w Earth-CMB/30."""
    sc = np.asarray(sc_cmb_cos, dtype=float)
    earth = np.asarray(earth_cmb_proj, dtype=float)
    y = np.asarray(ratios, dtype=float)
    mask = np.isfinite(sc) & np.isfinite(earth) & np.isfinite(y)
    sc, earth, y = sc[mask], earth[mask], y[mask]
    if len(y) < 3:
        return 0.0, 0.0, 0.0

    base = earth / 30.0
    e_matrix = sc[None, :] + wgrid[:, None] * base[None, :]
    e_centered = e_matrix - e_matrix.mean(axis=1, keepdims=True)
    y_centered = y - y.mean()
    denominator = np.sqrt((e_centered * e_centered).sum(axis=1) * (y_centered * y_centered).sum())
    with np.errstate(divide="ignore", invalid="ignore", over="ignore"):
        correlations = (e_centered @ y_centered) / denominator
    correlations = np.nan_to_num(correlations, nan=0.0, posinf=0.0, neginf=0.0)
    index = int(np.argmax(np.abs(correlations)))
    return float(abs(correlations[index])), float(wgrid[index]), float(correlations[index])


def main():
    logger = StepLogger("step_040b_widened_w_scan", PROJECT_ROOT)
    logger.header("STEP 040B: WIDENED COSMOGRAPHIC WEIGHT SCAN")

    in_path = PROJECT_ROOT / "results" / "step040_cosmographic_shear.json"
    out_path = PROJECT_ROOT / "results" / "step040b_widened_w_scan.json"
    with open(in_path, "r", encoding="utf-8") as f:
        step040 = json.load(f)

    rows = [
        row for row in step040.get("flyby_results", [])
        if row.get("ratio_obs_pred") is not None and np.isfinite(row.get("ratio_obs_pred"))
    ]
    if len(rows) < 3:
        raise RuntimeError("Step 040b requires at least three usable Step 040 ratio rows")

    sc_cmb_cos = [row["sc_cmb_cos_theta"] for row in rows]
    earth_cmb_proj = [row["earth_orbital_cmb_proj_kms"] for row in rows]
    ratios = np.asarray([row["ratio_obs_pred"] for row in rows], dtype=float)
    wgrid = np.linspace(W_MIN, W_MAX, N_GRID)

    observed_max, best_w, best_r = scan_max_abs_weighted_combination(
        sc_cmb_cos, earth_cmb_proj, ratios, wgrid
    )

    rng = np.random.default_rng(RANDOM_SEED)
    null_max = np.empty(N_PERMUTATIONS, dtype=float)
    exceedances = 0
    for i in range(N_PERMUTATIONS):
        permuted = rng.permutation(ratios)
        null_max[i], _w, _r = scan_max_abs_weighted_combination(
            sc_cmb_cos, earth_cmb_proj, permuted, wgrid
        )
        if null_max[i] >= observed_max - 1e-15:
            exceedances += 1

    # Keep the selected weight fixed to isolate the leverage of small denominators.
    index = np.asarray(sc_cmb_cos) + best_w * np.asarray(earth_cmb_proj)/30
    influence = {}
    for omitted in [[r["mission"]] for r in rows] + [["Cassini", "MESSENGER_2005"]]:
        keep = np.array([r['mission'] not in omitted for r in rows])
        influence[','.join(omitted)] = float(np.corrcoef(index[keep], ratios[keep])[0,1])

    output = {
        "fixed_weight_r_after_omission": influence,
        "scan_range": [int(W_MIN), int(W_MAX)],
        "n_grid": N_GRID,
        "observed_max_abs_r": observed_max,
        "best_w": best_w,
        "r_at_best": best_r,
        "n_permutations": N_PERMUTATIONS,
        "permutation_p": (exceedances + 1.0) / (N_PERMUTATIONS + 1.0),
        "null_median": float(np.median(null_max)),
        "null_p95": float(np.quantile(null_max, 0.95)),
        "null_p99": float(np.quantile(null_max, 0.99)),
    }

    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(output, f, indent=2)

    logger.info(f"✓ Saved widened scan to: {out_path}")
    logger.info(f"  Interior optimum: w = {best_w:.2f}, r = {best_r:.6f}")
    logger.info(f"  Grid-rescanning permutation p = {output['permutation_p']:.6f}")
    logger.success("STEP 040B COMPLETE")
    return 0


if __name__ == "__main__":
    sys.exit(main())
