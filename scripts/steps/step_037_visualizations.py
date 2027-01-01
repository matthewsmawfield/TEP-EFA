#!/usr/bin/env python3
"""
Flyby TEP Pipeline - Visualization Generator (Step 037)

Generates publication-quality figures for the TEP Earth Flyby Anomaly manuscript:
  - Figure 1: Perigee altitude vs. published velocity anomaly with uncertainties
  - Figure 2: Fitted trajectory-response amplitudes beta_fit across the n=6 S/N-gated set
  - Figure 3: Solar-System PPN gamma closure (canonical sigma=1 & sigma=0 benchmarks vs. Cassini)
  - Figure 4: Terrestrial temporal-well excursion profile psi(h) with archival perigee altitudes
"""

import json
import sys
import time
from pathlib import Path

import matplotlib as mpl
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.patches import Patch
import numpy as np

PROJECT_ROOT = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(PROJECT_ROOT))
from scripts.utils.step_logger import StepLogger

# Blue-grey colour palette for TEP figures
BLUE_GREY_COLORS = {
    'primary_dark': '#1e293b',    # slate-800
    'primary': '#334155',         # slate-700
    'secondary': '#475569',       # slate-600
    'accent': '#64748b',          # slate-500
    'light': '#94a3b8',           # slate-400
    'lighter': '#cbd5e1',         # slate-300
    'highlight': '#2563eb',       # blue-600
    'highlight_light': '#60a5fa', # blue-400
    'background': '#f8fafc',      # slate-50
    'surface': '#ffffff',
    'text': '#0f172a',            # slate-900
    'text_muted': '#64748b',      # slate-500
}

DISPLAY_NAMES = {
    'NEAR': 'NEAR',
    'Galileo_1990': 'Galileo 1990',
    'Galileo_1992': 'Galileo 1992',
    'Cassini': 'Cassini',
    'Rosetta_2005': 'Rosetta 2005',
    'Rosetta_2007': 'Rosetta 2007',
    'Rosetta_2009': 'Rosetta 2009',
    'MESSENGER_2005': 'MESSENGER',
    'Juno': 'Juno',
    'Stardust': 'Stardust',
    'OSIRIS-REx': 'OSIRIS-REx',
    'BepiColombo': 'BepiColombo',
}


def format_mission_name(key: str) -> str:
    return DISPLAY_NAMES.get(key, key.replace('_', ' '))


def set_pub_style(scale=1.0, dpi=300, transparent=False):
    base_font = 11
    plt.rcParams.update({
        'figure.figsize': (10, 6),
        'font.family': 'serif',
        'font.serif': ['Georgia', 'Times New Roman', 'STIXGeneral', 'DejaVu Serif', 'serif'],
        'mathtext.fontset': 'dejavuserif',
        'font.size': base_font * scale,
        'axes.labelsize': (base_font + 1) * scale,
        'axes.titlesize': (base_font + 1.5) * scale,
        'xtick.labelsize': (base_font - 0.5) * scale,
        'ytick.labelsize': (base_font - 0.5) * scale,
        'legend.fontsize': (base_font - 1) * scale,
        'figure.titlesize': (base_font + 3) * scale,
        'figure.dpi': dpi,
        'savefig.dpi': dpi,
        'savefig.transparent': transparent,
        'figure.facecolor': 'white' if not transparent else 'none',
        'axes.facecolor': 'white' if not transparent else 'none',
        'axes.edgecolor': '#475569',
        'axes.labelcolor': '#0f172a',
        'xtick.color': '#475569',
        'ytick.color': '#475569',
        'legend.frameon': True,
        'legend.framealpha': 0.94,
        'legend.facecolor': 'white',
        'legend.edgecolor': '#cbd5e1',
        'savefig.facecolor': 'white' if not transparent else 'none',
        'savefig.edgecolor': 'white' if not transparent else 'none',
        'grid.color': '#cbd5e1',
        'grid.linestyle': '-',
        'grid.linewidth': 0.5,
        'grid.alpha': 0.4,
        'axes.linewidth': 1.0,
        'xtick.major.width': 1.0,
        'ytick.major.width': 1.0,
        'lines.linewidth': 2.0,
        'lines.markersize': 7,
        'text.usetex': False,
        'text.color': '#334155',
    })

    mpl.rcParams['axes.prop_cycle'] = mpl.cycler(color=[
        '#334155', '#64748b', '#2563eb', '#94a3b8', '#475569', '#60a5fa'
    ])


set_pub_style()


def load_pipeline_data(logger=None):
    """Load data from pipeline outputs."""
    results_dir = PROJECT_ROOT / 'results'

    try:
        with open(results_dir / 'step008_fitting_results.json', encoding='utf-8') as f:
            fitting_data = json.load(f)
        with open(results_dir / 'step007_tep_predictions.json', encoding='utf-8') as f:
            predictions_data = json.load(f)
        with open(results_dir / 'step003_archival_flyby_catalog.json', encoding='utf-8') as f:
            catalog_data = json.load(f)
    except (OSError, FileNotFoundError, json.JSONDecodeError) as e:
        if logger:
            logger.error(f"Failed to load pipeline data: {e}")
        return None, None, None

    if logger:
        logger.success("Pipeline data loaded successfully")

    return fitting_data, predictions_data, catalog_data


def generate_altitude_anomaly_figure(fitting_data, predictions_data, catalog_data, output_dir):
    """Generate Figure 1: Perigee altitude vs. published velocity anomaly with error bars."""
    cat_by_name = {fb['mission_name']: fb for fb in catalog_data.get('flybys', [])}

    fig, ax = plt.subplots(figsize=(10.5, 6.4))

    ax.axvline(x=0.0, color=BLUE_GREY_COLORS['light'], linestyle=':', linewidth=1.2, zorder=1)
    ax.axhline(
        y=2500.0,
        color=BLUE_GREY_COLORS['secondary'],
        linestyle='--',
        linewidth=1.5,
        alpha=0.85,
        zorder=1,
    )

    # Carefully tuned non-overlapping label offsets (dx, dy in points) + horizontal alignment
    label_layout = {
        'Galileo_1992': (-10, 14, 'center'),
        'NEAR': (0, 14, 'center'),
        'Juno': (18, -18, 'left'),
        'Galileo_1990': (12, 10, 'left'),
        'Cassini': (-12, 13, 'center'),
        'Rosetta_2005': (12, -4, 'left'),
        'MESSENGER_2005': (14, -14, 'left'),
        'Rosetta_2009': (-14, 11, 'right'),
        'Rosetta_2007': (14, 2, 'left'),
    }

    for name, pred in predictions_data['predictions'].items():
        obs = pred.get('observed', {})
        dv = obs.get('dv_obs_mm_s')
        if dv is None:
            continue
        sigma = obs.get('sigma_mm_s')
        if sigma is None:
            sigma = cat_by_name.get(name, {}).get('published_anomaly_uncertainty_mm_s', 0.0)
        alt_km = float(pred['perigee']['altitude_km'])
        dv_f = float(dv)
        sig_f = float(sigma or 0.0)
        snr = abs(dv_f) / sig_f if sig_f > 0 else 0.0

        if snr > 3.0:
            color = BLUE_GREY_COLORS['highlight']
            marker = 'o'
            ms = 8.0
        elif snr >= 2.0:
            color = BLUE_GREY_COLORS['primary']
            marker = 'D'
            ms = 7.0
        else:
            color = BLUE_GREY_COLORS['accent']
            marker = 's'
            ms = 7.0

        ax.errorbar(
            dv_f,
            alt_km,
            xerr=sig_f,
            fmt=marker,
            markersize=ms,
            color=color,
            ecolor=color,
            elinewidth=1.4,
            capsize=3.5,
            capthick=1.2,
            markeredgecolor=BLUE_GREY_COLORS['primary_dark'],
            markeredgewidth=1.0,
            alpha=0.92,
            zorder=4,
        )

        label = format_mission_name(name)
        dx, dy, ha = label_layout.get(name, (8, 8, 'left'))
        ax.annotate(
            label,
            (dv_f, alt_km),
            xytext=(dx, dy),
            textcoords='offset points',
            fontsize=9.0,
            ha=ha,
            va='center',
            bbox=dict(
                boxstyle='round,pad=0.22',
                facecolor='white',
                edgecolor=BLUE_GREY_COLORS['lighter'],
                alpha=0.92,
            ),
            zorder=5,
        )

    ax.set_xscale('symlog', linthresh=1.0)
    ax.set_yscale('log')
    ax.set_xlim(-13.0, 32.0)
    ax.set_ylim(200.0, 9500.0)

    xticks = [-10, -4, -2, -1, 0, 1, 2, 4, 10, 20]
    ax.set_xticks(xticks)
    ax.set_xticklabels([str(t) for t in xticks])

    ax.set_xlabel(r'Published Velocity Anomaly $\Delta v_{\mathrm{obs}}$ (mm/s, symmetric log scale)', fontsize=12)
    ax.set_ylabel('Perigee Altitude (km, log scale)', fontsize=12)
    ax.grid(True, alpha=0.4, which='major')
    ax.grid(True, alpha=0.2, which='minor')

    legend_handles = [
        Line2D([0], [0], marker='o', color='w', label=r'Firm detections ($\mathrm{S/N} > 3$, $n=4$)',
               markerfacecolor=BLUE_GREY_COLORS['highlight'], markeredgecolor=BLUE_GREY_COLORS['primary_dark'], markersize=8),
        Line2D([0], [0], marker='D', color='w', label=r'Marginal entries ($\mathrm{S/N} \approx 2$, $n=2$)',
               markerfacecolor=BLUE_GREY_COLORS['primary'], markeredgecolor=BLUE_GREY_COLORS['primary_dark'], markersize=7),
        Line2D([0], [0], marker='s', color='w', label=r'Published nulls / bounds ($\mathrm{S/N} < 2$, $n=3$)',
               markerfacecolor=BLUE_GREY_COLORS['accent'], markeredgecolor=BLUE_GREY_COLORS['primary_dark'], markersize=7),
        Line2D([0], [0], color=BLUE_GREY_COLORS['secondary'], linestyle='--', linewidth=1.5,
               label='Characteristic transition altitude (~2,500 km)'),
    ]
    ax.legend(handles=legend_handles, loc='lower right', fontsize=9.5)

    note_text = (
        r"Horizontal bars: published $1\sigma$ uncertainties" + "\n"
        + r"Juno (559 km): $0.00 \pm 1.00$ mm/s $\Delta v_\infty$ bound (Thompson et al. 2014)" + "\n"
        + r"7/7 nonzero entries agree in sign with TEP reference prediction"
    )
    ax.text(
        0.02,
        0.97,
        note_text,
        transform=ax.transAxes,
        fontsize=9.0,
        verticalalignment='top',
        horizontalalignment='left',
        bbox=dict(
            boxstyle='round,pad=0.4',
            facecolor=BLUE_GREY_COLORS['background'],
            edgecolor=BLUE_GREY_COLORS['lighter'],
            alpha=0.94,
        ),
    )

    fig.tight_layout()
    output_file = output_dir / 'step037_figure1_altitude_anomaly.png'
    fig.savefig(output_file, dpi=600, bbox_inches='tight')
    plt.close(fig)
    return output_file


def generate_beta_comparison_figure(fitting_data, output_dir):
    """Generate Figure 2: Fitted trajectory-response amplitudes beta_fit across the n=6 gated set."""
    informative = []
    near_zero_denom = []

    for name, data in fitting_data['individual_fits'].items():
        fit = data.get('fit', {})
        beta_val = fit.get('beta_fitted')
        if beta_val is None or fit.get('excluded'):
            continue
        entry = {
            'key': name,
            'name': format_mission_name(name),
            'beta_1e3': float(beta_val) * 1e3,
            'unc_1e3': float(fit.get('uncertainty', 0.0)) * 1e3,
            'altitude': float(data['perigee']['altitude_km']),
        }
        if entry['beta_1e3'] < 500.0:
            informative.append(entry)
        else:
            near_zero_denom.append(entry)

    informative.sort(key=lambda x: x['altitude'])
    near_zero_denom.sort(key=lambda x: x['altitude'])

    beta_stats = fitting_data['overall_analysis']['beta_statistics']
    weighted_mean_1e3 = float(beta_stats['weighted_mean']) * 1e3
    birge_unc_1e3 = float(beta_stats['inflated_uncertainty']) * 1e3
    re_mean_1e3 = float(beta_stats['random_effects_mean']) * 1e3

    fig, (ax_top, ax_bot) = plt.subplots(
        nrows=2,
        ncols=1,
        figsize=(10.5, 6.8),
        gridspec_kw={'height_ratios': [2.4, 1.05]},
    )

    # --- Top panel: 4 amplitude-informative detections ---
    y_top = np.arange(len(informative))
    betas_top = [f['beta_1e3'] for f in informative]
    uncs_top = [f['unc_1e3'] for f in informative]
    names_top = [f"{f['name']}\n({f['altitude']:.0f} km)" for f in informative]

    ax_top.axvspan(
        weighted_mean_1e3 - birge_unc_1e3,
        weighted_mean_1e3 + birge_unc_1e3,
        color=BLUE_GREY_COLORS['highlight_light'],
        alpha=0.18,
        zorder=1,
        label=rf'Birge-scaled $\pm 1\sigma$ band ($\pm {birge_unc_1e3:.2f}\times 10^{{-3}}$)',
    )
    ax_top.axvline(
        x=weighted_mean_1e3,
        color=BLUE_GREY_COLORS['primary_dark'],
        linestyle='--',
        linewidth=1.8,
        zorder=2,
        label=rf'Inverse-variance pooled mean: $\beta_{{\mathrm{{fit}}}} = {weighted_mean_1e3:.2f}\times 10^{{-3}}$',
    )
    ax_top.axvline(
        x=re_mean_1e3,
        color=BLUE_GREY_COLORS['secondary'],
        linestyle=':',
        linewidth=1.8,
        zorder=2,
        label=rf'Random-effects mean: $\beta_{{\mathrm{{RE}}}} = {re_mean_1e3:.2f}\times 10^{{-3}}$',
    )

    ax_top.barh(
        y_top,
        betas_top,
        xerr=uncs_top,
        height=0.52,
        capsize=4,
        color=BLUE_GREY_COLORS['highlight'],
        edgecolor=BLUE_GREY_COLORS['primary_dark'],
        linewidth=1.2,
        alpha=0.90,
        error_kw=dict(ecolor=BLUE_GREY_COLORS['primary_dark'], lw=1.3),
        zorder=3,
    )

    for idx, (b_val, u_val) in enumerate(zip(betas_top, uncs_top)):
        right_edge = b_val + u_val
        ax_top.text(
            right_edge * 1.05,
            idx,
            rf'${b_val:.2f} \pm {u_val:.2f}$',
            va='center',
            ha='left',
            fontsize=9.5,
            color=BLUE_GREY_COLORS['text'],
            bbox=dict(boxstyle='round,pad=0.16', facecolor='white', edgecolor='none', alpha=0.90),
            zorder=6,
        )

    ax_top.set_xscale('log')
    ax_top.set_xlim(1.0, 150.0)
    ax_top.set_yticks(y_top)
    ax_top.set_yticklabels(names_top, fontsize=10)
    ax_top.invert_yaxis()
    ax_top.set_xlabel(r'Fitted Response Amplitude $\beta_{\mathrm{fit}}$ ($\times 10^{-3}$, log scale)', fontsize=11.5)
    ax_top.set_title('(a) Amplitude-Informative Calibration Detections (n = 4; 99.99999999% of pooled weight)',
                     fontsize=11.5, loc='left', pad=8)
    ax_top.grid(True, alpha=0.35, axis='x', which='both')
    ax_top.legend(loc='lower right', fontsize=9.0)

    # --- Bottom panel: 2 near-zero-denominator marginal entries ---
    y_bot = np.arange(len(near_zero_denom))
    betas_bot = [f['beta_1e3'] for f in near_zero_denom]
    uncs_bot = [f['unc_1e3'] for f in near_zero_denom]
    names_bot = [f"{f['name']}\n({f['altitude']:.0f} km)" for f in near_zero_denom]

    ax_bot.barh(
        y_bot,
        betas_bot,
        xerr=uncs_bot,
        height=0.48,
        capsize=4,
        color=BLUE_GREY_COLORS['light'],
        edgecolor=BLUE_GREY_COLORS['primary_dark'],
        linewidth=1.1,
        alpha=0.88,
        error_kw=dict(ecolor=BLUE_GREY_COLORS['primary_dark'], lw=1.2),
        zorder=3,
    )

    for idx, (b_val, u_val) in enumerate(zip(betas_bot, uncs_bot)):
        right_edge = b_val + u_val
        ax_bot.text(
            right_edge * 1.06,
            idx,
            rf'$({b_val/1e4:.2f} \pm {u_val/1e4:.2f})\times 10^{{4}}$',
            va='center',
            ha='left',
            fontsize=9.5,
            color=BLUE_GREY_COLORS['text'],
        )

    ax_bot.set_xscale('log')
    ax_bot.set_xlim(1.0e3, 1.4e5)
    ax_bot.set_yticks(y_bot)
    ax_bot.set_yticklabels(names_bot, fontsize=10)
    ax_bot.invert_yaxis()
    ax_bot.set_xlabel(r'Unconstrained Ratio $\beta_{\mathrm{fit}}$ ($\times 10^{-3}$, log scale)', fontsize=11.5)
    ax_bot.set_title(
        r'(b) Near-Zero-Denominator Marginal Entries ($\mathrm{S/N} = 2.0$, $n = 2$; reference shift $\approx 0$, pooled weight $< 10^{-10}$)',
        fontsize=11.0,
        loc='left',
        pad=8,
    )
    ax_bot.grid(True, alpha=0.35, axis='x', which='both')

    fig.tight_layout(pad=1.4)
    output_file = output_dir / 'step037_figure2_beta_comparison.png'
    fig.savefig(output_file, dpi=300, bbox_inches='tight')
    plt.close(fig)
    return output_file


def generate_ppn_constraint_figure(fitting_data, output_dir):
    """Generate Figure 3: Solar-System PPN gamma closure vs. Cassini conjunction bound."""
    fits = []
    for name, data in fitting_data['individual_fits'].items():
        fit = data.get('fit', {})
        if fit.get('beta_fitted') is not None and not fit.get('excluded'):
            fits.append({
                'key': name,
                'name': format_mission_name(name),
                'altitude': float(data['perigee']['altitude_km']),
            })
    fits.sort(key=lambda x: x['altitude'])

    cassini_bound = 2.3e-5
    delta_gamma_disf_sigma1 = 4.62e-8   # Paper 0 / §4.6.1a canonical sigma=1 disformal limb (B_0=+1, 1.6 R_sun)
    gamma_dev_sigma0_tb = 4.32e-8       # §4.6.1a historical sigma=0 two-branch benchmark (1.6 R_sun)

    margin_sigma1 = cassini_bound / delta_gamma_disf_sigma1
    margin_sigma0 = cassini_bound / gamma_dev_sigma0_tb

    fig, ax = plt.subplots(figsize=(10.5, 6.4))

    # Plot the 6 S/N-qualified encounters at the canonical sigma=1 disformal limb benchmark across their perigee altitudes
    label_offsets = {
        'Galileo_1992': (14, 0, 'left'),
        'NEAR': (14, 0, 'left'),
        'Galileo_1990': (14, -4, 'left'),
        'Cassini': (14, 4, 'left'),
        'Rosetta_2005': (14, -4, 'left'),
        'MESSENGER_2005': (14, 5, 'left'),
    }

    for entry in fits:
        alt = entry['altitude']
        ax.scatter(
            delta_gamma_disf_sigma1,
            alt,
            s=110,
            color=BLUE_GREY_COLORS['highlight'],
            edgecolors=BLUE_GREY_COLORS['primary_dark'],
            linewidth=1.2,
            alpha=0.92,
            zorder=4,
        )
        dx, dy, ha = label_offsets.get(entry['key'], (12, 0, 'left'))
        ax.annotate(
            f"{entry['name']} ({alt:.0f} km)",
            (delta_gamma_disf_sigma1, alt),
            xytext=(dx, dy),
            textcoords='offset points',
            fontsize=8.8,
            ha=ha,
            va='center',
            bbox=dict(
                boxstyle='round,pad=0.2',
                facecolor='white',
                edgecolor=BLUE_GREY_COLORS['lighter'],
                alpha=0.92,
            ),
            zorder=5,
        )

    # Vertical benchmark & bound lines
    ax.axvline(
        x=delta_gamma_disf_sigma1,
        color=BLUE_GREY_COLORS['highlight'],
        linestyle='--',
        linewidth=2.0,
        zorder=3,
        label=rf'Canonical $\sigma=1$ disformal shift ($B_0=+1$, $1.6\,R_\odot$): $|\delta\gamma_{{\mathrm{{disf}}}}| = 4.62\times 10^{{-8}}$ ({margin_sigma1:.0f}$\times$ margin)',
    )
    ax.axvline(
        x=gamma_dev_sigma0_tb,
        color=BLUE_GREY_COLORS['secondary'],
        linestyle=':',
        linewidth=1.8,
        zorder=2,
        label=rf'Two-branch $\sigma=0$ comparator ($1.6\,R_\odot$): $|\gamma - 1| = 4.32\times 10^{{-8}}$ ({margin_sigma0:.0f}$\times$ margin)',
    )
    ax.axvline(
        x=cassini_bound,
        color=BLUE_GREY_COLORS['primary_dark'],
        linestyle='-',
        linewidth=2.2,
        zorder=3,
        label=r'Cassini conjunction bound: $|\gamma - 1| < 2.3\times 10^{-5}$ (Bertotti et al. 2003)',
    )
    ax.axvspan(
        cassini_bound,
        5.0e-4,
        alpha=0.16,
        color=BLUE_GREY_COLORS['light'],
        zorder=1,
        label='Cassini excluded region',
    )

    ax.set_xscale('log')
    ax.set_yscale('log')
    ax.set_xlim(1.2e-8, 2.5e-4)
    ax.set_ylim(180.0, 5200.0)
    ax.set_xlabel(r'Solar-Conjunction Light-Propagation Deviation $|\gamma_{\mathrm{PPN}} - 1|$ (log scale)', fontsize=12)
    ax.set_ylabel('Flyby Perigee Altitude (km, log scale)', fontsize=12)
    ax.grid(True, alpha=0.4, which='major')
    ax.grid(True, alpha=0.2, which='minor')

    closure_box = (
        "Paper 0 / Sec. 4.6.1a Reciprocal PPN Closure:\n"
        + r"$\bullet$ Conformal slip ($\sigma=1$, $B_{\mathrm{eff}}=0$): $\gamma_{\mathrm{PPN}} - 1 = 0$ identically" + "\n"
        + r"$\bullet$ Disformal shift ($B_0=+1$, $1.6\,R_\odot$): $+4.62\times 10^{-8}$ ($498\times$ margin)" + "\n"
        + r"$\bullet$ Historical $\sigma=0$ two-branch ($1.6\,R_\odot$): $-4.32\times 10^{-8}$ ($532\times$ margin)" + "\n"
        + r"$\bullet$ Flyby $\beta_{\mathrm{fit}}$ projects $S_\oplus$ excursion, not solar charge $S_\Sigma^{(\odot)}$"
    )
    ax.text(
        0.29,
        0.96,
        closure_box,
        transform=ax.transAxes,
        fontsize=8.6,
        verticalalignment='top',
        horizontalalignment='left',
        bbox=dict(
            boxstyle='round,pad=0.45',
            facecolor=BLUE_GREY_COLORS['background'],
            edgecolor=BLUE_GREY_COLORS['lighter'],
            alpha=0.95,
        ),
        zorder=6,
    )

    ax.legend(loc='lower right', fontsize=8.8)

    fig.tight_layout()
    output_file = output_dir / 'step037_figure3_ppn_constraints.png'
    fig.savefig(output_file, dpi=300, bbox_inches='tight')
    plt.close(fig)
    return output_file


def generate_screening_profile_figure(catalog_data, output_dir):
    """Generate Figure 4: Terrestrial temporal-well excursion profile with archival perigee altitudes."""
    psi_surface_1e9 = 3.39   # 3.39 x 10^9 GeV canonical Earth surface well depth
    lambda_tep_km = 4200.0   # GNSS-anchored relaxation scale (km)

    altitudes = np.linspace(0.0, 15000.0, 1000)
    psi_1e9 = psi_surface_1e9 * np.exp(-altitudes / lambda_tep_km)

    cat_by_name = {fb['mission_name']: fb for fb in catalog_data.get('flybys', [])}
    featured_missions = [
        ('Galileo_1992', 'Galileo 1992', 'o', BLUE_GREY_COLORS['highlight']),
        ('NEAR', 'NEAR', 'o', BLUE_GREY_COLORS['highlight']),
        ('Juno', 'Juno', 's', BLUE_GREY_COLORS['accent']),
        ('Galileo_1990', 'Galileo 1990', 'o', BLUE_GREY_COLORS['highlight']),
        ('Cassini', 'Cassini', 'D', BLUE_GREY_COLORS['primary']),
        ('Rosetta_2005', 'Rosetta 2005', 'o', BLUE_GREY_COLORS['highlight']),
        ('Rosetta_2007', 'Rosetta 2007', 's', BLUE_GREY_COLORS['accent']),
    ]

    fig, ax = plt.subplots(figsize=(10.5, 6.4))

    # Zone shading (corrected physical labels: active inner well -> transition -> asymptotic decay)
    ax.axvspan(
        0.0,
        2500.0,
        alpha=0.15,
        color=BLUE_GREY_COLORS['highlight'],
        label='Active inner temporal-well zone (< 2,500 km)',
    )
    ax.axvspan(
        2500.0,
        5000.0,
        alpha=0.10,
        color=BLUE_GREY_COLORS['accent'],
        label='Transition zone (2,500–5,000 km)',
    )
    ax.axvspan(
        5000.0,
        15000.0,
        alpha=0.06,
        color=BLUE_GREY_COLORS['light'],
        label='Asymptotic decay zone (> 5,000 km)',
    )

    ax.plot(
        altitudes,
        psi_1e9,
        linewidth=2.6,
        color=BLUE_GREY_COLORS['primary_dark'],
        label=r'Canonical temporal-well excursion $\psi(h) = \psi_\oplus e^{-h/\lambda_T}$',
        zorder=3,
    )

    ax.axvline(
        x=lambda_tep_km,
        color=BLUE_GREY_COLORS['secondary'],
        linestyle='--',
        linewidth=1.5,
        alpha=0.85,
        label=r'Relaxation length $\lambda_T = 4{,}200$ km ($R_{\mathrm{sol}} \approx 4{,}146$ km)',
        zorder=2,
    )

    # Staggered label positions (x_text_km, y_text_1e9) with leader arrows to avoid crowding below 2000 km
    callout_positions = {
        'Galileo_1992': (1150.0, 4.35),
        'NEAR': (2250.0, 3.65),
        'Juno': (2600.0, 2.85),
        'Galileo_1990': (3250.0, 2.25),
        'Cassini': (3650.0, 1.75),
        'Rosetta_2005': (4300.0, 1.34),
        'Rosetta_2007': (6950.0, 0.96),
    }

    for key, label, marker, color in featured_missions:
        fb = cat_by_name.get(key)
        if not fb:
            continue
        alt = float(fb['perigee_altitude_km'])
        psi_val = psi_surface_1e9 * float(np.exp(-alt / lambda_tep_km))

        ax.vlines(alt, 0.08, psi_val, colors=color, linestyles=':', linewidth=1.1, alpha=0.65, zorder=2)
        ax.scatter(
            alt,
            psi_val,
            s=75,
            marker=marker,
            color=color,
            edgecolors=BLUE_GREY_COLORS['primary_dark'],
            linewidth=1.0,
            zorder=5,
        )

        tx, ty = callout_positions[key]
        ax.annotate(
            f"{label} ({alt:,.0f} km)",
            xy=(alt, psi_val),
            xytext=(tx, ty),
            fontsize=8.8,
            ha='left',
            va='center',
            arrowprops=dict(
                arrowstyle='->',
                color=BLUE_GREY_COLORS['secondary'],
                lw=0.9,
                shrinkA=2,
                shrinkB=4,
            ),
            bbox=dict(
                boxstyle='round,pad=0.2',
                facecolor='white',
                edgecolor=BLUE_GREY_COLORS['lighter'],
                alpha=0.93,
            ),
            zorder=6,
        )

    ax.set_xlim(0.0, 15000.0)
    ax.set_ylim(0.08, 5.5)
    ax.set_yscale('log')
    ax.set_xlabel('Altitude Above Earth Surface h (km)', fontsize=12)
    ax.set_ylabel(r'Temporal-Well Excursion $\psi(h)$ ($\times 10^9$ GeV, log scale)', fontsize=12)
    ax.grid(True, alpha=0.4, which='major')
    ax.grid(True, alpha=0.2, which='minor')
    ax.legend(loc='upper right', fontsize=8.8)

    fig.tight_layout()
    output_file = output_dir / 'step037_figure4_screening_profile.png'
    fig.savefig(output_file, dpi=300, bbox_inches='tight')
    plt.close(fig)
    return output_file


def main():
    """Execute visualization generation."""
    logger = StepLogger("step_037_visualizations", PROJECT_ROOT)
    start_time = time.time()

    logger.header("STEP 037: VISUALIZATION GENERATION")

    results_dir = PROJECT_ROOT / 'results'
    results_dir.mkdir(parents=True, exist_ok=True)

    logger.info(f"Output directory: {results_dir}")
    logger.section("GENERATING PUBLICATION FIGURES")

    try:
        fitting_data, predictions_data, catalog_data = load_pipeline_data(logger)
        if fitting_data is None or predictions_data is None or catalog_data is None:
            logger.error(
                "Missing or invalid step003/step007/step008 JSON outputs. "
                "Run Steps 003, 007, and 008 before Step 037."
            )
            duration = time.time() - start_time
            logger.log_step_summary(duration, "FAILED")
            return 1

        logger.subheader("Figure 1: Altitude vs Anomaly correlation")
        fig1 = generate_altitude_anomaly_figure(fitting_data, predictions_data, catalog_data, results_dir)
        logger.success(f"Generated: {fig1}")
        logger.add_output_file(fig1, "Altitude vs Anomaly figure")

        logger.subheader("Figure 2: Fitted β comparison")
        fig2 = generate_beta_comparison_figure(fitting_data, results_dir)
        logger.success(f"Generated: {fig2}")
        logger.add_output_file(fig2, "Fitted beta comparison figure")

        logger.subheader("Figure 3: PPN constraint analysis")
        fig3 = generate_ppn_constraint_figure(fitting_data, results_dir)
        logger.success(f"Generated: {fig3}")
        logger.add_output_file(fig3, "PPN constraint figure")

        logger.subheader("Figure 4: Temporal screening profile")
        fig4 = generate_screening_profile_figure(catalog_data, results_dir)
        logger.success(f"Generated: {fig4}")
        logger.add_output_file(fig4, "Screening profile figure")

        logger.success("All figures generated successfully")

        duration = time.time() - start_time
        logger.log_step_summary(duration, "SUCCESS")
        return 0

    except Exception as e:
        logger.error(f"Error generating figures: {e}")
        logger.debug(f"Exception type: {type(e).__name__}")
        duration = time.time() - start_time
        logger.log_step_summary(duration, "FAILED")
        return 1


if __name__ == "__main__":
    sys.exit(main())
