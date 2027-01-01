# Temporal Equivalence Principle: Clock-Sector Response in the Earth Flyby Anomaly
**Matthew Lukin Smawfield**
Version: v0.8 (Yogyakarta)
First published: 17 May 2026
Last updated: 1 January 2027
DOI: 10.5281/zenodo.19454862

---

## Abstract

Twelve Earth gravity assist flybys spanning nine spacecraft are analyzed within the Temporal Equivalence Principle (TEP) framework. TEP posits that proper time is governed by a dynamical scalar field $\phi$; all non-gravitational matter couples universally to Paper 0's canonical $\sigma = 1$ reciprocal matter metric $\tilde{g}_{\mu\nu} = -A_{\rm loc}^2(u_{\rm grav})U_\mu U_\nu + A_{\rm loc}^{-2}(u_{\rm grav})A_{\rm sp}^2(u_{\rm drift})\Pi_{\mu\nu} + B_{\rm eff}(\phi,X)[\nabla_\mu\phi\nabla_\nu\phi - (U\cdot\nabla\phi)^2 U_\mu U_\nu]$ through the conformal factor $A(\phi) = \exp(\beta_A\phi/M_{\rm Pl})$ with $\beta_A = -1$. Under Paper 0's amplitude–shear split, the Earth-vicinity Temporal Shear is strongly screened by the two-body kinetic operator, so the flyby anomaly cannot be a shear-force effect. The candidate mechanism is instead the clock sector: highly asymmetric, fast hyperbolic flybys accumulate rapid proper-time offsets at perigee through the unsuppressed amplitude channel $S_A$, which orbit-determination codes — reconstructing velocities under an assumed GR time standard — misread as $\Delta V$ discontinuities wherever the tracking link references the spacecraft's own time standard. The channel analysis performed here shows the term survives only in clock-carrying observables (one-way, non-coherent, or regenerative-ranging links and onboard-clock telemetry — including archived DSN `TRK-2-34` one-way `F1` USO-referenced Doppler passes during station acquisition and handover windows); in the coherent-transponder class assigned to the published catalogue from the literature, the transponder endpoint cancels it identically, so on that classification the catalogue anomalies are not produced by the clock sector in the measured observable (encounter-specific tracking modes remain to be checked) — the mechanism's claim is instead a falsifiable clock-carrying prediction whose m/s-scale raw amplitude is conditional on the adopted profile and the Juno null and Galileo eccentric-orbit clock constraints in Sections 5.7a and 5.10. The fitted response profile $S_\oplus(r)$ is accordingly reinterpreted as the clock-sector amplitude calibration, with the characteristic terrestrial field scale $R_{\rm sol} = R_T(M_\oplus) = (3M_\oplus/4\pi\rho_T)^{1/3} \approx 4146\text{ km}$ for $\rho_T \approx 20\text{ g cm}^{-3}$. Since the UCD calibration of $\rho_T$ descends from the GNSS coherence-length measurement, this terrestrial length scale is a single shared input rather than an independent validation.

The accumulated proper-time offset manifests as an apparent velocity discontinuity in GR-based orbit reconstruction — a clock-sector artefact misread as ΔV without an unmodeled force — in the measurement classes that carry the spacecraft's own time standard. The non-radial component of the offset integral, modulated by Earth's oblateness (J2, J3, J4), trajectory asymmetry, the velocity-dependent response template, and the perigee plasma template layer, supplies the geometric template against which the observed flyby anomaly pattern is organized.

Six published nonzero entries are retained in the re-transcribed catalogue — four firm detections (NEAR, Galileo 1990, Rosetta 2005, Galileo 1992) and two marginal ~2σ entries (Cassini, MESSENGER) — alongside three published nulls/bounds and three flybys without public anomaly reports; the re-transcription against the Anderson et al. (2008) primary source corrected several sign, uncertainty, and declination entries (Section 2.3), while primary-source audit of the safe-mode-interrupted 2013 Juno encounter distinguishes raw 60-second X/Ka-band carrier Doppler point precision (0.02 mm/s) from the published asymptotic trajectory-reconstruction sensitivity ($0.0 \pm 1.0$ mm/s; Thompson et al. 2014). With prediction-dependent scatter across nine published measurements, flexible TEP has the lowest BIC (21.64), followed by restricted TEP (31.41) and Anderson (32.27); setting the heuristic IRI plasma factor to unity ($F_{\rm plasma} = 1$, removing two envelope knobs) sharpens the pure-geometry restricted TEP advantage to BIC 22.89 versus 40.17 for Anderson ($\Delta\mathrm{BIC} = -17.28$) and improves the held-out Galileo 1992 prediction more than threefold to $-2.15$ mm/s. Allowing a negative disformal coefficient gains 1.72 log likelihood units over a fit constrained to nonnegative values. With a shared additive scatter, restricted TEP has the lowest BIC (39.18 vs 39.72 for Anderson) and the best summed spacecraft holdout score, largely through NEAR and Juno. Anderson leads the fractional-scatter holdouts and predicts both Galileo encounters more accurately under both scatter rules.

For the nine published measurements, the Spearman correlation of absolute asymmetry with absolute anomaly is 0.303 (p = 0.429). The seven numerically nonzero entries give 0.685 (p = 0.090), including the sub-threshold Rosetta 2007 value. The six calibration entries give 0.66 (p = 0.156). The inverse-variance mean is $\beta_{\rm fit}=7.80 \times 10^{-3}$ with formal uncertainty $6.29 \times 10^{-5}$ and Birge-scaled uncertainty $1.04 \times 10^{-3}$. The random-effects estimate is $1.09 \times 10^{-2} \pm 1.82 \times 10^{-3}$ with between-flyby dispersion $\tau=3.18 \times 10^{-3}$. The four informative amplitudes range from 0.00561 (Rosetta 2005) to 0.0583 (Galileo 1992). The fitted amplitudes are trajectory-response coefficients, not the Cassini source charge; Cassini PPN compliance is evaluated through Paper 0's canonical $\sigma=1$ reciprocal light-cone closure ($\gamma_{\rm PPN} - 1 \equiv 0$ identically at $B_{\rm eff}=0$, with kinetically dressed $B_0=+1$ disformal shift $\delta\gamma_{\rm disf}=+4.62\times 10^{-8}$ at $1.6\,R_\odot$) and the solar source-charge projection $\alpha_{\rm eff} = S_\Sigma \alpha_0$ (Section 4.6.1a). The re-transcribed catalogue resolves the historical Cassini sign question: the primary-source anomaly is negative (−2 ± 1 mm/s), so the kernel's predicted sign agrees and the residual tension is magnitude-only. The geometry envelope carries seven nominal deterministic coefficients plus one fitted amplitude against six retained nonzero entries, so the model-selection comparisons are read as organisational support under the adopted convention rather than calibrated evidence.

This work shows that a restricted trajectory-geometry template quantitatively organizes the published Earth flyby anomaly catalogue under the adopted Anderson trajectory-geometry convention, while remaining consistent with precision solar system constraints and identifying specific stress tests—principally the Galileo 1992 amplitude shortfall and the Juno fixed-amplitude warning bound ($0.0 \pm 1.0$ mm/s trajectory-reconstruction sensitivity, consistent at $2.80\sigma$ once pooled amplitude uncertainty is propagated), together with raw DSN reanalysis—that are required to advance from model organisation to key confirmation. The catalogue's evidential status is conditional on one provenance question carried openly here: the orbit-determination filtering interpretation invoked for the published nulls is symmetric with the alternative that the early anomalies were artefacts of less sophisticated orbit-determination pipelines — the two readings are equally consistent with the present data, and only an independent minimal-OD reanalysis of anomaly and null flybys under identical force models can arbitrate between them.

The terrestrial response profile $S_\oplus(r)$ constitutes the Earth-vicinity geometric realization of the clock-sector amplitude response $S_A(\mathcal{E})$. Rather than a hard boundary, this radial profile traces the continuous amplitude structure of the temporal field within Earth's local potential well.

Keywords: Earth flyby anomaly, Temporal Equivalence Principle, clock-sector artefact, proper-time offset, trajectory asymmetry, geometric screening, Temporal Topology, Temporal Shear

## 1. Introduction

The Equivalence Principle (EP) is a cornerstone of general relativity, stating that gravitational acceleration is locally indistinguishable from acceleration due to motion. However, the Temporal Equivalence Principle (TEP)—the assertion that proper time is governed by a dynamical scalar field whose conformal gradients and disformal velocity-dependent terms can produce screened trajectory-level residuals—posits that the rate of time is a dynamical scalar field $\phi$. This framework, established in Paper 0, proposes that all non-gravitational matter couples universally to the canonical $\sigma=1$ reciprocal causal matter metric $\tilde{g}_{\mu\nu} = -A_{\rm loc}^2(u_{\rm grav}(\mathbf x))U_\mu U_\nu + A_{\rm loc}^{-2}(u_{\rm grav}(\mathbf x))A_{\rm sp}^2(u_{\rm drift}(t,\mathbf x))\Pi_{\mu\nu} + B_{\rm eff}(\phi,X)\bigl[\nabla_\mu\phi\nabla_\nu\phi - (U\cdot\nabla\phi)^2 U_\mu U_\nu\bigr]$, where $A(\phi) = \exp(\beta_A \phi/M_{\text{Pl}})$ and $U_\mu\equiv-\nabla_\mu\theta/\sqrt{-(\nabla\theta)^2}$ (reducing at fixed cosmic epoch $A_{\rm sp}(t_0)=1$ to the reciprocal spatial 3-metric $\tilde\gamma_{ij}=A_{\rm loc}^{-2}(u_{\rm grav})\gamma_{ij}$). In the flyby regime the disformal term is subdominant and the conformal sector dominates the clock-sector response.

#### Key Terminology

- *Proper time* ($\tau$) is the time measured by a clock following a specific trajectory through the causal metric.

- *Temporal Topology* refers to the spatial structure of the field $\phi$, whose gradient response is pinned where the ambient time-gradient is steep — weak-field language: high-acceleration configurations — by the nonlinear kinetic operator; density is an environmental diagnostic, not an independent threshold.

- *Temporal Shear* ($\Sigma_\mu = \nabla_\mu \ln A = (\beta_A/M_{\rm Pl})\nabla_\mu\phi$) is the gradient of the conformal factor, which generates the observed geometric acceleration.

- *Clock-sector artefact* describes the apparent velocity discontinuity that orbit-determination codes produce when accumulated proper-time offsets — sampled through the unsuppressed amplitude channel $S_A$ at perigee — are present in a clock-carrying tracking link (one-way, non-coherent, or regenerative-ranging observables) and are fitted under an assumed GR time standard. In the fully coherent two-way class the transponder endpoint cancels the term identically (Section 5.2).

- *PPN parameter $\gamma$* measures the amount of spatial curvature; across Paper 0's Causal Area Reciprocity matter-metric family (Paper 0 §7, Steps 80, 86), $\gamma_{\rm PPN} - 1 = -2(1-\sigma)\beta_A^2 S_\Sigma/(1 + 2\beta_A^2 S_\Sigma)$ at $B_{\rm eff}=0$ with $\alpha_{\rm eff} = S_\Sigma\,\alpha_0$ ($\alpha_0=\sqrt{2}\,\beta_A$). On the canonical $\sigma=1$ reciprocal light-cone closure ($\Phi_{\rm lens}\equiv\Phi_{\rm dyn}$), linear $\gamma_{\rm PPN} - 1 \equiv 0$ identically at $B_{\rm eff}=0$, while kinetically dressed disformal coupling at natural $B_0=+1$ contributes $\delta\gamma_{\rm disf}=+4.62\times 10^{-8}$ at $1.6\,R_\odot$ ($498\times$ below Cassini's $2.3\times 10^{-5}$ uncertainty); the non-reciprocal $\sigma=0$ lapse-only form ($-2\beta_A^2 S_\Sigma/(1+2\beta_A^2 S_\Sigma)$, $|\gamma - 1| \approx 2\beta_A^2 S_\Sigma^{(\odot)}$) and the isotropic-conformal form ($-4\beta_A^2 S_\Sigma/(1+2\beta_A^2 S_\Sigma)$, $|\gamma - 1| \approx 4\beta_A^2 S_\Sigma^{(\odot)}$) serve strictly as conservative diagnostic comparators against Cassini.

## 1.1 The Earth Flyby Anomaly

Since 1990, spacecraft executing Earth gravity assists have exhibited anomalous orbital energy changes that lack a standard explanation. The NEAR spacecraft (1998) showed the largest effect: an unexplained velocity increase of 13.46 mm/s. Galileo (1990, 1992) and Cassini (1999) displayed smaller but significant anomalies. These velocity shifts occur precisely at perigee passage and persist as asymptotic excess velocities ($v_\infty$) in the outbound trajectories.

The published residuals motivate tests of both physical signals and tracking/reconstruction systematics. The physical checks in Section 5.2 bound several conventional contributions but do not exclude every systematic explanation. TEP supplies a distinct candidate clock-sector artefact through trajectory-dependent proper-time transport in links carrying an onboard time reference; Section 5.2 establishes that this term does not account for the published coherent-link catalogue.

## 1.2 TEP as a Candidate Explanation

The TEP framework provides a testable clock-sector response for flyby observables that carry the spacecraft's own time reference. Under Paper 0's amplitude–shear split, the Earth-vicinity Temporal Shear is strongly screened by the two-body kinetic operator, so the anomaly cannot be a shear-force effect. Instead, highly asymmetric hyperbolic flybys accumulate rapid proper-time offsets at perigee through the unsuppressed amplitude channel; orbit-determination codes, reconstructing velocities under an assumed GR time standard, misread these offsets as $\Delta V$ discontinuities wherever the tracking link carries the spacecraft's own time reference — the Clock-Sector Reduction Artefact of Paper 0, whose observable reach the channel analysis of Section 5.2 fixes exactly.

The observed heterogeneity in flyby anomaly magnitudes is not random scatter but arises from deterministic geometry-dependent modulation. The TEP prediction for a given flyby depends on several physical factors: (1) perigee altitude (determines the clock-sector field excursion via the density-dependent amplitude profile), (2) approach-departure asymmetry (disformal coupling requires velocity-dependent anti-aligned geometry), (3) the perigee plasma template layer (a bounded heuristic envelope coefficient; the stronger Debye attenuation ansatz is quarantined at $S_{\rm plasma} = 1$, Section 3.10), (4) solar activity (modulates ionospheric density within that template layer), and (5) cosmographic CMB-frame velocity geometry (the disformal coupling scales as v² in the ambient-field rest frame — the frame in which the spatial gradient of the cosmological temporal field vanishes — approximated operationally by the CMB dipole frame)—a deeper prediction tested only in an exploratory capacity (Section 4.11). These factors combine to produce a wide span in per-flyby fitted $\beta_{\rm fit}$ across the Step 008 S/N-qualified ensemble; the legacy inverse-variance diagnostic restricted to sign agreement at $\beta_{A,\text{ref}}$ (NEAR, Galileo 1990, Rosetta 2005) is reported separately as `beta_statistics_sign_gated_diagnostic` in `results/step008_fitting_results.json`, while Cassini and any other sign-tension case remain in the primary pooled layer when `strict_sign_gate` is false in `config/pipeline_config.json`. The Temporal Topology screening mechanism is essential for three reasons: (1) it ensures the flyby amplitude and environmental response remain consistent with solar system constraints; (2) it explains both detections and null results through environment-dependent screening; and (3) it establishes the transition radius $R_{\rm sol} \approx 4146$ km as a universal scale. Flybys sampling regions of large field excursion (low altitude, high asymmetry) exhibit anomalies, while those in shielded regimes (high altitude or symmetric trajectories) remain null.

## 1.3 This Work

The analysis proceeds by reconstructing trajectories from JPL Horizons, computing TEP predictions with full 3D integration, and fitting effective per-flyby couplings. Step 008 reports both the inverse-variance mean over all S/N-qualified fits (primary pooled layer when the sign gate is relaxed) and the sign-agreement-restricted diagnostic in machine-readable JSON for auditability.

The structure of this paper is as follows: Section 2 describes the data sources; Section 3 presents the TEP Temporal Topology model; Section 4 reports the fitting results and PPN validation, with an exploratory cosmographic test in Section 4.11; Section 5 discusses the clock-sector artefact interpretation; and Section 6 concludes with prospects for further tests.

## 2. Observations and Data

## 2.1 The Flyby Spacecraft Sample

This analysis utilizes nine spacecraft spanning twelve Earth flyby events between 1990 and 2020: Galileo (1990, 1992), NEAR (1998), Cassini (1999), Rosetta (2005, 2007, 2009), MESSENGER (2005), Juno (2013), Stardust (2001), OSIRIS-REx (2017), and BepiColombo (2020). The dataset is divided into three data quality classes: *published anomalies* (six flybys with measured nonzero Δv and formal uncertainties — the four positive detections plus the two negative or marginal entries of Anderson et al. 2008 Table I), *published nulls/bounds* (three flybys with explicitly reported null results or upper limits), and *no public anomaly report* (three flybys with no published search or measurement). The latter class is not used in quantitative likelihood. Table 1 summarizes the key parameters for each flyby.

#### Physical Constants

The analysis uses the following CODATA 2018 values: Earth radius $R_\oplus = 6.371 \times 10^6$ m, gravitational constant $G = 6.67430 \times 10^{-11}$ m$^3$ kg$^{-1}$ s$^{-2}$, and speed of light $c = 299\,792\,458$ m/s (exact). The reduced Planck mass $M_{\rm Pl} = 2.435 \times 10^{18}$ GeV is derived from $\hbar c/G^{1/2}$.

Table 1: Earth Flyby Spacecraft Parameters

| Spacecraft | Date | Perigee (km) | $v_\infty$ (km/s) | $\Delta v_{\rm obs}$ (mm/s) | $\sigma$ (mm/s) | Data class |
| --- | --- | --- | --- | --- | --- | --- |
| Galileo | 1990-12-08 | 960 | 13.73 | 3.92 | 0.08 | Published anomaly |
| Galileo | 1992-12-08 | 303 | 14.08 | −4.60 | 1.00 | Published anomaly (negative) |
| NEAR | 1998-01-23 | 539 | 12.72 | 13.46 | 0.13 | Published anomaly |
| Cassini | 1999-08-18 | 1175 | 19.02 | −2.00 | 1.00 | Published anomaly (negative) |
| Rosetta | 2005-03-04 | 1955 | 10.51 | 1.80 | 0.03 | Published anomaly |
| Rosetta | 2007-11-13 | 5301 | 12.46 | 0.02 | 0.05 | Published null/bound |
| Rosetta | 2009-11-13 | 2572 | 13.31 | 0.00 | 0.05 | Published null/bound |
| MESSENGER | 2005-08-02 | 2347 | 10.39 | 0.02 | 0.01 | Published anomaly (marginal) |
| Juno | 2013-10-09 | 559 | 14.93 | 0.00 | 1.00 | Published null/bound |
| Stardust | 2001-01-15 | 6009 | 10.31 | — | — | No public anomaly report |
| OSIRIS-REx | 2017-09-22 | 17239 | 8.52 | — | — | No public anomaly report |
| BepiColombo | 2020-04-10 | 12697 | 7.59 | — | — | No public anomaly report |

*Note:* $\Delta v_{\rm obs}$ values for the published anomaly and published null/bound classes are from Anderson et al. (2008) and companion papers. Stardust, OSIRIS-REx, and BepiColombo have no public anomaly report; em-dashes indicate that no published measurement or bound exists. These three flybys are not used in quantitative likelihood but are listed for geometry and predicted-null context. Rosetta 2009 is a published null (Müller et al. 2010); the archival catalogue assigns $\sigma = 0.05$ mm/s in the same null/bound precision class as Table 1, so the automated gate classifies it as below the headline S/N threshold rather than as a missing-uncertainty row. For the 9 October 2013 Juno encounter (559.0 km perigee), the spacecraft entered fault-protection safe mode shortly after perigee upon eclipse entry, interrupting continuous coherent tracking and introducing attitude and thruster perturbations; Thompson et al. (2014) demonstrated consistency with standard orbital mechanics against $\sim 7$ mm/s empirical predictions at an approximately $\sigma(\Delta v_\infty) \approx 1.00$ mm/s sensitivity-limited trajectory-reconstruction nondetection ($0.00 \pm 1.00$ mm/s), distinct from raw 60-second X/Ka-band carrier Doppler point precision ($0.02$ mm/s). Perigee values are altitudes above Earth's surface; $v_\infty$ is the hyperbolic excess velocity. The Galileo 1992, Cassini, and MESSENGER entries follow the Anderson et al. (2008) Table I primary-source values (−4.60 ± 1.00, −2 ± 1, and +0.02 ± 0.01 mm/s respectively), confirmed against the mission declination reconstruction in Table 2.

## 2.2 Data Sources and Provenance

The anomaly measurements used in this analysis are taken from the peer-reviewed literature, specifically the comprehensive study by Anderson et al. (2008) and subsequent mission-specific analyses. These values were obtained through NASA's Deep Space Network (DSN) Doppler tracking combined with the Jet Propulsion Laboratory Orbit Determination Program (ODP).

Literature sources:

- Primary reference: Anderson, J. D., et al. (2008). "Anomalous Orbital-Energy Changes Observed during Spacecraft Flybys of Earth." *Physical Review Letters*, 100(9), 091102.

- Rosetta analysis: Morley, T., & Budnik, F. (2007). "Rosetta Navigation at its First Earth-Swingby." *Proceedings of the 20th International Symposium on Space Flight Dynamics*.

- Juno analysis: Thompson, P. F., Abrahamson, M. J., Ardalan, S., & Bordi, J. J. (2014). "Reconstruction of Earth Flyby by the Juno Spacecraft." *Advances in the Astronautical Sciences*, 152, 3229–3242 (Paper AAS 14-435; NASA NTRS 20160008163).

## 2.3 Data Quality Assessment

A rigorous analysis requires assessment of data quality for each flyby. All six published detections have complete DSN coverage spanning $\pm 12$ hours around perigee, enabling robust pre/post comparison (catalog-level statement; the inverse-variance $\beta_{\rm fit}$ ensemble in Steps 008 and 026 uses $n=6$ S/N-qualified primary fits when `strict_sign_gate` is false; with the corrected primary-source anomalies, all six detections agree in sign with the TEP prediction at the reference coupling, so the sign-agreement diagnostic coincides with the gated set). The reported uncertainties (0.01–1.00 mm/s) span the DSN Doppler precision range for the different missions and tracking configurations.

Ensemble gates (Steps 008 and 026) are applied mechanically: a flyby enters the restricted likelihood only if it carries a published $(\Delta v, \sigma)$ pair, satisfies $|\Delta v|/\sigma \ge 2$, and shows sign agreement between $\Delta v_{\rm obs}$ and the TEP prediction at the pre-specified reference coupling. Rows that fail a gate are retained in the JSON audit trail with an explicit machine-readable reason (`missing_observation`, `snr_below_threshold`, `sign_mismatch`, etc.) and, where available, the Step 003 archival reference string, so exclusions are reviewable rather than tacit.

Systematic error controls: Antenna phase center, tropospheric delay, and station positions are well-modeled in the JPL ODP software. Residual uncertainties are at the $\sim 0.1$ mm/s level, which is an order of magnitude below the larger anomalies (NEAR, Galileo).

## 2.4 Trajectory Data from JPL Horizons

Spacecraft trajectories for the analysis were obtained from NASA's JPL Horizons ephemeris system. For each flyby, state vectors (position and velocity) spanning $\pm 2$ days around perigee passage are reconstructed. These trajectories represent the best-estimate spacecraft paths based on all available tracking data.

### 2.4a Geometry Factor Audit: Published Declinations vs Horizons

The trajectory variable is $\cos\delta_{\rm in}-\cos\delta_{\rm out}$, using velocity in the direction of travel. The first two estimates in Table 2 share catalogue inputs. Step 026b independently reconstructs each asymptote from geocentric position and velocity two hours before or after perigee. Juno uses the archived trajectory because the earlier pair of angles could not be reproduced from those data.

Table 2: Asymptotic Velocity Geometry

| Flyby | In (°) | Out (°) | Catalogue | From angles | Separate arcs |
| --- | --- | --- | --- | --- | --- |
| NEAR | -20.76 | -71.96 | +0.625 | +0.6254 | +0.6268 |
| Galileo 1990 | -12.52 | -34.15 | +0.149 | +0.1486 | +0.1490 |
| Cassini | -12.92 | -4.99 | -0.022 | -0.0215 | -0.0215 |
| Galileo 1992 | -34.26 | -4.87 | -0.170 | -0.1699 | -0.1703 |
| Rosetta 2005 | -2.81 | -34.29 | +0.173 | +0.1726 | +0.1711 |
| Rosetta 2007 | -10.80 | +18.60 | +0.034 | +0.0345 | +0.0344 |
| Rosetta 2009 | +18.44 | +24.32 | — | +0.0374 | +0.0376 |
| MESSENGER 2005 | +31.44 | -31.92 | +0.005 | +0.0044 | +0.0046 |
| Juno | +14.23 | +39.49 | — | +0.1976 | +0.1978 |

All nine signs agree across the 0.5, 1, 2 and 4 hour reconstructions. Galileo 1990 gives −12.48° and −34.17° at two hours, and Galileo 1992 gives −34.30° and −4.82°. Reflecting both declinations across the equator preserves their cosines. Exchanging the incoming and outgoing branches reverses the difference.

The primary analysis retains catalogue asymmetries where supplied, including rounding. For Juno the closest-approach reconstruction yields +14.23° and +39.49°. The separate arcs give +14.16° and +39.49°. These are checks with the same underlying Horizons archive.

## 3. Methodology

The analysis employs a four-step pipeline to compare the published flyby anomaly geometry with the TEP response template and to test the clock-sector artefact separately in the link classes where it survives. The pipeline retrieves spacecraft trajectories from JPL Horizons, computes TEP predictions for each flyby geometry using full 3D integration, fits the coupling parameter $\beta_{\rm fit}$ to match observed anomalies, and validates all parameters against solar system PPN constraints. Which measurement classes can carry the clock-sector term is itself part of the analysis: the channel accounting of Section 5.2 shows the spacecraft's conformal excursion survives only in clock-carrying links (one-way, non-coherent, or regenerative-ranging observables), while the published catalogue is assigned to the coherent-transponder class on the literature-based ledger of Section 5.2, pending encounter-specific tracking verification.

## 3.1 Data Acquisition

Spacecraft trajectories are obtained from the NASA JPL Horizons ephemeris system via direct HTTP query to the batch CGI endpoint. For each flyby, observational quantities (right ascension, declination, range, and range-rate) are retrieved in the ICRF (International Celestial Reference Frame) at 1-minute intervals spanning $\pm 2$ days around perigee passage; three-dimensional state vectors are reconstructed from these observables in a subsequent processing step.

#### Trajectory Parameters Extracted

- Perigee altitude (minimum geocentric distance)

- Perigee velocity (speed at closest approach)

- Inbound/outbound asymptotic velocity ($v_\infty$)

- Spacecraft potential at perigee ($\Phi_{\rm sc}$)

Flyby velocity anomalies ($\Delta v_{\rm obs}$) are taken from published literature. The primary source is Anderson et al. (2008), with supplementary references for Rosetta (Morley & Budnik 2007; Müller et al. 2008, 2010) and Juno (Thompson et al. 2014, where post-perigee eclipse safe-mode entry limits the asymptotic $\Delta v_\infty$ reconstruction bound to $0.0 \pm 1.0$ mm/s despite $0.02$ mm/s 60-second X/Ka-band carrier Doppler point precision). All values were measured by NASA/JPL or ESA/ESOC using Deep Space Network / ESTRACK Doppler tracking with operational orbit-determination software. Asymptotic $v_\infty$ declinations ($\delta_{\rm in}$, $\delta_{\rm out}$) tabulated in Anderson et al. (2008) are transcribed directly from that source; for additional catalogued flybys without published declinations, the same eccentricity-vector reconstruction applied to archived JPL Horizons state arcs (Step 040 / Step 007, geocentric perigee anchored to the archival flyby date) supplies $\delta_{\rm in}$ and $\delta_{\rm out}$ so that geometry is traceable to Horizons rather than hand-entered asymmetries.

## 3.2 TEP Temporal Topology Model

The TEP framework provides a quantitative model for the flyby anomaly through the perigee proper-time offset arising from the temporal-field amplitude excursion. With the universal conformal coupling $A(\phi) = \exp(\beta_A \phi/M_{\rm Pl})$, the accumulated offset along the trajectory projects into an apparent velocity discontinuity under GR-based orbit determination:

\begin{equation}
\mathbf{F}_\phi = \beta_{A,\rm eff} \, \frac{c^2 \nabla\phi}{M_{\rm Pl}}
\end{equation}

Under the amplitude–shear split (Paper 0 §7), the Earth-vicinity Temporal Shear is screened by the two-body operator, so this kernel is not a physical force on the spacecraft — the shear-force channel is closed. It is the orbit-determination-equivalent kernel of the clock-sector artefact in a clock-carrying link: the spacecraft's matter-metric rate offset $\eta(t) = \exp(\beta_A\psi/M_{\rm Pl})-1$ carries the same radial gradient $\beta_A\nabla\phi/M_{\rm Pl}$, and a tracking filter that assumes the GR time standard reconstructs the accumulated rate-offset excursion exactly as if it were this impulse. The two signatures are observationally indistinguishable over a flyby arc *where the term is present in the observable* — one-way, non-coherent, or regenerative-ranging links; in the coherent two-way class of the published catalogue the transponder endpoint cancels it identically (Section 5.2). The mechanism-faithful forward model is the Step 043 OD rederivation (Table 9), which computes the artefact's signature on the clock-carrying link class over the real arcs. Here $\beta_{A,{\rm eff}} = \beta_A \times S_\oplus(r)$ is the effective artefact-response amplitude, where $S_\oplus(r)$ is the continuous clock-amplitude response profile. The characteristic surface ratio $S_\oplus \approx 0.35$ is fixed by the UCD saturation geometry as $S_\oplus = (R_\oplus - R_{\rm sol})/R_\oplus$ with $R_{\rm sol} \approx 4146$ km (distinct from the embedding factor $R_{\rm sol}/R_\oplus$ used in Paper 6). The radial component of the apparent impulse is indistinguishable from a small shift in GM and is absorbed by orbit determination. The non-radial component—modulated by Earth's oblateness (J2, J3, J4) and the spacecraft's trajectory geometry—produces the apparent net velocity change that reads as the flyby anomaly.

Step 007 uses one perigee approximation for every encounter. Availability of published angles affects the source of the geometry only. Trajectory integration is compared separately in Step 026b.

\begin{equation}
\Delta \mathbf{v}_{\rm TEP} \approx \left. \frac{\beta_{A,\rm eff} \, c^2 \nabla\phi}{M_{\rm Pl}} \right|_{\rm peri} \Delta t_{\rm peri} + \left. \frac{b_{\rm disf}}{M_{\rm Pl}} (\nabla\phi \cdot \mathbf{v}) \mathbf{v} \right|_{\rm peri} \Delta t_{\rm peri}
\end{equation}

where the simplified perigee approximation is:

\begin{equation}
\Delta v_{\rm TEP} \approx \beta_{A,\rm eff} \, \frac{c^2}{M_{\rm Pl}} \left(\frac{d\phi}{dr}\right)_{r_p} \, \frac{r_p}{v_p} \, \left[J_2 + J_3 \sin(\lambda_p) + J_4 P_4(\sin\lambda_p)\right] \left(\frac{R_\oplus}{r_p}\right)^2 (\cos\delta_{\rm in} - \cos\delta_{\rm out})
\end{equation}

where:

- $(d\phi/dr)_{r_p}$ is the scalar field gradient at perigee altitude

- $r_p$ and $v_p$ are the perigee distance and velocity

- $J_2, J_3, J_4$ are the zonal harmonics (EGM96/WGS84 coefficients)

- $\lambda_p$ is the perigee latitude

- $\delta_{\rm in}$ and $\delta_{\rm out}$ are the asymptotic declinations on approach and departure (from Anderson et al. (2008))

### 3.2b Full 3D Trajectory Integration

The archived apparent sky directions of date are converted into Cartesian vectors using range and range rate, unwrapping right ascension and taking fourth-order central angular differences on the interior of regular grids. For CMB projections, instantaneous vectors are rotated into J2000 axes using the IAU 1976/1980 precession and nutation matrices. The velocity direction is identical in the projection and speed calculations. The heliocentric Earth velocity from ERFA is added at the sampled perigee time. The archived apparent states remain approximations to geometric states.

For ionospheric sampling, Greenwich apparent sidereal time is subtracted from right ascension and the Earth-fixed vector is converted to WGS84 latitude and height, approximating UT1 by UTC and neglecting polar motion. The density at minimum sampled height is adopted to avoid extrapolating between two passages through the same altitude. The empirical plasma factor is $(1+n_e/5000)^{-0.3}$ with density in cm$^{-3}$. The separately recorded plasma sign and screening diagnostics do not multiply the primary template.

The apparent velocity discontinuity is accumulated by integrating the TEP clock-sector response along the reconstructed path:

\begin{equation}
\Delta v_{\rm TEP}^{(3D)} = \int_{t_{\rm in}}^{t_{\rm out}} \beta_{A,\rm eff}(r(t)) \, \frac{c^2}{M_{\rm Pl}} \, \left|\frac{d\phi}{dr}\right|_{r(t)} \, \mathcal{B}(\lambda(t), r(t)) \, \cos\delta_{\rm asym} \, \mathcal{E}(t) \, s_{\rm disf}(t) \, dt
\end{equation}

The integrated sensitivity varies radius and the zonal bracket along the sampled arc while retaining the perigee envelope, velocity factor and asymptotic difference. The primary perigee comparison uses identical coefficient conventions.

Step 019 applies the same impulse integrator along idealized asymmetric flyby arcs (metadata: `idealized_analytic_hypoflyby`; archived in `results/step019_3d_field_integration_results.json`, Section 4.1.2): across NEAR, Galileo 1990, and Rosetta 2005, the ratio $\Delta v_{\rm 3D}/\Delta v_{\rm simplified}$ spans 1.26–1.46—a consistency check inside the analytic path class—while archived-minute Horizons trajectory integration is evaluated directly against perigee templates in Step 026b (Section 4.1.2), and ratios against the Step 007 perigee impulse are deliberately not marketed as ±10% “agreement.” Symmetric/high-altitude cases remain perturbatively small in Step 007, matching the qualitative null catalogue. Ensemble fitting continues to anchor on Step 007 + Step 008; Step 019 is a diagnostic shim for the trajectory integrator, not a calibration of Anderson-scale residuals.

J3 contribution: The J3 term adds a latitude-dependent asymmetry to the non-radial component of the artefact kernel. However, J3 is two orders of magnitude smaller than J2 ($|J_3/J_2| \approx 2.3 \times 10^{-3}$), and its inclusion does not collapse the heterogeneity in fitted $\beta_{\rm fit}$ across the gated ensemble (factor ~2.7 across the tightly constrained members at fixed reference coupling, extending to ~10.4 with the negative-branch Galileo 1992 member, with formal Cochran Q ≫ 1). This indicates that remaining spread arises from phase-boundary and geometry–plasma modulation in the envelope, not from neglected J3 alone.

The scalar field φ relaxes outside Earth with a profile scale $\lambda_T = 4200$ km — the operational value anchored on the measured GNSS clock-correlation length $L_c = 4201$ km (±15% calibration band). Under the corpus's terrestrial transfer-sketch identification (Paper 6 §2) the exterior profile varies on $\mathcal{O}(R_T)$ with an undetermined order-unity prefactor, since a gradual screening transition produces no exterior structure sharper than the scale over which the integrated source charge changes over; the adopted value sits 1.3% above the ansatz target $R_T = 4146$ km, within the stated prefactor freedom and calibration band (the two are not independent: $\rho_T$ was itself calibrated from $L_c$). This is a stated ansatz anchoring the profile scale — not a derived equality, and distinct from the in-medium Compton wavelength of a candidate chameleon completion.

The trajectory asymmetry factor $\cos\delta_{\rm in} - \cos\delta_{\rm out}$ is the dominant source of inter-flyby variation. Nearly symmetric trajectories (e.g., MESSENGER, $\cos\delta_{\rm in} - \cos\delta_{\rm out} \approx 0.005$) predict negligible anomalies, consistent with observations. Asymmetric trajectories (e.g., NEAR with $\cos\delta_{\rm in} - \cos\delta_{\rm out} = 0.625$) predict large anomalies. Cassini carries a small negative asymmetry factor ($-0.022$), verified by independent JPL Horizons reconstruction (Table 2) — a physical property of the trajectory, not a convention artifact. The kernel therefore predicts a negative apparent anomaly, consistent in sign with the corrected $-2 \pm 1$ mm/s catalogue value, though the predicted magnitude is negligible and the amplitude shortfall remains a genuine limitation of the phenomenological kernel for this geometry, not a convention mismatch. The mechanism-faithful calculation is consistent with this reading: the Step 043 OD rederivation, which propagates the proper-time artefact through the batch least-squares filter rather than the kernel, returns only a negligible endpoint remnant for Cassini ($\Delta V_{\rm app} = +0.01$ mm/s, Table 9) — the clock-sector channel does not produce the corrected $-2\pm1$ mm/s catalogue value, consistently with that datum's coherent two-way link class, in which the term is absent at the observable (Section 5.2).

\begin{equation}
\phi(r) = \phi_{\rm earth} + (\phi_{\rm space} - \phi_{\rm earth}) \left[1 - \exp\!\left(-\frac{r - R_\oplus}{\lambda_T}\right)\right]
\end{equation}

Geometric screening: Critical to the flyby amplitude and environmental response is the transition radius $R_{\rm sol} \approx 4146$ km from the UCD saturation model (Step 010), anchored on the same GNSS terrestrial calibration that fixes $\rho_T$ — a shared-input relationship under the Paper 6 §2 identification (Section 3.11), not an independent validation. This defines the characteristic ratio $S_{\oplus} = (R_{\oplus} - R_{\rm sol})/R_{\oplus} \approx 0.35$, the responsive-shell fraction of the radial profile through which a transported clock accumulates its differential excursion. Its relationship to the canonical clock-amplitude operator is an exact partition rather than a separate estimate: under the uniform-density-equivalent construction $R_{\rm sol}^3 = 3M_\oplus/4\pi\rho_T$ and $R_\oplus^3 = 3M_\oplus/4\pi\bar\rho$, the canonical response evaluated at Earth's mean density reduces to $S_A(\bar\rho_\oplus) = (\bar\rho_\oplus/\rho_T)^{1/3} = R_{\rm sol}/R_\oplus \approx 0.65$ — the embedded, saturated fraction of the equivalent radius, identical to the UCD embedding factor used in Paper 6 (UCD). The flyby clock channel projects the complementary fraction $S_\oplus = 1 - S_A(\bar\rho_\oplus)$: inside $R_{\rm sol}$ the field is pinned and carries no radial relaxation, so the excursion is generated precisely across the unsaturated shell. The two quantities are a partition sum rule of one radial profile, not two estimates of one operator (machine-checked in Step 010's `canonical_amplitude_partition` output: $S_A + S_\oplus = 1$ identically).

\begin{equation}
\beta_{A,\rm eff} = \beta_A \times S_{\oplus}(r)
\end{equation}

The pipeline's field-amplitude normalization is the canonical amplitude-sector excursion of Paper 0. The pipeline carries the excursion complement $\phi(r)$ — zero at the pinned interior floor, rising to the ambient reference $\phi_{\rm space}$ — so that the physical excursion $\psi(r) = \phi_{\rm space} - \phi(r) \geq 0$ is the temporal-well depth sampled by a transported clock: positive inside the well and relaxing to zero at the ambient baseline, matching the corpus convention $\phi > 0$ in wells, $\phi \to 0$ ambient (Paper 0, Section 2). The normalization is the unscreened linear response of the source computed in the Paper 0 radial-ODE closure (`TEP/results/step_01_radial_ode.json`, Earth entry):

\begin{equation}
\psi_{\rm uns} = \frac{M_\oplus}{4\pi M_{\rm Pl}^{2} R_\oplus} = \frac{2 G M_\oplus}{R_\oplus c^{2}} = 1.3926 \times 10^{-9}
\end{equation}

This value is parameter-free — fixed by Earth's measured mass and radius — and independent of the fitted response amplitude $\beta$, so every pipeline prediction is strictly linear in $\beta$. Unlike the excluded inverse-power density-minimum prescription $\phi_{\rm min}(\rho) \propto \rho^{-1/(n+1)}$ (a chameleon-class realization), which under $\beta_A = -1$ admits no stable minimum (Paper 0 constraint F1) and runs the field largest in vacuum opposite to the corpus convention, the canonical excursion normalization keeps $\phi$ well-defined throughout the interior and exterior. The Step 010 self-consistent-field diagnostic on the excluded inverse-power realization is retained solely as a documented contrast — it returns $S_\oplus \approx 1.0$, i.e. the excluded branch produces no terrestrial suppression shell.

#### Characteristic Field Values — Canonical Excursion (Paper 0 amplitude sector)

- Earth well depth (unscreened source response): $\Delta\phi = \psi_{\rm uns}\,M_{\rm Pl} = 3.39 \times 10^{9}$ GeV

- Surface clock excursion: $\eta_\oplus = e^{-\psi_{\rm uns}} - 1 = -1.3926 \times 10^{-9}$ (clock-carrying link class; Step 043). This is the amplitude-sector excursion, not the static lapse: the corpus's weak-field lapse ledger gives $\ln(A/A_\infty) = 2\beta_A^2\,\Phi_N$ on the unscreened branch and the measured redshift-channel lapse $\tilde N \to e^{\Phi_N}$ under screening of the shear sector (Paper 0 §2.2, R9) — $\eta_\oplus$ is the transport excursion a carried clock accumulates, which static clock comparisons do not constrain

- Interior: excursion pinned at the well depth ($\phi_{\rm interior} = 0$ in complement units)

- TEP exterior profile scale: $\lambda_T \approx 4200$ km (set equal to the geometric saturation scale $R_T(M_\oplus)$ under the Paper 6 §2 transfer-sketch ansatz, up to an order-unity prefactor; the GNSS covariance scale $L_c = 4201$ km is the empirical anchor of that identification)

- Characteristic suppression: $S_{\oplus} \approx 0.35$ (UCD-derived from Step 010)

Fundamental coupling: The bare conformal coupling is $\beta_A = -1.0$, established in Paper 0 (Jakarta) §2.2. The fitted values reported here ($\beta_{\rm fit} \sim 10^{-3}$) are the fitted response amplitudes; the effective clock-sector response $\beta_{A,{\rm eff}} = S_\oplus(r)\,\beta_{\rm fit}$ is derived from these under the excursion projection $S_\oplus(r)$ defined above. The sign of the artefact contribution in the flyby geometry is determined by trajectory asymmetry; the reported $\beta_{\rm fit}$ magnitudes should be compared to the absolute fundamental scale $|\beta_A| = 1.0$ — the ratio $\kappa_{\rm flyby} = \beta_{\rm fit}/|\beta_A| \approx 7.80\times 10^{-3}$ is the population-level channel response coefficient, reported as an unexplained transfer-map quantity of the same open class as the Paper 0 $\Gamma_X$ entries pending the action-level derivation. The fitted flyby amplitude is a trajectory-response coefficient; Solar-System PPN bounds apply to the screened source-charge projection $\alpha_{\rm eff} = S_\Sigma \alpha_0$, not to the fitted flyby amplitude itself. The converse direction closes identically: terrestrial bounds on the Earth environment constrain the shear channel, for which the corpus's own two-body operator returns an Earth-vicinity suppression of ∼10⁻²¹, whereas the claimed flyby observable is the unsuppressed clock-amplitude channel — and even there it is a transport excursion accumulated by a clock carried through the relaxing radial profile, not a stationary rate offset that inter-comparisons between clocks at rest in the terrestrial environment could bound. The same unsuppressed terrestrial amplitude response is the structure that the corpus's GNSS coherence-length measurement anchors ($L_c = 4201$ km, Section 3.11), so the fitted excursion scale is consistent with — indeed required by — the corpus's own terrestrial calibration rather than bounded away by it.

Ambient field value: Under the canonical excursion normalization, the ambient reference carries the full well depth $\phi_{\rm space} = \Delta\phi = 3.39\times 10^9$ GeV in complement units, while the physical excursion ψ(r) decays to the interplanetary baseline over $\lambda_T$ — no ad-hoc density cutoff enters, since the profile is geometric rather than density-minimum-derived. The normalization is β-independent, so the reference amplitude β = 10⁻⁴ enters only as a linear scaling of the response, not of the field.

Geometry modulation factors: Per-flyby fitted $\beta_{\rm fit}$ in the six-member sign-consistent ensemble spans a factor of 2.7 across the tightly constrained members (extending to a factor of 10.4 across the four amplitude-informative fits) — formally divergent for the near-zero-prediction Cassini and MESSENGER members — reflecting substantial geometry-, plasma-, and velocity-dependent modulation encoded in the Step 007 envelope. Four physical mechanisms are tracked in the analysis: (1) *inclination-dependent screening*—higher latitude trajectories sample less equatorial bulge; (2) *J2 oblateness*—altitude-dependent screening from Earth's shape; (3) *plasma environment*—ionospheric density modulates local screening (IRI at perigee, Step 033); and (4) *velocity effects*—disformal coupling in the high-velocity regime. These factors are incorporated into the clock-sector response calculation.

### 3.2c Component-Level Geometry Factor Analysis

To address the extreme heterogeneity in fitted $\beta_{\rm fit}$ values across flybys (see Section 4.8), a component-level analysis extracts the effective geometry factor for each flyby independently. The geometry factor isolates trajectory-dependent modulation of the path-resolved scalar response, revealing the physical origin of the observed variation.

The effective geometry factor is defined as the ratio of observed anomaly to the gradient prediction at the reference coupling:

\begin{equation}
G_{i,\text{eff}} = \frac{\Delta v_{i,\text{obs}}}{\Delta v_{\text{grad},i}(\beta_{\rm fit,0} = 10^{-4})}
\end{equation}

This factor absorbs all geometry-dependent modulation—altitude, J2 oblateness, trajectory asymmetry, velocity-dependent disformal coupling, plasma screening, and OD absorption—into a single observable per flyby. The implied reference-scale amplitude is then $\beta_{0,\text{implied}} = 10^{-4} \times G_{i,\text{eff}}$.

Correlation analysis tests whether $G_{i,\text{eff}}$ varies systematically with trajectory parameters:

- Altitude: higher perigee → lower $G_{\text{eff}}$ (weaker field gradient)

- Velocity: higher $v_p$ → lower $G_{\text{eff}}$ (shorter field exposure time)

- Asymmetry: positive $\cos\delta_{\text{in}} - \cos\delta_{\text{out}}$ → higher $G_{\text{eff}}$ (stronger disformal enhancement)

A multiple linear regression in log space quantifies the combined contribution:

\begin{equation}
\log_{10} |G_{\text{eff}}| = c_0 + c_1 \tilde{h} + c_2 \tilde{v} + c_3 \tilde{a}
\end{equation}

where $\tilde{h}$, $\tilde{v}$, $\tilde{a}$ are normalized altitude, velocity, and asymmetry. Non-zero coefficients confirm geometry-dependent TEP coupling; $R^2$ near unity indicates that the three trajectory parameters explain most of the observed heterogeneity.

This approach is complemented by a four-parameter hierarchical Bayesian model ($\beta_{\rm fit,0}$, $b_{\text{disf}}$, $\sigma$, $\alpha_{\text{res}}$) sampled via MCMC. The pre-computed gradient and disformal components from the TEP clock-sector response model contain the full perigee physics; the likelihood scales these channels through population-level hyperparameters, with any residual unmodeled modulation captured by $\alpha_{\text{res}}$. Posterior predictive checks validate the model against per-flyby observations.

### 3.2d Parameter budget: fitted coupling versus envelope heuristics

The restricted Step 008 tier fits a *single* amplitude parameter (shared $\beta_{\rm fit}$ rescaling of the reference prediction at $\beta_{A,{\rm ref}}$ = $10^{-4}$) on the sign-gated high-S/N ensemble. Separately, the Step 007 geometry envelope carries seven *nominal* deterministic coefficients (inclination scale, J2/altitude modulation, plasma-density power-law parameters, velocity-screening exponent, and near-symmetry coherence threshold) documented in `scripts/utils/tep_geometry_envelope.py`. These coefficients are *not* varied by the nonlinear least-squares map in Step 008; they are nevertheless physical knobs whose ±50% stress band must be machine-checked because skeptical readers will count them toward an “epicycle” budget.

The pipeline therefore emits an explicit parameter audit in `results/step008_fitting_results.json` (`parameter_budget_audit`), including a defensibility score \(\mathrm{defensibility} = k_{\rm fit}/(k_{\rm fit}+k_{\rm heur})\) for the restricted tier, and a conservative BIC/AIC companion row that adds \(k_{\rm heur}\) to the effective parameter count as a stress test (`TEP_heuristic_pessimistic` inside `enhanced_validation.model_comparison`). Independent ±50% Monte Carlo sweeps over all seven coefficients are archived in `results/step041_envelope_heuristic_sensitivity.json` (Step 041), including one-at-a-time leverage rankings for the inverse-variance pooled $\beta_{\rm fit}$.

Ionospheric screening uses a bounded phenomenological ansatz family compared under identical IRI perigee densities in `results/step017_plasma_modulation.json` (`plasma_ansatz_robustness`). A first-principles scalar–plasma coupling derived from the TEP action remains the correct long-term replacement for these ansätze.

## 3.3 Ensemble Selection Protocol

The gated ensemble for inverse-variance $\beta_{\rm fit}$ fitting and Bayesian model comparison is constructed via two *a priori* criteria applied *before* any fitting. These criteria are encoded in `scripts/utils/flyby_ensemble.py` and contain no mission-specific exclusions.

#### A Priori Ensemble Gates

- Signal-to-noise gate: The published anomaly must satisfy $\mathrm{S/N} = |\Delta v_{\rm obs}| / \sigma \ge 2$. This ensures that the measurement is statistically distinguishable from zero.

- Sign-agreement gate (configurable): When `parameters.analysis.tep_physics.strict_sign_gate` is true, the observed anomaly must have the same sign as the TEP prediction at $\beta_{A,{\rm ref}}$ = 10⁻⁴. The pipeline default is `false`: opposite-sign rows still receive an amplitude-only reference fit and remain in the primary pool; the sign-agreement-restricted subset is reported as `recommended_beta_sign_gated_diagnostic` and `sign_agreement_model_comparison` in Step 026.

Flybys failing either gate are excluded from the *fitted ensemble* but remain in the full catalog for hierarchical diagnostics, fixed-$\beta_{\rm ref}$ cross-catalog stress tests, and literature comparison. The criteria are applied automatically by the pipeline; no human decision enters after the criteria are specified.

Application to the current dataset:

- *NEAR (1998):* S/N = 103.5 > 2; sign agreement (+13.46 mm/s vs +0.147 mm/s predicted at $\beta_{A,{\rm ref}}$). Passes both gates.

- *Galileo 1990:* S/N = 49 > 2; sign agreement (+3.92 mm/s vs +0.03 mm/s predicted at $\beta_{A,{\rm ref}}$). Passes both gates.

- *Rosetta 2005:* S/N = 60 > 2; sign agreement (+1.80 mm/s vs +0.03 mm/s predicted at $\beta_{A,{\rm ref}}$). Passes both gates.

- *Cassini (1999):* S/N = 2.0 ≥ 2; passes sign agreement at $\beta_{A,{\rm ref}}$ on the re-transcribed catalogue (−2.00 mm/s observed vs a negative, near-zero predicted total, sign product > 0). The disformal excess reduces the magnitude of the negative gradient by about 4.5%. Near-symmetry suppression leaves a very small reference shift and a negligible weight in the pooled amplitude.

- *Galileo 1992:* S/N = 4.6 > 2 on the re-transcribed catalogue (−4.60 ± 1.00 mm/s vs −0.00789 mm/s predicted at $\beta_{A,{\rm ref}}$, sign agreement). Passes both gates; the prediction is negative but underpredicts the observed magnitude by an order, so the observed minus predicted residual is negative.

- *MESSENGER (2005):* S/N = 2.0 ≥ 2 (+0.02 ± 0.01 mm/s vs $+6\times 10^{-8}$ mm/s predicted at $\beta_{A,{\rm ref}}$, sign agreement). Passes both gates; the reference prediction is numerically zero, so its closed-form rescaling is formally divergent and contributes negligible weight.

- *Rosetta 2007:* S/N = 0.4 < 2 (+0.02 ± 0.05 mm/s). Fails the S/N gate. Excluded.

- *Rosetta 2009:* S/N = 0 (Δv = 0.00 mm/s bound). Fails the S/N gate. Excluded.

- *Juno (2013):* $\Delta v = 0.0 \pm 1.0$ mm/s (safe-mode-limited trajectory-reconstruction bound; Thompson et al. 2014). Fails S/N gate (S/N = 0). Excluded from calibration fit, retained in full $n = 9$ evaluation.

Distinction between caveat and exclusion. The manuscript acknowledges that Galileo 1990's high-gain antenna failure and spin-rate changes introduce additional spacecraft-specific uncertainty (Section 5.13). This is a *caveat*—a flag for cautious interpretation—not an *exclusion criterion*. Galileo 1990 remains in the fitted ensemble because it satisfies the pre-specified objective gates. Conflating a stated caveat with an operational exclusion would be a methodological error.

## 3.4 Deterministic Factor Computation

#### Deterministic Factors

- Trajectory geometry ($G_{\rm traj}$): $G_{\rm traj} = \exp[-(h - 300\text{ km})/2000\text{ km}] \times (1 + |\cos\delta_{\rm asym}|)$

- Clock-amplitude response factor ($S_\oplus$): $S_\oplus = (R_\oplus - R_{\rm sol})/R_\oplus$ with $R_{\rm sol} \approx 4146$ km (UCD saturation radius; matches `CHARACTERISTIC_SUPPRESSION` in `scripts/utils/physics.py`)

- OD absorption ($F_{\rm OD}$): Mission-specific fraction of injected TEP signal surviving standard OD processing. Step 039 withholds post-OD columns until Step 021 supplies defensible mission OD configuration data.

- Plasma factor ($F_{\rm plasma}$): bounded heuristic envelope coefficient on IRI-derived densities, modulated by solar activity indices (F10.7 flux, Kp index); the stronger Debye attenuation ansatz is quarantined at $S_{\rm plasma} = 1$ (Section 3.10)

- Disformal factor ($F_{\rm disf}$): velocity-activated sign reversal of the response template for v > 16.8 km/s with negative asymmetry (phenomenological ansatz, §3.5)

## 3.4a Deterministic Geometry Modulation Analysis (Step 009)

With n = 6 sign-consistent detections, formal variance decomposition into structural, observational, environmental, and residual components remains statistically underpowered: the standard error on a sample variance estimate with ddof = 1 is a large fraction of the estimate at this sample size, rendering any reported percentage unreliable. Step 009 therefore does not produce an ANOVA-style partition. Instead, it reports three complementary analyses that are statistically defensible at small n:

- Beta scatter statistics. The raw span and log-standard deviation of fitted $\beta_{\rm fit}$ are reported as descriptive statistics, with an explicit note that the Step 007 prediction already includes the geometry envelope, so residual scatter reflects genuine coupling heterogeneity or model incompleteness rather than unmodeled trajectory geometry.

- Full-catalog detection pattern. Across all n = 12 catalogued flybys, the Step 007 deterministic prediction is classified against the published observation as true positive (predicted and observed detection), true negative (predicted and observed null), false negative, or false positive. This yields a classification accuracy that tests whether the model correctly identifies which flybys should show anomalies independent of the small fitted-$\beta_{\rm fit}$ sample.

- Rank correlation. A Spearman rank correlation between predicted and observed anomaly magnitudes across the full catalog tests whether the model captures the relative ordering of anomaly sizes, again independent of the n = 6 β-fitting sample.

The legacy four-stage chained-heuristic output (`variance_decomposition.stages`) is retained in the JSON for backward compatibility but is explicitly marked `DEPRECATED` and must not be used for manuscript inference.

## 3.5 Disformal Transition Criterion

A disformal transition criterion Ξ is defined to classify flybys into conformal-dominated, mixed, or disformal-dominated regimes of the fitted response template. This provides a formal regime label for Cassini's velocity-activated branch (the status of the underlying scale is assessed below).

\begin{equation}
\Xi_i = \left(\frac{v_i}{v_{\text{trans}}}\right)^p \times |\cos\delta_{\text{in}} - \cos\delta_{\text{out}}| \times \left(\frac{|\nabla\phi_i|}{|\nabla\phi_\oplus|}\right)^q \times \text{sgn}(\cos\delta_{\text{in}} - \cos\delta_{\text{out}})
\end{equation}

where:

- $v_{\rm trans} \approx 16.8$ km/s is the transition velocity (an empirical scale of the response template, see below)

- $v_i$ is the flyby perigee velocity

- p = 2 is the velocity exponent

- q = 1 is the gradient exponent

- $\nabla\phi_\oplus$ is the field-gradient excursion at Earth's surface

- $\nabla\phi_i$ is the field-gradient excursion at flyby altitude

- sgn indicates aligned (positive) vs anti-aligned (negative) disformal response

### Status of the Transition Scale $v_{\rm trans}$

The transition velocity enters the model as a fixed scale of the velocity-dependence response template — a pipeline constant carrying an assigned $\pm 20\%$ uncertainty — rather than an output derived from the TEP field equations. The disformal term of the TEP matter metric,

\begin{equation}
ds^2 = -A_{\rm loc}^2(u_{\rm grav})c^2dt^2 + A_{\rm loc}^{-2}(u_{\rm grav})d\mathbf{x}^2 + B_{\rm eff}(\phi,X)\bigl[\partial_\mu\phi\partial_\nu\phi - (U\cdot\nabla\phi)^2 U_\mu U_\nu\bigr]dx^\mu dx^\nu,
\end{equation}

would produce a genuine velocity-dependent response at the scale where the disformal contribution becomes comparable to the conformal perturbation, $B(\phi)\,(\mathbf{v}\cdot\nabla\phi)^2/c^2 \sim A^2(\phi)-1$. Evaluated on the solved Earth profile under the canonical envelope $B(\phi)\propto B_0\varphi^2$, however, that balance is not realized at flyby velocities: the microscopic coefficient required is $B_0 \sim 1.6\times10^{18}$, exceeding both the calibrated Paper-0/28 envelope normalization by $\sim 21$ orders of magnitude and the projected $10^{-19}$-fractional holonomy bound ($|B_0|\lesssim5\times10^{-8}$) by $\sim 26$ orders (Step 011 audit). Under the canonical action, therefore, no kilometre-per-second disformal transition exists, and flyby phenomenology at these velocities is conformal-sector — consistent with the fitted disformal amplitude of the hierarchical layer, $b_{\rm disf} = 0.027 \pm 0.031$, which is consistent with zero and is the expected outcome on the admissible branch (Section 4.2.2).

The effective bookkeeping parameter $B_{\rm eff} = 4|\beta_A|R_\oplus/\lambda_T \approx 6.1$ is accordingly a template identity rather than a derived coefficient. Writing $B_{\rm eff}\equiv (A^2-1)/(v_{\rm trans}/c)^2$ defines it through the balance condition itself, so inserting it back into the balance returns the assumed scale; it is not an action-level or shell-averaged property of the solved field. For the same reason the closed form

\begin{equation}
v_{\rm trans} = \frac{c}{\sqrt{2}}\left(\frac{\lambda_T}{R_\oplus}\right)^{1/2}\left(\frac{|\nabla\phi_\oplus|\,\lambda_T}{M_{\rm Pl}}\right)^{1/2},
\end{equation}

where $\epsilon_\phi \equiv |\nabla\phi_\oplus|\,\lambda_T/M_{\rm Pl}$ is the dimensionless field excursion across one relaxation length of the screened profile (the Helmholtz solution of $\nabla^2\phi - \lambda_T^{-2}\phi = -(\beta_A/M_{\rm Pl})\rho$ for the uniform-sphere source), is retained here only as a dimensional anchor. Evaluated at the UCD-pinned surface combination $\epsilon_\phi = |\beta_A|\rho_T\lambda_T^2/M_{\rm Pl}^2 \approx 6.6\times10^{-9}$ (the field pinned at the saturation-density source inside $R_{\rm sol}$; the documented $\pm40\%$ GNSS uncertainty on $\rho_T$ spans $\epsilon_\phi \approx (4.0\text{–}9.2)\times10^{-9}$), the combination evaluates to $14\text{–}16.5$ km/s, numerically bracketing the $16.8$ km/s template value used below (Step 011 audit). This proximity — the geometric combination of the clock-offset velocity $c\sqrt{2\epsilon_\phi}$ diluted by the layer aspect ratio $\sqrt{\lambda_T/4R_\oplus}$ — is recorded as a consistency observation that motivates the template scale; it is not a derivation, and no claim of a field-theoretic transition is made. The UCD-derived characteristic suppression $S_\oplus = (R_\oplus - R_{\rm sol})/R_\oplus \approx 0.35$ is connected to the same field solution through the surface-to-transition geometry and continues to supply the amplitude prior (Step 010).

Within the template, $v_{\rm trans}$ therefore marks the empirical scale separating the velocity-suppressed and velocity-unsaturated response regimes of the fitted envelope. Cassini's high perigee velocity (19.02 km/s $> v_{\rm trans}$) places it on the velocity-activated branch of the template; the physical anomaly mechanism claimed in this paper remains the clock-sector channel (Section 4.6.3a), and the regime labels below are phenomenological descriptors of the fitted response, not statements about a propagating disformal sector.

Classification (by |Ξ|):

- |Ξ| < 0.05: Conformal-dominated

- 0.05 ≤ |Ξ| ≤ 0.10: Mixed

- |Ξ| > 0.10: Disformal-dominated

The sign of Ξ encodes the orientation of the template's disformal-term response: positive for aligned trajectories and negative for anti-aligned trajectories. Cassini, with its high perigee velocity (19.02 km/s) and negative asymmetry, falls into the mixed regime with a negative sign — on the template reading, it occupies the anti-aligned branch where the conformal-gradient and disformal terms partially cancel. As established above, this classification is a phenomenological descriptor of the fitted envelope rather than a derived field-theoretic regime assignment.

Velocity shift formula: The predicted velocity anomaly combines four physical effects:

\begin{equation}
\Delta v_{\rm TEP} = \frac{\beta_{A,\rm eff}\, c^2}{M_{\rm Pl}} \cdot \underbrace{\frac{d\phi}{dr}\bigg|_{r_p}}_{\text{field gradient}} \cdot \underbrace{\frac{r_p}{v_p}}_{\text{perigee time}} \cdot \underbrace{J_2 \!\left(\frac{R_\oplus}{r_p}\right)^{\!2}}_{\text{non-radial fraction}} \cdot \underbrace{(\cos\delta_{\rm in} - \cos\delta_{\rm out})}_{\text{trajectory asymmetry}}
\end{equation}

Each factor has a distinct physical origin:

- Field amplitude excursion $d\phi/dr = (\Delta\phi / \lambda_T)\, e^{-h/\lambda_T}$: the clock-sector response strength at perigee altitude $h$, decaying exponentially with the GNSS-established relaxation length. Lower flybys experience stronger field excursions.

- Perigee dwell time $r_p / v_p$: the effective duration of the close encounter. Slower, lower flybys accumulate larger proper-time offsets.

- $J_2$ oblateness $J_2 (R_\oplus/r_p)^2$: the non-radial component of the offset arising from Earth's oblateness. The radial component is absorbed into the orbit determination program's estimate of $GM$; only the non-radial residual produces an apparent net velocity change.

- Trajectory asymmetry $\cos\delta_{\rm in} - \cos\delta_{\rm out}$: the difference in approach and departure $v_\infty$ declinations (from Anderson et al. (2008)). This factor determines how asymmetrically the spacecraft samples the oblate field. For symmetric trajectories ($\delta_{\rm in} \approx \delta_{\rm out}$), the non-radial impulse cancels and the predicted anomaly vanishes—correctly predicting null results for flybys such as MESSENGER, Rosetta 2007, and Rosetta 2009.

## 3.6 Robust Bayesian Fitting

The primary Step 008 coupling estimate is an inverse-variance scaling fit on the six S/N-qualified entries, and the Step 026 model-comparison layer uses Gaussian likelihoods with the variance updated at each trial. A Student's t-distribution likelihood with degrees of freedom $\nu = 3$ is used only in the auxiliary robust Bayesian/hierarchical checks, where it tests whether the conclusions are sensitive to outlier treatment in the small sample.

Primary fit (Step 008). After the pre-specified S/N and sign gates, each retained flyby maps the Step 007 prediction at $\beta_{\rm ref} = 10^{-4}$ to a single effective amplitude using the linear rescaling $\beta_{\rm fit} = \beta_{\rm ref}\,(\Delta v_{\rm obs}/\Delta v_{\rm TEP})$ implied by the canonical $\beta$-independent excursion normalization (Section 3.3). This is a deterministic per-flyby consistency check, not an iterative maximisation of a heavy-tailed likelihood; the linear scaling contrasts with the $(\Delta v)^{4/3}$ map arising from the $\beta$-dependence of the excluded inverse-power density minimum rather than from the canonical action.

Hierarchical population model (Step 015). The four-parameter MCMC layer uses independent Gaussian residuals for each flyby with variance $\sigma_{\rm pop}^2 + \sigma_{{\rm obs},i}^2$ in the log-likelihood (see `scripts/steps/step_015_hierarchical_bayesian.py`). Sampling targets the log-posterior $\ln p(\theta \mid {\rm data})$ under the stated priors; reported medians and credible intervals are standard MCMC summaries.

\begin{equation}
\ln \mathcal{L}_i = -\tfrac{1}{2}\left(\frac{\Delta v_{\rm obs,i} - \Delta v_{{\rm pred},i}(\theta)}{\sigma_i}\right)^2 - \tfrac{1}{2}\ln(2\pi\sigma_i^2), \qquad \sigma_i^2 = \sigma_{\rm pop}^2 + \sigma_{{\rm obs},i}^2
\end{equation}

Auxiliary tail diagnostics. Cochran's $Q$, $I^2$, and Student-$t$ critical values are used only when summarising scatter among the per-flyby $\beta_{A,i}$ and when constructing heterogeneity-aware error bars in Step 008 (`analyze_fit_quality`); they do not replace the primary scaling law above.

PPN constraint validation is reported in Section 3.9 and Section 4.6.

## 3.7 Statistical Analysis

The weighted mean $\beta_{\rm fit}$ across all detections is:

\begin{equation}
\bar{\beta}_{\rm fit} = \frac{\sum_i w_i \beta_{{\rm fit},i}}{\sum_i w_i}, \quad w_i = \frac{1}{\sigma_{\beta_{\rm fit},i}^2}
\end{equation}

with inverse-variance weights derived from propagated measurement uncertainties. The weighted standard error is:

\begin{equation}
\sigma_{\bar{\beta}_{\rm fit}} = \left(\sum_i w_i\right)^{-1/2}
\end{equation}

NEAR and Rosetta 2005 dominate the pooled estimate through their fitted-$\beta_{\rm fit}$ uncertainties ($\sigma_\beta = 8.85\times10^{-5}$ and $9.35\times10^{-5}$, supplying 50.5% and 45.3% of the inverse-variance weight, versus $3.10\times10^{-4}$ for Galileo 1990, $1.27\times10^{-2}$ for Galileo 1992, and formally divergent uncertainties for the near-zero-prediction Cassini and MESSENGER members).

Heterogeneity assessment: Following meta-analysis conventions (Higgins & Thompson, 2002), heterogeneity is quantified using:

\begin{equation}
Q = \sum_i w_i (\beta_{{\rm fit},i} - \bar{\beta}_{\rm fit})^2 \quad \text{(Cochran's Q)}
\end{equation}

\begin{equation}
I^2 = \max\!\left(0,\,\frac{Q - (n-1)}{Q}\right) \times 100\% \quad \text{(percentage variance due to heterogeneity; Higgins 2002)}
\end{equation}

An $I^2 > 75\%$ indicates extreme heterogeneity, justifying uncertainty inflation by $\sqrt{Q/(n-1)}$ to account for model scatter beyond measurement error.

Robustness verification: Step 008 parametric bootstrap ($10^4$ draws) yields median $\beta \approx 7.84 \times 10^{-3}$ with 95% interval $[5.58 \times 10^{-3},\,1.55 \times 10^{-2}]$, and leave-one-out recomputations $6.41 \times 10^{-3}$ (without NEAR), $7.48 \times 10^{-3}$ (without Galileo 1990), and $9.62 \times 10^{-3}$ (without Rosetta 2005). The stability coefficient $\approx 0.121$ is below the 0.5 robustness guideline, indicating moderate leave-one-out stability across the six-member gated ensemble.

- *Smooth bootstrap ($n = 10\,000$):* Resampling with replacement combined with Gaussian noise injection validates the weighted mean distribution and provides confidence intervals.

- *Leave-one-out cross-validation:* Systematically excluding each detection verifies that no single flyby dominates the conclusion. Stability coefficient < 0.5 indicates robustness.

## 3.8 Orbit Determination Filtering Mechanism (Hypothesis)

Modern orbit determination (OD) employs a multi-stage processing pipeline that may inadvertently filter TEP-like signals. Understanding this potential mechanism is relevant for interpreting why some flybys show null results despite TEP predictions. This remains a hypothesis requiring independent verification through raw DSN data analysis.

Standard OD processing chain:

- Raw Doppler measurements: Two-way/3-way Doppler tracking from DSN stations, typically at X-band (8.4 GHz) or Ka-band (32 GHz), with sampling rates of 1-60 Hz.

- Cycle-slip detection and correction: Automated algorithms detect discontinuities in phase measurements and correct them to maintain phase continuity.

- Outlier rejection: Measurements deviating by more than 3σ from the expected trajectory are flagged and removed as erroneous data points.

- Smoothing and averaging: Raw measurements are typically averaged over 10-60 second intervals to reduce noise and computational load.

- Bias estimation and removal: Systematic biases (e.g., station clock offsets, media delays) are estimated and subtracted from the measurements.

- Empirical acceleration estimation: To absorb unmodeled forces, OD fits empirical accelerations (constant, once-per-revolution, stochastic) that absorb any residual systematic errors.

- Residual analysis: Final residuals are examined; large residuals trigger additional data editing or model refinement.

Hypothesized filtering of TEP signals: TEP produces a sudden velocity shift precisely at perigee passage (±2 hours), characterized by:

- Sharp temporal structure (not gradual acceleration)

- Correlation with gravitational potential gradient

- Consistent amplitude across multiple spacecraft geometries

- Occurrence at a predictable location (perigee)

These characteristics could cause TEP signals to be treated as systematic errors in the OD pipeline:

- Outlier rejection: The sharp perigee anomaly could appear as an outlier in the Doppler residuals and be removed by the 3σ threshold.

- Empirical acceleration absorption: The sudden velocity shift could be absorbed by empirical acceleration terms, effectively modeling it as a force rather than a clock rate effect.

- Smoothing: Averaging over 10-60 second intervals could dilute the sharp perigee signal, reducing its amplitude.

- Bias estimation: The perigee anomaly could be partially absorbed into station bias estimates.

Proposed minimal OD approach for validation: To test whether TEP signals can be recovered from raw data, a minimal OD pipeline is recommended:

- Use reduced gravity field (10×10 instead of 50×50 or higher)

- Disable empirical acceleration estimation

- Disable outlier rejection (or use relaxed threshold)

- Use raw Doppler without smoothing

- Fit only initial state and solar radiation pressure coefficient

This minimal approach would preserve TEP signals while still providing adequate orbit determination for anomaly extraction. Where the pipeline reports perigee-window statistics from sequential pairwise Doppler differences (Steps 006 and 030), those quantities are explicitly *not* commensurate with published post-OD $\Delta v$ anomalies unless a batch OD residual chain is bound; model comparison for the flyby ensemble (Step 026) uses a fractional misspecification floor as the headline likelihood. Each signal-bearing model has variance $V_i=\sigma_i^2+(CV_\beta \hat y_i)^2$. Step 026 estimates $CV_\beta=\tau/\lvert\bar\beta\rvert$ from the restricted-template amplitude ratios by the DerSimonian–Laird method, using the inverse-variance mean in the denominator. The fractional scatter is 0.409 for nine rows and 0.408 for six. Holding this empirical coefficient fixed within each fit, $\sum_i[\ln(2\pi V_i)+(y_i-\hat y_i)^2/V_i]/2$ is minimized while updating the variance at every trial. The flexible design fits the gradient coefficient, the disformal coefficient and a constant jointly, with positive gradient amplitude and unconstrained disformal sign. Multiple starting points include full-rank three-row interpolations. Each leave-one-out fold re-estimates the scatter and coefficients on the training rows before scoring the omitted observation. All predictions use the same precomputed geometry templates. The zero model receives no fractional scatter, making its score sensitive to small quoted errors. For the shared additive comparison, a single dispersion is estimated from observed shifts by the same random-effects method and its variance is added to each observational variance. Both comparisons refit scatter on the training rows in each spacecraft fold.

## 3.9 PPN Constraints and Cassini Solar Conjunction

Across Paper 0's Causal Area Reciprocity matter-metric family ($\tilde\gamma_{ij} = A_{\rm loc}^{-2\sigma}\gamma_{ij}$ at fixed cosmic epoch $A_{\rm sp}(t_0)=1$), the linear PPN parameter deviation at $B_{\rm eff}=0$ is

\begin{equation}
\begin{aligned}
\alpha_{\rm eff}^{(\odot)} &= S_\Sigma^{(\odot)}\,\alpha_0, \\
\gamma_{\rm PPN} - 1 &= -\frac{2(1-\sigma)\beta_A^2\,S_\Sigma^{(\odot)}}{1 + 2\beta_A^2\,S_\Sigma^{(\odot)}} \equiv 0 \quad (\text{canonical }\sigma=1\text{ reciprocal closure},\ B_{\rm eff}=0), \\
&\quad \left(\sigma=0\text{ diagnostic comparator: } -\frac{2\beta_A^2\,S_\Sigma^{(\odot)}}{1 + 2\beta_A^2\,S_\Sigma^{(\odot)}} \simeq -2\beta_A^2\,S_\Sigma^{(\odot)}\right), \\
&\quad \left(\text{isotropic comparator: } -\frac{4\beta_A^2\,S_\Sigma^{(\odot)}}{1 + 2\beta_A^2\,S_\Sigma^{(\odot)}} \simeq -4\beta_A^2\,S_\Sigma^{(\odot)}\right)
\end{aligned}
\end{equation}

where $\gamma$ is the PPN parameter, $\alpha_0 = \sqrt{2}\,\beta_A = -\sqrt{2}$ is the DEF-normalized coupling ($\beta_A = -1$ frozen), and $S_\Sigma^{(\odot)}$ is the Solar-System source-charge screening factor. On the canonical $\sigma=1$ reciprocal light-cone closure ($\Phi_{\rm lens}\equiv\Phi_{\rm dyn}$; Paper 0 §7), linear $\gamma_{\rm PPN} - 1 \equiv 0$ holds identically at $B_{\rm eff}=0$, while kinetically dressed transverse disformal coupling at natural $B_0=+1$ contributes $\delta\gamma_{\rm disf}=+4.62\times 10^{-8}$ at $1.6\,R_\odot$ ($498\times$ below Cassini's uncertainty). The non-reciprocal $\sigma=0$ lapse-only form ($-2\beta_A^2 S_\Sigma^{(\odot)}$) and isotropic-conformal form ($-4\beta_A^2 S_\Sigma^{(\odot)}$) are retained strictly as conservative diagnostic comparators. The Cassini solar conjunction experiment provides the tightest bound on the post-Newtonian light-propagation sector, measuring the gravitationally induced frequency shift of radio photons exchanged with the spacecraft and obtaining $\gamma = 1 + (2.1 \pm 2.3) \times 10^{-5}$. The Earth-vicinity flyby response geometry $S_\oplus(r)$ is a distinct projection of the same environment-dependent scalar configuration; it governs the flyby impulse but is not the Cassini source-charge parameter.

Cassini constrains the reciprocity-even radio light-time observable in the screened solar-system environment. In the TEP decomposition, this constrains three specific sectors:

A. Gravitational/light-propagation sector (directly constrained): Cassini requires that any unscreened solar scalar charge, any long-range conformal/disformal coupling affecting the radio link, or any deviation in the solar-system Shapiro sector be smaller than roughly the measured $\gamma$ uncertainty: $|\gamma - 1| \lesssim 2.3 \times 10^{-5}$.

B. Conformal clock-sector structure (not directly tested): On Paper 0's canonical $\sigma=1$ reciprocal light-cone closure, $\Phi_{\rm lens}\equiv\Phi_{\rm dyn}$ enforces $\gamma_{\rm PPN}=1$ identically at linear order for $B_{\rm eff}=0$, while a purely conformal rescaling $\tilde g_{\mu\nu} = A^2(\phi)g_{\mu\nu}$ preserves null cones directly. Therefore, a clock-sector field satisfies Cassini automatically when the solar shear and disformal light-propagation shifts remain within the conjunction bound.

C. Screening sector (boundary condition): For the solved high-acceleration solar configuration, where the kinetic response suppresses Temporal Shear, then Cassini becomes a boundary condition: $\Sigma_\mu = \nabla_\mu \ln A \approx 0$ in the solar-system Shapiro regime. This is not a weakness but exactly how the theory must be formulated.

Therefore Cassini should be treated not as irrelevant to TEP, but as a stringent boundary condition: a viable TEP model must reduce to the GR PPN light-propagation limit near the Sun while reserving its discriminating predictions for observables outside the Cassini measurement class (spatial clock covariance, one-way residual shear, low-density temporal-shear recovery).

The deep potential well of the Sun suppresses Temporal Shear toward zero, providing screening in the solar environment. The UCD-derived characteristic ratio $S_{\oplus} \approx 0.35$ at Earth's surface calibrates the clock-sector response profile along flyby trajectories, while the solar-screening calculation (Section 4.6.1a) shows that the effective coupling along the Cassini radio path also remains below the Cassini bound.

## 3.10 Plasma Modulation

The Cassini flyby exhibits a near-cancellation regime where the conformal-gradient term is negative ($-1.16\times 10^{-5}$ mm/s) and the disformal excess is positive ($+5.27\times 10^{-7}$ mm/s), yielding a numerically negligible negative total ($-1.11\times 10^{-5}$ mm/s) at the reference coupling. The historical sign mismatch was a catalogue transcription artifact: the primary-source anomaly is itself negative (−2 ± 1 mm/s, Anderson et al. 2008), so the predicted sign agrees and the residual gap is one of magnitude — corrected in the present re-transcribed catalogue. Plasma-dependent attenuation is treated as a secondary modulation effect.

The plasma density along the flyby trajectory is computed using:

\begin{equation}
n_{\rm plasma}(h) = n_{\rm iono}(h) + n_{\rm mag}(h)\end{equation}

Step 033 estimates the ionospheric density at each sampled position and time. Step 017 adds the magnetospheric contribution at the catalogue altitude. In the primary response the resulting density enters only through the bounded factor $(1+n_e/5000)^{-0.3}$. This empirical prescription gives 0.431 for NEAR, 0.506 for Galileo 1990, 0.203 for Galileo 1992 and 0.494 for Juno. The factor is positive throughout, so it can alter the relative amplitudes and the fitted coefficient without reversing the gradient sign.

For comparison Step 017 stores $\exp(-n_e/n_{\rm ref})$, using the median of the 12 profile maxima as the reference density. The exponential would attenuate NEAR by a factor of $2.86\times10^{-9}$. It and the separate plasma sign diagnostic are excluded from the fitted shifts. Step 026b repeats the fits with the bounded factor set to unity.

## 3.11 UCD-Motivated Temporal Topology Derivation

To eliminate systematic bias from phenomenological suppression factors, $R_{\rm sol}$ and the characteristic suppression $S_{\oplus}$ are derived from the Temporal Topology Saturation Scale (UCD) saturation model. The saturation radius is calculated from the UCD ansatz using Earth's total mass and the saturation scale $\rho_T \approx 20$ g/cm³, a scale established across astrophysical systems from dwarf-galaxy cores to galaxy-cluster halos (Paper 6; Schive et al. 2014; Mocz et al. 2018). GNSS atomic-clock correlation analysis (Step 016) yields a covariance decay length $L_c \approx 4201$ km. Under the corpus's terrestrial calibration ansatz — the Paper 6 §2 transfer sketch, which identifies $L_c$ with the network-projected scale of the exterior clock-transport field at $\mathcal{O}(1)\times R_T(M_\oplus)$ — inverting the saturation formula returns $\rho_T \approx 19.2$ g/cm³, within 3.9% of the adopted 20 g/cm³. Because the adopted $\rho_T$ is itself anchored on $L_c$, this agreement is a shared-input consistency check (the global anchor recovered at its own terrestrial calibration point), not an independent validation; what it does establish is that the density scale carries no tuning to Earth flyby data.

\begin{equation}
R_{\rm sol} = \left(\frac{3 M_{\oplus}}{4\pi\rho_T} \right)^{1/3} \approx 4146 \text{ km}\end{equation}

This yields the UCD saturation estimate anchored on the terrestrial GNSS scale ($L_c = 4201$ km → $\Delta R/R = 0.34$, 2% agreement with the terrestrial calibration anchor):

\begin{equation}
\frac{\Delta R}{R} = \frac{R_\oplus - R_{\rm sol}}{R_\oplus} = 0.349 \approx 0.35\end{equation}

The systematic uncertainty on $\rho_T = 20 \pm 7$ g/cm³ (35%) from Paper 6 (UCD) — a formal scaling constant of the $R_T(M)$ mass relation, not a literal interior density — propagates to $\Delta R_{\rm sol} \approx \pm 540$ km ($\sim$13%) and $\Delta S_{\oplus} \approx \pm 0.09$ ($\sim$25%). The GNSS comparison ($L_c = 4201 \pm 1967$ km, Step 016) verifies that the adopted global value remains consistent with its own terrestrial calibration anchor under the Paper 6 §2 identification; it is not an independent determination. The independent empirical content entering the prior is instead supplied by the cross-scale astrophysical consistency of $\rho_T$ (Paper 6) and the flyby altitude-threshold check (Step 010, approach 5). Together, these constraints establish $S_{\oplus} = 0.35^{+0.09}_{-0.09}$ as a rigorously derived prior.

## 3.12 Cosmographic Temporal Shear Modulation Analysis

A deeper TEP prediction is that the disformal coupling term depends on the total velocity in the ambient-field rest frame — the frame in which the spatial gradient of the cosmological temporal field vanishes. If the CMB dipole frame approximates this frame, the Solar System's ~370 km/s bulk motion toward (RA, Dec) = (167.94°, −6.93°) provides a cosmographic modulation of the effective coupling strength. Step 040 tests this using full 3D spacecraft state vectors from JPL Horizons, computing heliocentric distance, CMB dipole projection, and disformal enhancement proxies. With only n = 9 flybys carrying both reconstructed 3D state vectors and a catalogued anomaly value or published bound (the three modern passes lack a published anomaly), all cosmographic tests remain exploratory; the full extraction protocol is documented in the Step 040 pipeline output.

## 4. Results

## 4.1 Individual Flyby Fits

The six individual fits rescale each nonzero reference prediction to its observation. This identity checks normalization. Sections 4.5 and 4.7 test predictions across flybys.

Table 3: Individual Response Amplitudes at the Measured Shift

| Spacecraft | Date | Observed and fitted (mm/s) | Fitted β | Standard error |
| --- | --- | --- | --- | --- |
| NEAR | 1998-01-23 | 13.46 | $9.16 \times 10^{-3}$ | $8.85 \times 10^{-5}$ |
| Galileo 1990 | 1990-12-08 | 3.92 | $1.52 \times 10^{-2}$ | $3.10 \times 10^{-4}$ |
| Cassini | 1999-08-18 | -2.0 | $1.80 \times 10^{1}$ | $8.99 \times 10^{0}$ |
| Galileo 1992 | 1992-12-08 | -4.6 | $5.83 \times 10^{-2}$ | $1.27 \times 10^{-2}$ |
| Rosetta 2005 | 2005-03-04 | 1.8 | $5.61 \times 10^{-3}$ | $9.35 \times 10^{-5}$ |
| MESSENGER 2005 | 2005-08-02 | 0.02 | $3.26 \times 10^{1}$ | $1.63 \times 10^{1}$ |

The inverse-variance mean is $\beta_{\rm fit}=7.80 \times 10^{-3}$ with formal uncertainty $6.29 \times 10^{-5}$ and Birge-scaled uncertainty $1.04 \times 10^{-3}$. The random-effects estimate is $1.09 \times 10^{-2} \pm 1.82 \times 10^{-3}$ with between-flyby dispersion $\tau=3.18 \times 10^{-3}$. NEAR and Rosetta 2005 supply 50.5% and 45.3% of the total weight.

Table 4 shows the component-level breakdown for the six gated detections.

Table 4: Response at Reference Amplitude 0.0001 (mm/s)

| Flyby | Gradient | Disformal excess | Sum |
| --- | --- | --- | --- |
| NEAR | +0.12458 | +0.022315 | +0.14689 |
| Galileo 1990 | +0.024696 | +0.0011489 | +0.025845 |
| Cassini | -1.1644e-05 | +5.2685e-07 | -1.1117e-05 |
| Galileo 1992 | -0.016428 | +0.0085422 | -0.0078861 |
| Rosetta 2005 | +0.031929 | +0.00017278 | +0.032102 |
| MESSENGER 2005 | +6.1255e-08 | +9.6153e-12 | +6.1264e-08 |

## 4.1.2 Trajectory integration check

Step 026b integrates the same response along the archived minute samples for all nine observed encounters. Flexible TEP gives a disformal multiplier of −1.47 compared with −1.49 at perigee. The restricted and Anderson BICs are 31.77 and 34.27 under integration, favoring restricted TEP by 2.50 units. Section 4.5 reports the predictive comparison. The idealized trajectories of Step 019 and the separately normalized Step 011 calculation are separate diagnostics.

## 4.2 Hierarchical Bayesian Model Results

### 4.2.1 Per-flyby amplitudes

Dividing by a near-zero response yields very large ratios for Cassini and MESSENGER. Their formal amplitude estimates therefore have negligible statistical weight. Among the four informative encounters the inferred amplitudes span a factor of 10.4.

### 4.2.2 Hierarchical inference

Step 015 uses the six calibration rows and a lognormal amplitude prior centered on 0.00780 with log width 0.536. The posterior median is 0.00903 (16th–84th percentiles 0.00699–0.01179). The disformal parameter is $0.027\pm0.031$, residual scatter $1.32\pm0.53$ mm/s and residual modulation $0.063\pm0.257$ (medians and standard deviations). Holding the other parameters at their medians, the likelihood peaks at 0.00956, 1.55 log units above the Step 008 centre. The hierarchical fit imposes a positive lognormal prior on the disformal parameter and divides it by 0.05 to obtain the multiplier used in Section 4.5. Its median therefore corresponds to a multiplier of 0.54. The empirical amplitude prior reuses the calibration data. The nine-row sign test below allows both signs and uses a different likelihood.

## 4.3 Deterministic Geometry Modulation Analysis

For the nine published measurements, the Spearman correlation of absolute asymmetry with absolute anomaly is 0.303 (p = 0.429). The seven numerically nonzero entries give 0.685 (p = 0.090), including the sub-threshold Rosetta 2007 value. The six calibration entries give 0.66 (p = 0.156). The absolute reference prediction gives ρ = 0.286 (p = 0.456) across the nine published values. Three unreported cases are excluded from all these tests. Section 4.7 lists the classifications.

## 4.4 Disformal Transition Criterion Results

Let $a=\cos\delta_{\rm in}-\cos\delta_{\rm out}$ and $G$ denote the signed gradient prediction. The nominal multiplier is $S=1+|a|(S_{\rm raw}-1)$ and the additive disformal term is $D=G(S-1)$. At positive fitted amplitude the sign of the combined signal is set by $G[1+b_{\rm disf}(S-1)]$. The raw high-speed branch can be negative while $S$ remains positive. Galileo 1990 has $S=1.0465$ and Galileo 1992 has $S=0.4800$. Both have positive $D$, since the 1992 gradient is negative. A negative coefficient reduces the 1990 signal and makes the 1992 signal more negative before adding the fitted offset. The fitted coefficient and the direction of a measured anomaly answer different questions.

## 4.4a Full-Catalog Raw Stress Test

At the Step 008 pooled amplitude, the diagonal error calculation adds the squared amplitude error times each squared template derivative to the observational variance. Using the same weights for both means gives log likelihoods −159.82 for zero and −37.61 for TEP, $\Delta\log L \approx 122.22$ and $\Delta\chi^2=244.43$. A common amplitude induces correlated errors. With the corresponding rank-one covariance the gain remains positive at +27.75 (χ² 1443.00 and 1387.50). Both scores reuse calibration data and neither is independent evidence for an amplitude detection.

## 4.5 Bayesian Model Comparison

The four-tier model comparison below evaluates Null, Anderson, TEP restricted, and TEP flexible models on the full catalog of nine flybys with published observations (n = 9), using Gaussian likelihoods and systematic uncertainty from the Step 026 heterogeneity budget. The TEP restricted amplitude $\beta_{\rm fit}$ is fitted on the six-member sign-gated ensemble (all published detections now pass the sign gate on the corrected catalogue), then applied to the full n = 9 catalog for the model-comparison likelihood. This tests whether a coupling inferred from the detections also compresses the full catalog.

### 4.5.1 Model Definitions and Parameter Status

Table 5 summarizes the four model tiers and their parameter specifications.

Table 5: Model Definitions and Parameter Status

| Model | Fitted Parameters | Pre-specified Quantities | Description |
| --- | --- | --- | --- |
| Null ($M_0$) | 0 | — | Predicts $\Delta v = 0$ for all flybys. |
| Anderson Empirical ($M_A$) | 1 (A); offset fixed to zero | Geometry (declinations) from JPL Horizons | $\Delta v = A v_\infty (\cos\delta_{\rm in} - \cos\delta_{\rm out})$. This is a fitted-amplitude Anderson-shaped comparator, distinct from the published fixed-coefficient law. The asymptotic speeds are reconstructed from archived geocentric orbital energies; perigee latitude is not required. |
| TEP Restricted ($M_{\rm T}^{\rm res}$) | 1 ($\beta_{\rm fit}$) | $\lambda_T = 4200$ km (Step 016); $S_\oplus \approx 0.35$ (UCD Step 010); $v_{\rm trans} \approx 16.8$ km/s (empirical template scale); geometry from JPL Horizons | $\Delta v = dv_{\rm pred}^{\rm base}(\beta_{\rm fit}/\beta_{\rm ref})$. The envelope is held fixed within the fit. |
| TEP Flexible ($M_{\rm T}^{\rm flex}$) | 3 ($\beta_{\rm fit}$, $b_{\rm disf}$, offset) | Same pre-specified quantities as restricted | $\Delta v = (\beta_{\rm fit}/\beta_{\rm ref})(dv_{\rm grad} + b_{\rm disf} \, dv_{\rm disf}) + \text{offset}$. Allows disformal amplitude and residual modulation (plasma, OD) to vary freely. |

### 4.5.2 Log-likelihoods and Information Criteria

For the nine published measurements Step 026 gives the following conditional scores.

- Null: log L = -8364.87, AIC = 16729.7, BIC = 16729.7, AICc = 16729.74

- Anderson-shaped: log L = -15.03, AIC = 32.1, BIC = 32.3, AICc = 32.64

- TEP restricted: log L = -14.60, AIC = 31.2, BIC = 31.4, AICc = 31.78

- TEP flexible: log L = -7.52, AIC = 21.0, BIC = 21.6, AICc = 25.85

- TEP restricted pure-geometry ($F_{\rm plasma} = 1$, removing two heuristic IRI plasma knobs): BIC = 22.89 versus 40.17 for Anderson ($\Delta\mathrm{BIC} = -17.28$), improving the held-out Galileo 1992 prediction more than threefold from $-0.67$ to $-2.15$ mm/s while preserving both Galileo signs (Section 4.5.4)

![Altitude versus flyby anomaly correlation](figures/step037_figure1_altitude_anomaly.png)

Figure 1: Perigee altitude versus published Earth flyby anomaly across the nine reported encounters ($\rho = -0.65$, $p = 0.06$, $n = 9$; Step 037), illustrating steep high-altitude suppression above $\sim 2{,}500$ km.

![Fitted trajectory-response amplitude beta_fit by spacecraft](figures/step037_figure2_beta_comparison.png)

Figure 2: Per-encounter fitted trajectory-response amplitudes $\beta_{\rm fit}$ compared against the pooled inverse-variance mean ($7.80 \times 10^{-3}$) and random-effects estimate ($1.09 \times 10^{-2}$; Step 037).

![Solar-System PPN constraints and Cassini compliance](figures/step037_figure3_ppn_constraints.png)

Figure 3: Solar-System PPN $\gamma$ compliance comparing the Cassini conjunction bound against Paper 0's canonical $\sigma = 1$ reciprocal closure ($B_0 = +1$ disformal shift $+4.62 \times 10^{-8}$, $498\times$ below Cassini) and the $\sigma = 0$ diagnostic comparator (Step 037).

![Earth-vicinity Temporal Topology radial screening profile](figures/step037_figure4_screening_profile.png)

Figure 4: Earth-vicinity Temporal Topology radial profile showing the clock-amplitude scale $R_{\rm sol} \approx 4{,}146$ km and flyby perigee altitudes (Step 037).

### 4.5.3 Information criteria and spacecraft holdouts

Subtracting the restricted BIC from the Null gives $\Delta$BIC $\approx 16698.3$ and from Anderson gives $\Delta$BIC $\approx 0.86$. The Akaike weights are 92.2% for flexible TEP, 4.7% for TEP restricted and 3.1% for Anderson. With n < 10 the BIC approximation to posterior odds is unreliable. The zero model lacks fractional scatter. All comparisons condition on fixed envelope choices.

For the six calibration rows, Null log L = -8368.02 and TEP restricted log L = -14.64. Anderson has the lowest BIC (13.12), followed by flexible TEP (20.29) and restricted TEP (31.08). With shared additive scatter of 2.043 mm/s across nine rows, restricted TEP leads (39.18), followed by Anderson (39.72) and flexible TEP (41.57).

The full fractional fit gives restricted amplitude 0.01101. The flexible fit gives amplitude 0.01185, disformal multiplier −1.487 and offset +0.0157 mm/s. Holding the scatter rule fixed and including an offset gives log likelihood −13.04 at nominal multiplier +1, −9.25 at zero, −9.25 with a nonnegative multiplier and −7.52 with either sign allowed. A difference of 1.72 log units separates the two sign constraints. The data offer modest discrimination of the sign.

Leave-one-out log scores sum to −16.20 for Anderson, −22.31 for restricted TEP and −17.84 for flexible TEP. Grouping repeated encounters gives six overlapping training splits for the nine scored rows. Table 6 reports summed plug-in log scores, with larger values preferred. The training scatter is re-estimated for each model comparison and fold, so comparisons across different envelope choices are exploratory.

Table 6: Hold Out All Encounters of One Spacecraft Together

| Geometry and scatter | Anderson | Restricted | Flexible |
| --- | --- | --- | --- |
| Perigee, fractional | -15.42 | -26.10 | -36.82 |
| Separate arcs, fractional | -15.22 | -26.46 | -37.47 |
| Sampled states and arcs, fractional | -15.16 | -26.68 | -37.83 |
| Integrated, fractional | -14.39 | -33.53 | -46.13 |
| Geocentric speed only, fractional | -17.57 | -18.31 | -37.40 |
| Plasma factor set to unity, fractional | -15.23 | -31.65 | -27.54 |
| Perigee, additive | -34.35 | -25.15 | -70.38 |
| Integrated, additive | -34.35 | -23.03 | -64.92 |

With shared scatter, withholding NEAR alone contributes 8.72 of the 9.20 log-unit advantage of restricted TEP over Anderson. Juno contributes another 2.65 units. The remaining cases collectively favor Anderson. Omitting Juno leaves the fractional training scatter essentially unchanged (0.4085 full catalogue vs 0.4074 without Juno), confirming that adopting the primary-source $0.0 \pm 1.0$ mm/s trajectory-reconstruction bound (Thompson et al. 2014) eliminates the artificial scatter inflation caused by equating per-point carrier Doppler precision ($0.02$ mm/s) with asymptotic $\Delta v_\infty$ uncertainty.

### 4.5.4 Galileo as a test of extrapolation

Training without either Galileo encounter leaves seven rows. The observed shifts are +3.92 and −4.60 mm/s in chronological order. Fractional-scatter predictions are (+2.83, −3.20) for Anderson, (+1.65, −0.50) for restricted TEP and (+1.41, +1.92) for flexible TEP. With additive scatter they are (+3.53, −3.99), (+2.21, −0.67) and (+0.96, +2.74). Both restricted fits recover the two signs. The amplitude shortfall is largest in 1992.

Removing Galileo drives the fractional multiplier to +7.16, reversing the 1992 flexible prediction to +1.92 mm/s. Removing the intercept still gives (+1.41, +1.87) mm/s (multiplier +7.02). Setting the disformal excess to zero gives (+1.81, −1.18) with an intercept, recovering both signs. The sign reversal in the unconstrained holdout thus arises in the fitted velocity term. Independent two-hour arcs give +6.94 in the same fold. Varying the extraction time from half an hour to four hours preserves both geometric signs.

Setting the plasma factor to unity moves the full fit to −0.028 and lowers the restricted BIC to 22.89 versus 40.17 for Anderson. The omitted-Galileo multiplier moderates to +0.65, returning (+2.07, −2.15) mm/s with both signs preserved. Using geocentric speeds alone gives omitted-Galileo multiplier +85.66 and flexible Galileo predictions (+1.09, −0.17) mm/s. The projected velocity controls extrapolation while plasma weighting influences the full-sample sign estimate. These comparisons reuse the same catalogue and cannot select a preferred physical prescription independently.

The fitted $\beta_{\rm fit}$ values are flyby trajectory-response amplitudes, not PPN $\gamma$ predictions. Cassini PPN compliance is evaluated through the solar source-charge projection $\alpha_{\rm eff}^{(\odot)} = S_\Sigma^{(\odot)}\alpha_0$ (Section 4.6.1a). The inverse-variance mean is $\beta_{\rm fit}=7.80 \times 10^{-3}$ with formal uncertainty $6.29 \times 10^{-5}$ and Birge-scaled uncertainty $1.04 \times 10^{-3}$. The random-effects estimate is $1.09 \times 10^{-2} \pm 1.82 \times 10^{-3}$ with between-flyby dispersion $\tau=3.18 \times 10^{-3}$. The solar source-charge projection in Section 4.6.1a evaluates Cassini compliance under Paper 0's canonical $\sigma=1$ reciprocal light-cone closure, where linear $\gamma_{\rm PPN}-1\equiv 0$ identically at $B_{\rm eff}=0$ and kinetically dressed disformal coupling at natural $B_0=+1$ contributes $\delta\gamma_{\rm disf}=+4.62\times 10^{-8}$ at $1.6\,R_\odot$ ($498\times$ below Cassini's $2.3\times 10^{-5}$ uncertainty). On the historical $\sigma=0$ lapse-only diagnostic comparator, the same two-branch kinetic-operator evaluation gives $y_{\rm tb}(1.6\,R_\odot)=2.16\times 10^{-8}$ ($\gamma_{\rm PPN}-1=-4.32\times 10^{-8}\ll 2.3\times 10^{-5}$, and Paper 0's canonical source-charge convention $S_\Sigma^{(\odot)}\sim 2\times 10^{-6}$ sits inside the $\sigma=0$ diagnostic ceiling $S_\Sigma^{(\odot)}\lesssim 1.15\times 10^{-5}$ and the isotropic-conformal comparator $5.8\times 10^{-6}$), while the nested two-body operator evaluates to $\mathcal S_\Sigma \sim 10^{-15}$ along the 1 AU path. This supports Temporal Topology screening in the solar environment without overstating the margin.

## 4.6 PPN Constraints and Validation

### 4.6.1 PPN Constraint Derivation

The PPN (Parametrized Post-Newtonian) formalism characterizes deviations from General Relativity. For scalar-tensor theories with conformal coupling $A(\phi) = \exp(\beta_A \phi/M_{\rm Pl})$, the PPN parameter $\gamma$ across the Causal Area Reciprocity matter-metric family $\tilde g_{\mu\nu}=-A_{\rm loc}^2(u_{\rm grav}(\mathbf x))U_\mu U_\nu+A_{\rm loc}^{-2\sigma}(u_{\rm grav}(\mathbf x))A_{\rm sp}^2(u_{\rm drift}(t,\mathbf x))\Pi_{\mu\nu}+B_{\rm eff}(u_{\rm grav},\xi_{\rm grav})\bigl[\nabla_\mu\phi\nabla_\nu\phi-(U\cdot\nabla\phi)^2U_\mu U_\nu\bigr]$ (Paper 0 §2.2, Steps 80, 86; $\gamma_{\rm PPN}-1\equiv 0$ at linear order on the canonical $\sigma=1$ reciprocal closure, bounded by $2\beta_A^2 S_\Sigma^{(\odot)}$ on the $\sigma=0$ lapse-only diagnostic and $4\beta_A^2 S_\Sigma^{(\odot)}$ on the isotropic-conformal benchmark) satisfies:

\begin{equation}
|\gamma - 1| \approx 2|1-\sigma|\,\beta_A^2\,S_\Sigma^{(\odot)} \quad \left(\equiv 0\text{ on canonical }\sigma=1;\ 2\beta_A^2 S_\Sigma^{(\odot)}\text{ on }\sigma=0;\ 4\beta_A^2 S_\Sigma^{(\odot)}\text{ isotropic}\right)
\end{equation}

Derivation (Paper 0, Sec. 7, Steps 80, 86): in the screened-source limit the photon probe is unscreened while the source charge is suppressed, so across the Causal Area Reciprocity family $\gamma_{\rm PPN} - 1 = -2(1-\sigma)\beta_A^2 S_\Sigma/(1 + 2\beta_A^2 S_\Sigma)$ ($\equiv 0$ at linear order on $\sigma=1$, $-2\beta_A^2 S_\Sigma/(1 + 2\beta_A^2 S_\Sigma)$ on the $\sigma=0$ diagnostic, and $-4\beta_A^2 S_\Sigma/(1 + 2\beta_A^2 S_\Sigma)$ on the isotropic-conformal benchmark), linear in $S_\Sigma$, with $\alpha_{\rm eff} = S_\Sigma\,\alpha_0$ and $\alpha_0 = \sqrt{2}\,\beta_A$ the DEF-normalized microscopic coupling. The Cassini source-charge ceiling is $\alpha_{\rm eff}^{(\odot)} = S_\Sigma^{(\odot)}\alpha_0$, giving $|\gamma - 1| \lesssim 2\beta_A^2 S_\Sigma^{(\odot)}$ ($4\beta_A^2 S_\Sigma^{(\odot)}$ isotropic) for conservative diagnostic comparisons to Cassini (with linear slip vanishing identically on $\sigma=1$). The Earth-vicinity flyby response geometry $S_\oplus$ is a distinct projection and is not the Cassini source-charge parameter.

The fitted $\beta_{\rm fit}$ values are flyby trajectory-response amplitudes for Earth-vicinity geometry, distinct from the Cassini source-charge parameter $\alpha_{\rm eff}^{(\odot)} = S_\Sigma^{(\odot)}\alpha_0$. The Earth-screened flyby response amplitudes $\beta_{\rm fit} \times S_\oplus$ are:

- NEAR: $\beta_{\rm fit} \times S_\oplus = 3.20 \times 10^{-3}$

- Galileo 1990: $\beta_{\rm fit} \times S_\oplus = 5.30 \times 10^{-3}$

- Galileo 1992: $\beta_{\rm fit} \times S_\oplus = 2.04 \times 10^{-2}$

- Rosetta 2005: $\beta_{\rm fit} \times S_\oplus = 1.96 \times 10^{-3}$

- Cassini and MESSENGER: formally gated but unconstrained (reference prediction $\approx 0$); Cassini PPN compliance is evaluated through the solar source-charge projection $\alpha_{\rm eff}^{(\odot)} = S_\Sigma^{(\odot)}\alpha_0$ (Section 4.6.1a), not through the flyby amplitudes.

These are trajectory-response amplitudes, not PPN $\gamma$ predictions. Cassini PPN compliance is evaluated through the solar source-charge projection $\alpha_{\rm eff}^{(\odot)} = S_\Sigma^{(\odot)}\alpha_0$ (Section 4.6.1a), not through the fitted flyby amplitudes.

### 4.6.1a Solar-Screening PPN Check for Cassini

The Cassini Shapiro-delay measurement constrains the scalar field along the radio path during solar conjunction, not at Earth's surface. Cassini PPN compliance is evaluated through the solar source-charge projection, not through the fitted flyby amplitudes. Following the Jakarta mapping (Paper 0, §7):

\begin{equation}
\begin{aligned}
\alpha_{\rm eff}^{(\odot)} &= S_\Sigma^{(\odot)}\,\alpha_0, \\
\gamma_{\rm PPN} - 1 &= -\frac{2(1-\sigma)\beta_A^2\,S_\Sigma^{(\odot)}}{1 + 2\beta_A^2\,S_\Sigma^{(\odot)}} \equiv 0 \quad (\text{canonical }\sigma=1\text{ reciprocal closure},\ B_{\rm eff}=0), \\
&\quad \left(\sigma=0\text{ diagnostic comparator: } -\frac{2\beta_A^2\,S_\Sigma^{(\odot)}}{1 + 2\beta_A^2\,S_\Sigma^{(\odot)}} \simeq -2\beta_A^2\,S_\Sigma^{(\odot)}\right), \\
&\quad \left(\text{isotropic comparator: } -4\beta_A^2\,S_\Sigma^{(\odot)}\right),
\end{aligned}
\end{equation}

where $\alpha_0 = \sqrt{2}\,\beta_A$ is the DEF-normalized bare microscopic coupling and $S_\Sigma^{(\odot)}$ is the solar Temporal-Topology screening factor. On Paper 0's canonical $\sigma=1$ reciprocal light-cone closure ($\Phi_{\rm lens}\equiv\Phi_{\rm dyn}$), linear $\gamma_{\rm PPN}=1$ holds identically at $B_{\rm eff}=0$, clearing Cassini's $|\gamma - 1| < 2.3\times 10^{-5}$ automatically while kinetically dressed disformal coupling at natural $B_0=+1$ gives $\delta\gamma_{\rm disf}=+4.62\times 10^{-8}$ at $1.6\,R_\odot$ ($498\times$ below the Cassini uncertainty). As conservative non-reciprocal diagnostic comparators with $\beta_A = -1$ (Paper 0 §7, Step 80), the Cassini bound $|\gamma - 1| < 2.3\times 10^{-5}$ maps to:

\begin{equation}
\begin{aligned}
S_\Sigma^{(\odot)} &\lesssim \frac{2.3\times 10^{-5}}{2\beta_A^2} \approx 1.15\times 10^{-5} \quad (\sigma=0\text{ diagnostic comparator}), \\
&\quad \left(\text{isotropic comparator: } \frac{2.3\times 10^{-5}}{4\beta_A^2} \approx 5.8\times 10^{-6}\right).
\end{aligned}
\end{equation}

Cassini constrains the solar exterior propagation sector, not the Earth-vicinity flyby response $S_\oplus$. Even on the non-reciprocal diagnostic comparators, Paper 0's canonical source-charge convention $S_\Sigma^{(\odot)} \sim 2\times 10^{-6}$ satisfies $S_\Sigma^{(\odot)} \lesssim 1.15\times 10^{-5}$ ($\sigma=0$) and $5.8\times 10^{-6}$ (isotropic) comfortably; the two-branch kinetic-operator evaluation on the solar field returns $y_{\rm tb}(1.6\,R_\odot)=2.16\times 10^{-8}$ — yielding $\gamma_{\rm PPN}-1\equiv 0$ at $B_{\rm eff}=0$ and $\delta\gamma_{\rm disf}=+4.62\times 10^{-8}$ at $B_0=+1$ on canonical $\sigma=1$, versus $\gamma_{\rm PPN}-1=-4.32\times 10^{-8}$ on the $\sigma=0$ diagnostic comparator — and $\mathcal R \sim 1.6\times 10^{-15}$ (order $10^{-15}$) for nested two-body shear along the 1 AU path (Paper 0 Appendix E). The flyby response and the solar PPN source charge are therefore treated as distinct environmental projections of the same scalar configuration.

### 4.6.2 Sensitivity Analysis

To assess robustness, the TEP model is tested against variations in key parameters. Table 7 shows how results change when parameters are varied within physically plausible ranges:

Table 7: Sensitivity Analysis — Parameter Variations

| Parameter | Nominal Value | Tested Range | Fit stable? | Impact on β |
| --- | --- | --- | --- | --- |
| Geometric suppression factor ($S_\oplus$) | 0.35 | 0.30 – 0.50 | ✓ Yes (all values) | ±6% |
| Relaxation length ($\lambda_T$) | 4200 km | 2000 – 8000 km | ✓ Yes (within range) | ≲50% (sensitivity coefficient 0.36) |
| J2 coefficient | 1.08263×10⁻³ | ±0.1% | ✓ Yes | <1% |
| J3 coefficient | -2.54×10⁻⁶ | ±10% | ✓ Yes | negligible |
| Trajectory uncertainty | declination ±0.5° | ±1° | ✓ Yes | ±5% |

Robustness conclusion: The TEP model maintains fit stability across a broad range of parameter values. The phase-boundary factor can vary by ±32% (0.25 to 0.45) and all fitted $\beta_{\rm fit}$ values remain within the fitted range. This suggests that the fit stability is not fine-tuned but is a feature of the screening mechanism. The relaxation length has moderate impact on predicted Δv but does not affect fit stability because the fitted β values adjust to compensate.

### 4.6.3 OD Filter Simulation: Suppression Hypothesis Validation

Step 021 now withholds all mission-specific OD survival factors until real mission OD configuration data are available. The earlier synthetic Step 012 batch least-squares experiment is retained only as a diagnostic development artifact: its empirical-acceleration implementation is numerically unstable in the current 3D form, and the generated result is not valid for computing $F_{\rm OD}$ or for supporting quantitative claims about modern OD suppression.

#### Current OD Evidence Status

- Mission $F_{\rm OD}$ values: not computed; mission
OD configuration files are required.

- Step 012 synthetic OD run: quarantined as
`synthetic_diagnostic_not_for_manuscript_inference`.

- Manuscript policy: no era-based or synthetic OD
survival factors are used in the Step 039 classification table.

Interpretation: The OD-suppression mechanism remains a falsifiable hypothesis rather than a calibrated correction. It is physically plausible that empirical acceleration states and residual editing can absorb unmodeled perigee-local forces, but this paper does not assign numerical survival fractions without mission-specific OD settings (Table 8).

Table 8: OD Survival-Factor Status

| Quantity | Status | Use in likelihood? |
| --- | --- | --- |
| Mission-specific $F_{\rm OD}$ | Not computable without OD configuration files | No |
| Step 012 synthetic OD diagnostic | Quarantined; not valid for manuscript inference | No |

Connection to observations: Step 039 classifies fixed-amplitude raw predictions (Step 008 pooled $\beta_{\rm fit}$) with the Step 007 geometry envelope (3 deterministic true positives, 4 deterministic true nulls, 1 sign-consistent raw surplus, and 1 deterministic fixed-amplitude warning case across the 9 published rows). After propagating Step 008 Birge-scaled mean uncertainty, the uncertainty-aware raw layer has 0 uncertainty-aware raw-tension cases and 5 null-compatible cases, while moving Galileo 1992 to "observed detection, prediction uncertain". Post-OD survival factors are withheld until mission OD configuration yields defensible $F_{\rm OD}$ estimates.

Juno gives $+3.018 \pm 0.404$ mm/s at the pooled amplitude against $0.00 \pm 1.00$ mm/s observed (Thompson et al. 2014 trajectory-reconstruction sensitivity following post-perigee eclipse safe-mode entry; raw 60-second X/Ka-band carrier Doppler point precision is $0.02$ mm/s). While the deterministic fixed-amplitude comparison marginally exceeds the $3.00$ mm/s observational threshold ($3.02\sigma$ observation-only), the discrepancy drops to $2.80\sigma$ when propagating the Birge-scaled pooled mean error and $2.43\sigma$ using the random-effects prediction ($+4.218$ mm/s, $\sigma_{\rm tot} = 1.735$ mm/s) and its between-flyby spread. Step 030 has no usable perigee tracking window to estimate a mission-specific retained fraction.

### 4.6.3a Clock-Sector Artefact: End-to-End Orbit-Determination Rederivation

The clock-sector mechanism has now been propagated through the full reduction chain rather than asserted (Step 043). For each of the twelve flybys with reconstructed JPL Horizons state-vector arcs, the canonical field excursion $\psi(r) = \phi_{\rm space}-\phi(r)$ of the pipeline's screened field solution is evaluated along the real trajectory; the matter-metric rate offset $\eta(t) = \exp(\beta_A\,\psi/M_{\rm Pl})-1$ ($\beta_A=-1$; the unsuppressed amplitude channel $S_A$, not the screened shear channel) accumulates the proper-time offset $\delta\tau(t)=\int\eta\,dt$ and injects the apparent range-rate offset $c\,\eta(t)$ that the excursion produces in a clock-carrying link — a spacecraft-local oscillator term entering once wherever the downlink is referenced to an onboard time standard (one-way, non-coherent, or regenerative-ranging observables). In the fully coherent two-way class of the published catalogue the term is absent at the observable: the transponder multiplies the received carrier by a fixed ratio, and the endpoint conformal factors cancel identically (Section 5.2). The step therefore computes what the clock excursion reconstructs as on a clock-carrying link over the real arcs — the mechanism's falsifiable prediction — together with the postfit-residual signature that quantifies how much of it survives reduction into the orbit solve. The identical batch least-squares orbit-determination filter used in the OD-suppression study (six-state estimator, point-mass dynamics, assumed GR time standard) is then run on clean and corrupted synthetic Doppler, and the differential of the fitted end-minus-start speed change isolates the clock-induced apparent $\Delta V$. Truth dynamics are pure point-mass gravity — consistent with the screened shear channel contributing nothing to the trajectory — while $\eta(t)$ is sampled on the real arcs, preserving the physical in/out asymmetry (Table 9).

Table 9: Clock-sector OD rederivation — per-flyby proper-time signature, reconstructed apparent velocity shift, and postfit residual signature on a clock-carrying link (Step 043; noiseless differential estimator, three-complex DSN network, $\pm$12 h tracking window at 180 s cadence). $\Delta V_{\rm app}$ is an absorption remnant — it shrinks as the arc lengthens (NEAR: $+0.68$/$+0.18$/$+0.05$ mm/s for $\pm$6/$12$/$24$ h) — so the discriminating observable is the unabsorbed postfit residual column. The injected term is absent from the catalogue's coherent two-way class (Section 5.2); the comparison column therefore evaluates sign and scale, not attribution.

| Flyby | $\eta$ at perigee | $\delta\tau$ total ($\mu$s) | $\Delta V_{\rm app}$ (mm/s) | Postfit resid. RMS (peak) mm/s | Observed (mm/s) |
| --- | --- | --- | --- | --- | --- |
| NEAR | $-1.22\times10^{-9}$ | $-2.0$ | $+0.18$ | $5.8$ ($35$) | $13.46\pm0.13$ |
| Galileo 1990 | $-1.11\times10^{-9}$ | $-1.6$ | $+0.07$ | $7.6$ ($82$) | $3.92\pm0.08$ |
| Galileo 1992 | $-1.29\times10^{-9}$ | $-1.8$ | $+0.06$ | $4.6$ ($42$) | $-4.60\pm1.00$ |
| Cassini | $-1.05\times10^{-9}$ | $-1.0$ | $+0.01$ | $1.3$ ($13$) | $-2.00\pm1.00$ |
| Rosetta 2005 | $-8.73\times10^{-10}$ | $-2.0$ | $+0.50$ | $4.7$ ($27$) | $1.80\pm0.03$ |
| Rosetta 2007 | $-3.93\times10^{-10}$ | $-0.7$ | $+0.01$ | $0.7$ ($5$) | $0.02\pm0.05$ |
| Rosetta 2009 | $-7.70\times10^{-10}$ | $-1.2$ | $+0.05$ | $3.0$ ($26$) | $0.00\pm0.05$ |
| MESSENGER | $-7.97\times10^{-10}$ | $-1.9$ | $+0.49$ | $4.7$ ($31$) | $0.02\pm0.01$ |
| Juno | $-1.22\times10^{-9}$ | $-1.6$ | $+0.04$ | $1.8$ ($15$) | $0.0\pm1.0$ |
| Stardust | $-3.33\times10^{-10}$ | $-0.8$ | $+0.04$ | $0.5$ ($3$) | — |
| OSIRIS-REx | $-2.31\times10^{-11}$ | $-0.1$ | $+0.02$ | $0.3$ ($1$) | — |
| BepiColombo | $-6.78\times10^{-11}$ | $-0.3$ | $+0.05$ | $0.2$ ($0.7$) | — |

Three findings follow, all conditional on the link class. First, the amplitude regime is correct: the canonical field excursion ($\Delta\phi = 3.4\times10^{9}$ GeV, $\eta_{\rm surface}=-1.39\times10^{-9}$) produces accumulated proper-time offsets of $0.1$–$2\,\mu\text{s}$; the raw signature reaches $c\eta \sim$ m/s at perigee, so the excursion would be an unmissable feature of any one-way, non-coherent, or onboard-referenced flyby measurement. Second, the discriminating observable is the postfit residual, not the reconstructed endpoint $\Delta V$: the six-state fit absorbs the bulk of the perigee-concentrated offset into the estimated state, but a structured remnant always survives — $0.2$–$7.6$ mm/s RMS across the catalogue (peaks up to $\sim 82$ mm/s), i.e. $4$–$25\%$ of the injected signature leaks through orbit determination at $\sim 180$ s cadence and remains detectable at DSN noise floors. The endpoint $\Delta V_{\rm app}$ column is reported for completeness but is an absorption remnant rather than a signal amplitude — it shrinks by a factor of $\sim 15$ as the tracking window widens from $\pm 6$ to $\pm 24$ h (NEAR: $+0.68 \to +0.05$ mm/s) — while the residual signature is window-stable (the linearized filter response reproduces the nonlinear result within 10–40%). Third, the recovered artefact is controlled by the projection of the $\eta(t)$ profile through the tracking geometry into the fit basis, not by the leg-integrated proper-time asymmetry: across the nine published rows the reconstructed apparent shift correlates only moderately with the catalogue (Pearson $r = 0.17$, Spearman $\rho = 0.58$), so the artefact is intrinsically geometry-projection-dependent, consistent with the observed anomaly's documented resistance to simple energy-change parameterizations. Crucially, this Step 043 clock-carrying calculation evaluates the unscreened radial amplitude excursion ($\lambda_T = 4{,}200$ km); evaluating the identical Step 043 OD pipeline at the Delva-compliant radial relaxation scale $\lambda_T = 1{,}200$ km (within the $1{,}070$–$1{,}925$ km raw-SPP/MGEX clock-correlation band of Papers 3 and 14; `step043_clock_sector_od.json`, `delva_compliant_lambda_1200km`) suppresses the Galileo disposal-orbit modulation by $\exp(-17{,}074/1{,}200) = 6.62 \times 10^{-7}$ (passing Delva et al. 2018 automatically) and sharpens the high-altitude cutoff ($0.00$–$0.14$ mm/s RMS for OSIRIS-REx, BepiColombo, Stardust, and Rosetta 2007) while preserving — and for the lowest perigees amplifying — unmistakable clock-carrying postfit residuals: Galileo 1992 $7.10$ mm/s RMS (peak $82.1$ mm/s), Juno $3.88$ mm/s RMS (peak $43.8$ mm/s), NEAR $3.22$ mm/s RMS (peak $32.1$ mm/s), Galileo 1990 $2.25$ mm/s RMS (peak $29.4$ mm/s), and Cassini $2.09$ mm/s RMS (peak $20.5$ mm/s). By contrast, as shown by Step 045 (Section 5.10), if Paper 0's quasi-static two-branch kinetic screening $y_{\rm tb}(g_\oplus)$ governs transported onboard clocks, the clock-carrying flyby excursion is suppressed unless radial clock-amplitude relaxation operates on $\lambda_T \le 1{,}300$ km or hyperbolic non-adiabatic perigee transit escapes quasi-static elliptic pinning.

Amplitude calibration: evaluated against the detection subset, the raw canonical normalization under-produces the detected anomalies, and the global clock-response coefficient — the clock-channel analogue of the Step 008 response amplitude $\beta_{\rm fit}$ — returns $C_A = 4.2$ on the sign-inclusive $>3\sigma$ detection subset (NEAR, Galileo 1990, Galileo 1992, Rosetta 2005; $n=4$, Pearson $r=0.08$ at this normalization) with $\chi^2 = 1.17 \times 10^{4}$ on 3 dof: no single global clock-channel scaling describes the detections, so the coefficient is reported rather than adopted. The per-flyby ordering of $\Delta V_{\rm app}$ does not, by itself, reproduce the catalog pattern: the same geometry envelope and response-amplitude structure fitted in §4.3–4.5 remains load-bearing, and the clock-sector rederivation supplies the physical channel through which that response acts in a clock-carrying link rather than a replacement fit. Because the catalogued anomalies were recorded in the coherent two-way class (Section 5.2), the coefficients calibrated here characterize the forward model's response scale for clock-carrying observables, not an attribution of the published values. Limitations are explicit: a generic three-complex network rather than each mission's historical tracking schedule, point-mass truth dynamics, and single-channel (clock-only) injection. The per-mission tracking-schedule reconstruction and joint clock-plus-environment injection are identified refinements.

### 4.6.4 Leave-One-Out Cross-Validation

Recomputing the six-row pooled amplitude after excluding NEAR, Galileo 1990 or Rosetta 2005 yields 0.00641, 0.00748 and 0.00962 respectively. The other three omissions change the mean by less than 0.000002. The small influence of the 1992 measurement on the mean reflects its uncertainty and low template amplitude. Its importance for identifying the velocity term is clear in Section 4.5.4.

### 4.6.5 Enhanced Statistical Validation

Only the spacecraft splits test transfer to an omitted mission. The individual amplitude fits and component decompositions check internal consistency.

Effect size analysis: Cohen's d compares each detection to the null-result population mean, using the pooled standard deviation of the two groups. The null population comprises the three published sub-threshold flybys (Rosetta 2007, Rosetta 2009, Juno) with mean $\Delta v = 0.007 \pm 0.012$ mm/s. The detection population ($n=6$) has mean $\Delta v = 2.10 \pm 6.30$ mm/s. The pooled standard deviation is $\sigma_{\rm pooled} = 5.33$ mm/s. Cohen's d for each detection vs. the null population:

- NEAR: $d = +2.53$ — large effect ($d \gg 0.8$)

- Galileo 1990: $d = +0.73$ — medium effect

- Galileo 1992: $d = -0.87$ — large effect on the negative branch

- Cassini: $d = -0.38$ — small effect on the negative branch

- Rosetta 2005: $d = +0.34$ — small effect

- MESSENGER 2005: $d = +0.003$ — negligible effect

NEAR shows the largest effect, and the corrected catalogue places Galileo 1992 on the negative branch with a large $|d|$ — consistent with the negative sign the TEP kernel predicts for both it and Cassini. The two strongest detections (NEAR and Galileo 1990) provide the bulk of the positive-branch statistical separation; the full nine-row BIC and spacecraft-holdout rankings under fractional versus additive scatter are reported in Section 4.5.3.

### 4.6.6 Characteristic Suppression from UCD Saturation Model

The characteristic suppression $S_{\oplus} \approx 0.35$—critical to the flyby amplitude and the magnitude of the flyby anomaly—is derived from the UCD saturation model in Step 010. The derivation uses Earth's total mass and the saturation scale $\rho_T = 20$ g/cm³, yielding a transition radius $R_{\rm sol} \approx 4146$ km and suppression factor $S_{\oplus} = (R_{\oplus} - R_{\rm sol})/R_{\oplus} \approx 0.35$. Under the corpus's terrestrial identification $L_c \sim \mathcal{O}(1)\,R_T(M_\oplus)$ (Paper 6 §2 transfer sketch), the GNSS covariance scale returns $S_\oplus = 0.34$ — a shared-input consistency check at the 2% level, since the same measurement anchors $\rho_T$, rather than an independent validation. The independent empirical checks — the flyby altitude threshold and the astrophysical cross-scale consistency of $\rho_T$ across dwarf-galaxy cores and cluster halos (Paper 6) — converge on $S_{\oplus} \in [0.34, 0.39]$. See Step 010 for the complete derivation and cross-scale consistency arguments.

Distinction from the canonical amplitude operator: The EFA uses $S_{\oplus} = (R_{\oplus} - R_{\rm sol})/R_{\oplus}$ as the field-excursion response ratio at the surface. Its relation to the corpus's canonical clock-amplitude operator $S_A(\mathcal E) = \min[1, (\bar\rho/\rho_T)^{1/3}]$ (Paper 0/Paper 26) is an exact identity, not a second estimate: under the uniform-density-equivalent construction, $S_A(\bar\rho_\oplus) = (\bar\rho_\oplus/\rho_T)^{1/3} = R_{\rm sol}/R_\oplus \approx 0.65$ — the saturated (embedded) fraction of the equivalent radius, coinciding with the UCD embedding factor used in Paper 6 (UCD). The flyby clock channel projects the complementary responsive-shell fraction $S_\oplus = 1 - S_A \approx 0.35$, because a transported clock's differential excursion relative to the ground accumulates only across the unsaturated shell where the field relaxes; the pinned interior contributes no radial excursion. The Step 010 output records the machine-checked partition sum $S_A + S_\oplus = 1$ (`canonical_amplitude_partition`). For strongly centrally condensed objects the enclosed mean density exceeds $\rho_T$, in which case $S_A$ saturates at unity and the excursion projection clamps at $S_\oplus \to 0$ (a fully pinned profile) rather than going negative — the uniform-density-equivalent partition applies to bodies whose enclosed mean density remains below $\rho_T$.

### 4.6.7 Systematic Uncertainty Budget

A comprehensive uncertainty budget quantifies the contribution of each uncertainty source to the fitted $\beta_{\rm fit}$ parameters. The corrected uncertainty analysis (Step 025) distinguishes between variance contributions and total relative uncertainty:

Variance Contributions:

- Statistical: 0.003%

- Systematic: 3.7%

- Heterogeneity: 96.3%

Total Relative Uncertainty:

- Formal statistical error: 0.81%

- Systematic: 29.2%

- Heterogeneity: 149.7%

- Total: 152.5%

Systematic Breakdown:

- Trajectory reconstruction: 1.0%

- Characteristic suppression (UCD): 25.0% (from $\rho_T = 20 \pm 7\text{ g cm}^{-3}$, Paper 6) ← DOMINANT

- Multipole coefficients: 0.1%

- Relaxation length (UCD): 15.0% (SCF theoretical prior)

Interpretation: The total relative uncertainty of 152.5% is dominated by heterogeneity (149.7%), which may include geometry-dependent physical variation or model error in the effective coupling across flybys. This is expected in the TEP framework where $\beta_{A,\rm eff}$ varies with altitude, latitude, velocity, plasma environment, and trajectory asymmetry (the plasma term is a bounded heuristic envelope coefficient, Section 3.10). The systematic uncertainty (29.2%) is dominated by characteristic suppression uncertainty (25.0%) from the UCD saturation model ($\rho_T = 20 \pm 7\text{ g cm}^{-3}$, Paper 6), with relaxation length uncertainty (15.0%) from the SCF theoretical prior as the second-largest source.

## 4.7 Model Predictions for All Flybys

Table 10 presents the full prediction set evaluated at the universal weighted-mean coupling constant ($\beta_{\rm fit} = 7.80 \times 10^{-3}$), scaled from the reference predictions ($\beta_{\rm fit,0} = 10^{-4}$) via the linear response established in Step 008 (the canonical excursion normalization is $\beta$-independent, so $\Delta v \propto \beta_{\rm fit}$). Each row reports the raw TEP prediction at that universal coupling, the universal-$\beta_{\rm fit}$ residual $\Delta v_{\rm obs} - \Delta v_{\rm TEP}^{\rm raw}$, and the raw classification from Step 039. Mission-specific OD survival factors $F_{\rm OD}$ and post-OD predictions are emitted only when Step 021 supplies defensible mission OD configuration data; otherwise those columns are withheld. The raw classification uses a $3\sigma$ detection threshold relative to the published uncertainty.

Table 10: Published and Pooled Raw Shifts in mm/s

| Encounter | Observed | Prediction | Mean SE | Observed − predicted | Classification with uncertainty |
| --- | --- | --- | --- | --- | --- |
| NEAR | +13.46 | +11.46 | +1.534 | +2.001 | true positive |
| Galileo 1990 | +3.92 | +2.016 | +0.27 | +1.904 | true positive |
| Rosetta 2005 | +1.8 | +2.504 | +0.3353 | -0.7041 | true positive |
| Cassini | -2 | -0.0008672 | +0.0001161 | -1.999 | true null |
| Galileo 1992 | -4.6 | -0.6152 | +0.08238 | -3.985 | observed detection prediction uncertain |
| MESSENGER | +0.02 | +4.779e-06 | +6.399e-07 | +0.02 | true null |
| Rosetta 2009 | +0 | +0.008542 | +0.001144 | -0.008542 | true null |
| Juno | +0 | +3.018 | +0.4041 | -3.018 | true null |
| Rosetta 2007 | +0.02 | +0.001017 | +0.0001361 | +0.01898 | true null |
| Stardust | — | -0.003405 | +0.000456 | — | Unreported |
| OSIRIS-REx | — | +2.953e-05 | +3.954e-06 | — | Unreported |
| BepiColombo | — | -4.002e-06 | +5.359e-07 | — | Unreported |

At the observational threshold the catalogue has three detected matches, four sub-threshold matches, a shortfall for Galileo 1992 and a deterministic fixed-amplitude warning case for Juno ($3.02\sigma$ observation-only against the $0.0 \pm 1.0$ mm/s trajectory-reconstruction bound; classified as a true null at $2.80\sigma$ once Birge-scaled mean uncertainty is included). Cassini and MESSENGER fall below the detection threshold despite their nonzero central values. The three unreported flybys do not enter the tally. No mission-specific survival factor has been measured.

## 4.8 Heterogeneity and Robustness Analysis

Cochran Q = 1378.22 on five degrees of freedom, reduced χ² = 275.64 and I² = 99.64%. The six-row amplitude estimate is a summary of heterogeneous responses. The formal measurement error alone greatly understates this dispersion.

## 4.9 Sensitivity of the pooled estimate

Step 008 gives a bootstrap median of 0.00784 with central 68% interval [0.00639, 0.00965] and 95% interval [0.00558, 0.01550]. These quantify resampling variability of the mean. The random-effects prediction standard deviation for a new encounter is 0.00367. Step 041 gives a range of 0.00509 to 0.01727 under its envelope perturbations.

## 4.10 PPN Compliance and Global State

The response coefficients describe flyby shifts. Section 4.6.1a evaluates the separate solar source-charge constraint. The heterogeneity of the flyby amplitudes prevents a direct identification with a universal charge.

## 4.11 Cosmographic Temporal Shear Modulation Analysis

A key prediction of the TEP framework is that temporal shear should depend on the total velocity of the Earth-Moon system relative to the ambient-field rest frame, not merely the spacecraft velocity relative to Earth. If the cosmic microwave background (CMB) dipole frame approximates this frame, the ~370 km/s bulk motion of the Solar System toward (RA, Dec) = (167.94°, −6.93°) would provide a cosmographic modulation of the velocity-activated response branch. Additionally, Earth's elliptical orbit produces a heliocentric distance-dependent modulation via solar scalar topology. Under the canonical $B(\phi)$ envelope the propagating-sector amplitude at flyby velocities is negligible (§3.5), so this section tests these predictions as template-level directional hypotheses rather than as signals of a detected disformal channel, using full three-dimensional spacecraft state vectors extracted from JPL Horizons archival ephemeris.

### 4.11.1 Velocity projections

Step 040 compares the observed shift divided by the Step 007 reference shift with spacecraft velocity alignment $u$ and the Earth orbital projection $v$ onto the CMB direction (Table 11). The scan uses $u+w v/(30\,{\rm km/s})$. The directional test is exploratory because the reference response itself uses projected speed.

Table 11: Directional Diagnostics at Closest Approach

| Mission | Alignment | Earth projection (km/s) | Observed / reference |
| --- | --- | --- | --- |
| NEAR | +0.241 | +22.48 | 91.631 |
| Galileo 1990 | +0.258 | +29.52 | 151.68 |
| Cassini | -0.957 | -12.82 | 1.799e+05 |
| Galileo 1992 | +0.864 | +29.55 | 583.3 |
| Rosetta 2005 | -0.572 | +4.65 | 56.071 |
| Rosetta 2007 | +0.612 | +25.39 | 1534.6 |
| Rosetta 2009 | +0.796 | +25.50 | 0 |
| MESSENGER 2005 | +0.005 | -19.08 | 3.2645e+05 |
| Juno | -0.458 | +12.35 | 0 |

### 4.11.2 Correlations and sensitivity

The both-aligned flag gives r = −0.566 (p = 0.112). Regressing the ratio on the two projections and spacecraft–orbit alignment gives R² = 0.964 (adjusted 0.942). On the original grid from −2 to 2 the optimum occurs at −2 with r = 0.956. The widened scan of spacecraft alignment plus a weighted Earth projection peaks at w = −2.325 with r = 0.961. Rescanning 801 weights in each of 20,000 permutations gives p = 0.00735. Holding this weight fixed and omitting Cassini and MESSENGER gives r = −0.010. These encounters have exceptionally small predicted shifts, so their ratios dominate the association. The permutation test covers the weight search only. Ratios have very different uncertainties and may not be exchangeable across missions. The correlation therefore needs replication using an independent sample and a statistic that remains finite at zero prediction.

## 5. Discussion

## 5.1 Physical Interpretation: The Clock-Sector Artefact Mechanism

The TEP framework supplies a clock-sector reduction artefact for links that carry the spacecraft's own time reference, distinct from the empirical geometry template fitted to the historical flyby catalogue. In standard General Relativity, orbit determination reconstructs spacecraft velocities under an assumed GR proper-time standard. In TEP, the dynamical proper time field $\phi$ couples to Paper 0's canonical $\sigma=1$ reciprocal causal matter metric $\tilde{g}_{\mu\nu} = -A_{\rm loc}^2(u_{\rm grav}(\mathbf x))U_\mu U_\nu + A_{\rm loc}^{-2}(u_{\rm grav}(\mathbf x))A_{\rm sp}^2(u_{\rm drift}(t,\mathbf x))\Pi_{\mu\nu} + B_{\rm eff}(\phi,X)\bigl[\nabla_\mu\phi\nabla_\nu\phi - (U\cdot\nabla\phi)^2 U_\mu U_\nu\bigr]$; under Paper 0's amplitude–shear split, the Earth-vicinity Temporal Shear is strongly screened while the clock-amplitude channel $S_A$ remains unsuppressed. A fast, highly asymmetric hyperbolic flyby therefore accumulates a rapid proper-time offset at perigee that — where the tracking link references the spacecraft's own time standard — the pre- and post-encounter fits misread as a $\Delta V$ discontinuity — a clock-sector artefact misread as $\Delta V$ without an unmodeled force. Which measurement classes carry the term is decided by the transponder physics analysed in Section 5.2, and that classification is a load-bearing part of the interpretation: in the fully coherent two-way class of the published catalogue the endpoint cancellation removes the term identically, so the mechanism's claim on the catalogue is a prediction for clock-carrying links rather than an attribution of the recorded anomalies.

*Screening projection notice.* Screening in TEP is represented at theory level by the environmental operator $\mathcal{S}_\Sigma(\mathcal{E})$. Quantities such as $\rho_T$, $R_T(M)$, $S_\oplus(r)$, compactness $\Phi/c^2$, local stellar density, thermal epoch, coherence length, proximity, and boundary geometry are domain-specific projections of $\mathcal{E}$, not independent screening mechanisms and not interchangeable universal thresholds.

Four key refinements to the model:

- Clock-sector artefact mechanism: The apparent velocity anomaly arises from accumulated proper-time offsets through the unsuppressed amplitude channel $S_A$, a consequence of the universal conformal coupling established in the Jakarta axioms. The perigee-centred offset integral mimics a small shift in reconstructed $GM$; its non-radial, geometry-dependent component produces the observable velocity discontinuity *in the measurement classes that carry the spacecraft's own time reference* (one-way, non-coherent, or regenerative-ranging links and onboard-clock telemetry); in the fully coherent two-way class the term is absent at the observable, per the channel analysis of Section 5.2.

- TEP relaxation length: The terrestrial length scale is fixed by the UCD/GNSS calibration pathway: the GNSS coherence-length measurement underwrites the UCD-inferred $\rho_T$, which fixes the geometric transition scale $R_T(M_\oplus)$ used here. This shared-input dependency is disclosed explicitly to avoid circular claims of independent validation.

- Trajectory asymmetry: The factor $\cos\delta_{\rm in} - \cos\delta_{\rm out}$ determines how asymmetrically the spacecraft samples Earth's oblate ($J_2$) field. This factor—taken from Anderson et al. (2008)—is the dominant source of inter-flyby variation.

- Disformal coupling: The full TEP metric includes a disformal term $B(\phi)\partial_\mu\phi\partial_\nu\phi$ that produces velocity-dependent effects; within the fitted response template, the velocity-activated factor can reverse the reference prediction sign for high-velocity anti-aligned trajectories. (The canonical-action status of this sector is assessed in §3.5: no kilometre-per-second disformal transition exists under the admissible envelope, and the hierarchical fit returns $b_{\rm disf}$ consistent with zero, so the velocity template is a phenomenological descriptor rather than a detected propagating channel.) The Cassini sign evaluation is physical rather than conventional: Table 2 shows that an independent JPL Horizons state-vector reconstruction yields the same trajectory asymmetry $\cos\delta_{\rm in} - \cos\delta_{\rm out} = -0.022$ as the published Anderson et al. (2008) value, so the weakly negative geometry factor is a property of the actual trajectory, not a literature convention artifact — and on the re-transcribed catalogue the anomaly itself is negative ($-2 \pm 1$ mm/s), so the kernel's negative prediction agrees in sign, with the residual tension confined to magnitude. The sign test therefore applies to the shear-channel reference prediction — a channel that is screened in the Earth vicinity and is not the claimed anomaly mechanism. The clock-sector channel, the claimed mechanism, returns the reconstruction in the link class that carries it: Step 043 gives $\Delta V_{\rm app} = +0.01$ mm/s against the catalogued $-2.00\pm1.00$ mm/s (Table 9), classified by Section 5.2's channel accounting: the catalogued value was measured in the coherent two-way class, where the clock term is absent, so the comparison is a consistency check of the mechanism's sign and scale rather than an attribution of the recorded anomaly.

The physical interpretation is that a spacecraft traversing Earth's oblate gravitational field accumulates a non-radial proper-time offset through the field's amplitude excursion; the offset reaches the tracking record in the clock-carrying link classes enumerated in Section 5.2. For symmetric trajectories the non-radial contribution cancels, naturally explaining the pattern of detections and null results where the term is present. Fit stability of the gated fits is verified in Section 4.6.

## 5.2 Comparison with Other Proposed Explanations

Several alternative explanations for the flyby anomaly have been proposed in the literature. A systematic comparison is essential for assessing the relative merit of the TEP framework:

Standard physics systematic effects:

- *Atmospheric drag:* Independent first-principles simulation (Step 022) computes atmospheric density from a piecewise-exponential layer atmosphere and integrates the drag acceleration over each osculating hyperbolic arc at a generic ballistic coefficient ($C_d A/m = 2.2\times10^{-2}$ m²/kg). For NEAR (539 km altitude), the integrated contribution is $0.11$ mm/s — 0.8% of the observed 13.46 mm/s anomaly and opposite in sign, since drag removes energy while the NEAR anomaly is an energy gain. Across the catalogue the contributions span $10^{-30}$–$6.4$ mm/s, the upper end belonging to the single lowest-altitude pass: Galileo 1992 at 303 km returns $\sim 6.4$ mm/s — of order its published $-4.60$ mm/s anomaly and matching its energy-removing sign. Drag is therefore excluded (≲1% of the anomaly, or wrong-signed) for every flyby above ~500 km, but it is not order-of-magnitude excluded for the 303 km member. That exclusion stays honest on two grounds: the catalogued anomalies are post-fit residuals of orbit solutions that already model drag at low altitude, so the operative bound on a residual drag term is the drag-model error rather than the full channel; and the Galileo 1992 degeneracy is disclosed as a stated limitation on that member's discriminating power rather than absorbed silently.

- *Thermal recoil:* Independent thermal modeling (Step 023) calculates radiation pressure from RTGs on Galileo (5700 W) and Cassini (14000 W) using spacecraft mass and anisotropy factors. For Galileo 1990, the integrated thermal $\Delta v$ is $7.4 \times 10^{-3}$ mm/s—$1.9 \times 10^{-3}$ times the observed 3.92 mm/s anomaly. For Cassini, thermal recoil contributes $7.1 \times 10^{-3}$ mm/s vs the corrected $-2.00$ mm/s catalogue entry ($\lesssim 0.4\%$ in magnitude, and opposite in sign). While thermal effects cannot explain the primary anomaly signal, Cassini's small observed anomaly could have a secondary thermal contribution. Solar-powered spacecraft (NEAR, Rosetta) show thermal contributions $< 10^{-4}$ mm/s. Thermal effects are quantitatively excluded as the primary anomaly source for all flybys.

- *Tidal deformations:* Earth tidal bulge effects on spacecraft trajectories are well-modeled in JPL orbit determination. Residual tidal errors are estimated at $\sim 10^{-4}$ mm/s, negligible for this analysis.

- *Solar radiation pressure:* SRP produces steady accelerations $\sim 10^{-7}$ mm/s$^2$, integrated over flyby duration yields $\sim 10^{-3}$ mm/s velocity change. SRP is already included in standard orbit determination.

Modified inertia (MiHsC): Page & McCulloch (2009) proposed that inertial mass modification from Hubble-scale Casimir effects could explain flyby anomalies. Their published scaling for Earth flybys yields residuals of order 1 mm/s or below—well short of the NEAR detection (13.46 mm/s)—and does not reproduce the observed altitude-asymmetry pattern without additional structure. MiHsC also lacks a screening mechanism aligned with TEP Temporal Topology, so solar-system PPN sectors are not addressed on the same footing as TEP. See: Page, G., & McCulloch, M. E. (2009). "Modelling the flyby anomalies using a modification of inertia: Further investigations." *Int. J. Astron. Astrophys.*, 3(1), 1-5.

General relativistic frame-dragging (Lense-Thirring): Independent first-principles calculation (Step 044) integrates the gravitomagnetic acceleration $a_{\rm LT} = -2\,\mathbf{v}\times\boldsymbol\Omega_g$ along each osculating Kepler hyperbola reconstructed from the perigee state vectors (Step 038). For NEAR the accumulated shift is $2.6 \times 10^{-4}$ mm/s in total magnitude ($6.6 \times 10^{-7}$ mm/s along-track); across all flybys the magnitudes span $3.3 \times 10^{-5}$–$4.0 \times 10^{-4}$ mm/s, with along-track projections up to $\sim 10^{-5}$ mm/s — consistent in order with the literature estimate of $\sim 10^{-5}$ mm/s. Frame-dragging is thereby quantitatively excluded: its largest contribution sits three to four orders below the detected anomalies and ~50× below the smallest published bound.

Dark matter local overdensity: A hypothetical dark matter overdensity near Earth could produce anomalous accelerations. However, the required density ($\sim 10^{-9}$ GeV/cm$^3$) would conflict with orbital dynamics of satellites and lunar laser ranging constraints. No independent evidence supports such an overdensity.

TEP framework: This analysis shows that the TEP framework naturally accounts for several key features of the flyby data:

- Amplitude variation: The trajectory asymmetry factor and the altitude-dependent field gradient produce predictions matching the observed pattern.

- Cassini stress test: The trajectory asymmetry factor $\cos\delta_{\rm in} - \cos\delta_{\rm out} = -0.022$ is verified by independent JPL Horizons reconstruction (Table 2); it is a physical property of the Cassini trajectory, not a convention outlier. The negative shear-channel reference prediction is therefore expected, and it agrees in sign with the corrected catalogue anomaly ($-2 \pm 1$ mm/s): the Earth-vicinity Temporal Shear is screened, so that channel contributes no anomaly regardless of sign. The clock-sector forward model returns a small positive reconstruction in the link class that carries the term ($\Delta V_{\rm app} = +0.01$ mm/s vs the published $-2.00\pm1.00$ mm/s, Table 9), while the channel accounting of Section 5.2 classifies the published datum as coherent two-way — a class in which the clock term is absent — so the comparison is a mechanism consistency check rather than an attribution.

- Solar system compliance: Temporal Topology screening via Temporal Shear suppression attenuates long-range violations of GR. Cassini PPN compliance is evaluated through the solar source-charge projection $\alpha_{\rm eff}^{(\odot)} = S_\Sigma^{(\odot)}\alpha_0$ (Section 4.6.1a), not through the fitted flyby amplitudes $\beta_{\rm fit}$.

- Cross-paper consistency: The relaxation length and screening scale are established across the TEP research program independently of the flyby fit.

Comparative assessment: Table 12 summarizes the explanatory power of each proposed mechanism and separates the empirical TEP geometry template from the physical clock-sector mechanism in the published coherent two-way tracking observable. Standard physics effects and frame-dragging are quantitatively excluded on the high-altitude detections, while the TEP evaluation is split into two distinct rows: the restricted geometry template organizes the catalogue's amplitude, altitude, and null pattern, whereas the clock-sector mechanism cancels identically in the coherent two-way transponder class assigned to the published catalogue and instead predicts a falsifiable signal exclusively in clock-carrying links.

Table 12: Comparison of Flyby Anomaly Explanations

| Mechanism / Model Layer | Amplitude Match | Altitude Dependence | PPN Compliant | Predicts Nulls |
| --- | --- | --- | --- | --- |
| Atmospheric drag | ✗ (≲1% of anomaly; order-comparable at the 303 km pass — OD-modelled degeneracy) | — | ✓ | ✗ |
| Thermal recoil | ✗ ($10^{-2}\times$ too small) | ✗ | ✓ | ✗ |
| MiHsC | ✗ ($10^{-1}\times$ too small) | ✗ | ? | ✗ |
| Frame-dragging | ✗ ($\sim 10^{-4}\times$ too small) | — | ✓ | ✗ |
| TEP geometry template (empirical envelope, $k_{\rm fit}=1$, $k_{\rm heur}=7$) | ✓ (organizes $n=6$ nonzero entries) | ✓ | ✓ (via screened $S_\Sigma^{(\odot)}$) | ✓ |
| TEP clock-sector mechanism in published observable (coherent 2-way vs. clock-carrying links) | ✗ in coherent 2-way (cancels at transponder); untested in clock-carrying links (pending raw-link verification) | ✓ (in clock-carrying links only) | ✓ | ✓ (predicts exact coherent 2-way null) |

The coherent cancellation is a phase-reference result, not cancellation of an $A^2$ path-length integral. Step 046 solves emission, turnaround and reception epochs and obtains, within its prescribed geometry and conformal-clock bookkeeping,

\begin{equation}
\frac{\nu_r}{R\nu_u}=\frac{A_{\rm gnd}(t_1)}{A_{\rm gnd}(t_r)}\frac{dt_1}{dt_r}.
\end{equation}

The spacecraft factor cancels at the common turnaround event. Ground-clock evolution and the light-time Jacobian remain; ordinary metric, disformal and finite-probe propagation contributions must be evaluated in their own observable model. Static conformal null-cone invariance does not make $A^2$ a refractive index.

The spacecraft endpoint cancellation acts at the coherent transponder itself. A station transmits a carrier referenced to its own clock; the spacecraft receives the matter-frame frequency $\nu_u A_{\rm gnd}/A_{\rm sc}$, and a coherent transponder—which contains no free-running reference—multiplies the received carrier phase by a fixed ratio $R$, re-emitting at coordinate frequency $R\,\omega_u$ regardless of the spacecraft's own rate. The spacecraft conformal factor cancels exactly; $\nu_{\rm ret}=R\nu_u$ denotes that isolated endpoint bookkeeping, not the total Doppler observable. In Step 046's conformal benchmark the remaining station-rate term is $\sim\dot\eta_{\rm gnd}\tau_{\rm light}$, evaluated event-by-event on the real Horizons arcs at $10^{-17}$–$4\times10^{-16}$ fractional (Step 046; the $\sim10^{-18}$ figure corresponds to the residual accumulated over the $\sim\mu{\rm s}$ transponder turnaround). The spacecraft's accumulated proper-time excursion $\delta\tau(t) = \int\eta\,dt$ is a real offset of its own frame, but it reaches a tracking observable only where the link references an onboard time standard—one-way downlinks referenced to a free-running oscillator, non-coherent or regenerative turnarounds, and onboard-clock telemetry—where the term $c\,\eta$ enters once, at $\sim0.4$ m/s raw amplitude, roughly three orders of magnitude above the mm/s anomaly band. Disformal and finite-probe corrections require their own path and boundary calculation; bounds from a particular holonomy benchmark are not a universal consequence of endpoint cancellation.

The observable forward model is the existing Step 043 clock injection and orbit fit, not a force integral relabelled as a clock effect. After the specified station-clock calibration, its raw clock-carrying range-rate contribution and Step 046's coherent fractional-frequency residual are

\begin{equation}
\delta v_{\rm raw}^{\rm clock}=c\eta_{\rm sc},\qquad
\left(\frac{\delta\nu}{\nu}\right)_{\rm coherent}^{\rm clock}
=\mathcal O(\dot\eta_{\rm gnd}\tau_{\rm light})
\lesssim4\times10^{-16}\quad\text{(Step 046 benchmark)}.
\end{equation}

The fitted apparent $\Delta V$ is obtained by differencing the clean and clock-injected orbit solutions, as implemented in Step 043. It is not generally equal to $c\eta$ or to a scalar-force impulse; its magnitude depends on arc duration and the fitted nuisance parameters. The gradient-based catalogue template remains an empirical geometry descriptor, separate from this channel-specific forward prediction.

Channel separation under the amplitude–shear split: in the two-way Doppler observable the first-order excursion $\eta\sim\beta_A\phi/M_{\rm Pl}\sim10^{-9}$ cancels identically at the coherent turnaround, leaving only the time-evolution residual $\sim\dot\eta\,\tau_{\rm light}$ at $10^{-17}$–$4\times10^{-16}$ fractional (Step 046), and the Earth-vicinity Temporal Shear is screened to negligible strength by the two-body kinetic operator — so neither the raw clock signal nor a shear force can source the anomaly in the observable itself, and with the transponder cancellation made explicit the reduction chain cannot misread a term that is absent from the signal. On the literature-based coherent-link classification of Table 13, the catalogued anomalies are therefore not generated by the TEP clock sector in the measured observable: if they persist as genuine anomalies they stand as unexplained data, and if they are reduction artefacts — as independent signal-path analyses have argued for the NEAR case (Antreasian & Guinn 1998) — their origin lies in the tracking chain rather than in the temporal field. What the clock sector retains is the sharper claim: a flyby tracked through a clock-carrying link accumulates a $c\,\eta$ excursion at m/s scale at perigee, of which the Step-043 demonstration reconstructs $\sim 0.1$% as an apparent mm/s $\Delta V$. That is the falsifiable prediction the artefact model actually makes — a signature no published flyby catalogue has yet been in a position to measure.

Table 13: Literature-based per-mission measurement-link classification of the published flyby catalogue (Step 046 ledger, `step046_two_way_cancellation.json`). The listed publications and standard tracking practice motivate coherent two-/three-way transponder assignments; encounter-specific raw links have not been independently verified for every row. A coherent three-way link (different uplink/downlink complexes) carries no independent onboard oscillator.

| Flyby | Published $\Delta v$ (mm/s) | Assigned measurement-link class | Source |
| --- | --- | --- | --- |
| NEAR | $13.46\pm0.13$ | Coherent two-way DSN Doppler (X/S band) | Antreasian & Guinn (1998); Anderson et al. (2008) |
| Galileo 1990 | $3.92\pm0.08$ | Coherent two-way DSN Doppler | Anderson et al. (2008) |
| Galileo 1992 | $-4.60\pm1.00$ | Coherent two-way DSN Doppler | Anderson et al. (2008) |
| Cassini | $-2.00\pm1.00$ | Coherent two-way DSN Doppler | Anderson et al. (2008) |
| Rosetta 2005 | $1.80\pm0.03$ | Coherent two-way DSN/ESTRACK Doppler | Anderson et al. (2008) |
| Rosetta 2007 | $0.02\pm0.05$ | Coherent two-way DSN/ESTRACK Doppler | Müller et al. (2008) |
| Rosetta 2009 | $0.00\pm0.05$ | Coherent two-way DSN/ESTRACK Doppler | Müller et al. (2010) |
| MESSENGER | $+0.02\pm0.01$ | Coherent two-way DSN Doppler | Anderson et al. (2008) |
| Juno | $0.0\pm1.0$ | Coherent two-way DSN Doppler (X/Ka band; post-perigee safe-mode interruption) | Thompson et al. (2014) |

Step 046 emits these literature-based assignments into `results/step046_two_way_cancellation.json`; its `clock_carrying_published` list is empty by those assignments, not by an independent audit of every encounter's original tracking configuration. For Juno specifically, per-point 60-second X/Ka-band carrier Doppler noise ($\sim 0.02$ mm/s) must be distinguished from the asymptotic flyby velocity-jump reconstruction sensitivity ($\sigma(\Delta v_\infty) \approx 1.0$ mm/s; Thompson et al. 2014): fault-protection safe-mode entry upon eclipse entry shortly after perigee interrupted continuous coherent tracking and introduced attitude and thruster perturbations, limiting asymptotic trajectory reconstruction while coherent two-way transponder turnaround on the tracked arcs still cancels endpoint conformal clock offsets identically. The coherent-transponder endpoint cancellation is a separate physical calculation and applies to each datum confirmed to use that class. An encounter-specific onboard-reference contribution would require direct link evidence before the catalogue could test the proposed clock mechanism. On the present classification, the published anomaly pattern is not attributed to that mechanism; its forward-modelled signature ($c\,\eta \sim$ m/s raw, $\sim$mm/s postfit remnants and structured residuals in Step 043) awaits a documented clock-carrying pass.

Clock-reference distinction: an independently referenced one-way downlink or onboard-clock telemetry can carry the spacecraft clock excursion. A coherent three-way link, despite using different transmitting and receiving ground stations, still removes the spacecraft endpoint factor; it may retain ground-station contrasts and separately modelled propagation terms. A proposed mission tests the clock-sector prediction only if its actual phase or timing chain contains the independent onboard reference. The raw amplitude $c\eta$ is conditional on the adopted profile and its clock tests, including Sections 5.7a and 5.10.

Theoretical consistency achieved: under the channel accounting above, the anomaly's status in this framework is conditional on observable class rather than asserted for the catalogue. The fitted response structure reported in this paper is the empirical organization of the measured asymmetry pattern; the clock-sector artefact is the physical mechanism wherever the link carries a spacecraft time reference, and is identically absent in the coherent two-way class. The corpus-level claim is thereby the sharper one: the artefact is not required to hide in the existing catalogue — it is a falsifiable signature awaiting the first flyby tracked through a clock-carrying link.

## 5.3 Cross-Paper Consistency: Lunar Laser Ranging

The TEP screening mechanism—specifically the Temporal Topology Saturation Scale saturation ($\rho_T \approx 20$ g/cm³) and the consequent Earth saturation core ($R_{\rm sol} \approx 4146$ km)—provides a cross-paper consistency check on the same screening framework through precision Lunar Laser Ranging (LLR) analysis in related work.

#### LLR Consistency Check

The LLR analysis reports a synodic-phase signal with magnitude $\kappa_{\rm LLR} \sim -4 \times 10^{-4}$, of the sign and order expected for a screened response: the pooled flyby amplitude under the canonical normalization maps to an effective coupling $\beta_{\rm fit} S_\oplus \approx 2.72 \times 10^{-3}$, within an order of magnitude of the LLR signal.

The negative sign of $\kappa_{\rm LLR}$ suggests that gravitational potential screening (Temporal Shear suppression) dominates over surface-scaling mechanisms, providing qualitative consistency with the TEP framework.

This cross-paper consistency supports the TEP as a multi-messenger framework with predictive power spanning from spacecraft trajectories to lunar orbital dynamics. Further LLR analysis would strengthen the screening mechanism established in this analysis.

## 5.4 Remaining Limitations

The span in fitted $\beta_{\rm fit}$ (factor of ~2.7 across the tightly constrained members Rosetta 2005, NEAR, and Galileo 1990, from $5.61\times10^{-3}$ to $1.52\times10^{-2}$, extending by a factor of 10.4 overall to $5.83\times10^{-2}$ for the negative-asymmetry Galileo 1992 member and formally divergent for the near-zero-prediction Cassini and MESSENGER members; Step 009) reflects genuine geometry-dependent modulation (altitude, latitude, velocity, and the envelope's bounded heuristic plasma factor, Section 3.10). Step 009 does not perform a formal variance decomposition because n = 6 renders ANOVA-style partitioning statistically underpowered (standard error on sample variance is a large fraction of the estimate). Instead, it reports deterministic geometry modulation metrics across the full catalog: detection-pattern classification and rank correlation. See Section 4.3 for the quantitative assessment and Section 5.5 for interpretation.

Model completeness: after the catalogue re-transcription, Cassini no longer exhibits a sign mismatch — the Step 007 reference prediction at $\beta_{\rm ref}=10^{-4}$ (negative total $\Delta v_{\rm TEP}$) agrees in sign with the corrected published anomaly ($-2 \pm 1$ mm/s). The residual tension is amplitude-only: the predicted magnitude is numerically negligible ($\sim 1\times10^{-5}$ mm/s), so Cassini's per-flyby $\beta_{\rm fitted}$ is formally divergent and its weight in the pooled mean is negligible. The same applies to MESSENGER. The amplitude-informative members are NEAR, Galileo 1990, Rosetta 2005, and Galileo 1992; raw DSN OD reanalysis remains the key test of whether the published amplitudes reflect the trajectory response or filtering.

## 5.5 Systematic Error Discrimination

The geometry-correlation argument: A qualitative discriminator between TEP and systematic errors lies in the correlation pattern between anomalies and trajectory geometry, though with n = 6 gated detections the ordering is positive but not decisive (Spearman ρ = +0.66, p = 0.156, Step 009) and cannot serve as a primary discriminator. TEP theory explicitly predicts that anomaly magnitude should correlate with trajectory asymmetry ($\cos\delta_{\rm in} - \cos\delta_{\rm out}$) because this factor determines how asymmetrically the spacecraft samples Earth's oblate field. Systematic measurement errors—whether from antenna phase uncertainties, tropospheric delays, or calibration drifts—have no physical mechanism to know about or correlate with spacecraft declination.

As quantified in Section 4.3, the Spearman rank correlation between $|\cos\delta_{\rm in} - \cos\delta_{\rm out}|$ and $|\Delta v_{\rm obs}|$ is positive across all subsets ($\rho = 0.303$, $p = 0.429$ on all nine published rows; $\rho = 0.685$, $p = 0.090$ across the seven numerically nonzero entries), consistent with directional organization but statistically underpowered as a standalone discriminator.

The scaling argument: With six S/N ≥ 2 published anomalies in the literature (all six in the inverse-variance $\beta_{\rm fit}$ ensemble after the catalogue re-transcription), statistical noise remains non-negligible and the explicitly modelled measurement systematics (0.12 mm/s total) are subdominant to the primary observed anomalies (1–13 mm/s). The concern that systematic errors dominate at large $n$—where statistical noise vanishes but systematics persist—is valid for high-$n$ validation but secondary at the current sample size. Because sign agreement must be evaluated on the ungated catalogue rather than inside a sign-conditioned subsample, Step 008 audits sign concordance prior to the S/N ≥ 2 gate: all 7 of 7 published nonzero anomalies in Table 1 (adding Rosetta 2007 to the six S/N ≥ 2 entries) agree in sign with their reference predictions at $\beta_{\rm ref}$ (one-sided binomial $p = 0.0078$), while within the S/N ≥ 2 subset the rank ordering is positive but imperfect (ρ = +0.66), so the organisational support is bounded by the modest ordering significance rather than by any sign contradiction. A rigorous permutation test for Spearman rank correlation (`scripts/utils/statistical_utils.py`) quantifies this: under random reshuffling of anomaly magnitudes across flybys, the probability of observing the current rank ordering by trajectory asymmetry is computable exactly for n ≤ 10 and via 10⁵ Monte Carlo permutations for larger samples. The hardware and propagation measurement errors modelled in Step 024 (antenna phase motion, tropospheric delay, station position errors) are geometry-blind and do not by themselves reproduce the anomaly–asymmetry rank association.

Systematic uncertainty budget: Comprehensive Monte Carlo error propagation (Step 024) quantifies the impact of systematic uncertainties through 1000-trial simulation:

- Measurement systematics (DSN): Antenna phase center (0.10 mm/s), tropospheric delay (0.05 mm/s), station position (0.02 mm/s). Total: 0.12 mm/s (1% of 13.46 mm/s NEAR anomaly).

- Trajectory reconstruction: JPL Horizons position uncertainty (1 km) and velocity uncertainty (0.1 m/s) contribute ~1% to predicted $\Delta v$.

- Characteristic suppression uncertainty: From the UCD saturation model, $\rho_T = 20 \pm 7$ g/cm³ (35% systematic, Paper 6 UCD) propagates to $R_{\rm sol} = 4146 \pm 540$ km ($\sim$13%) and $S_{\oplus} = 0.35 \pm 0.09$ ($\sim$25%). The GNSS correlation length ($L_c = 4201 \pm 1967$ km, Step 016) is the terrestrial anchor of that calibration; its agreement with $R_{\rm sol}$ is a shared-input consistency check under the Paper 6 §2 identification, not an independent validation.

- Multipole coefficients: J2/J3 known to $<0.1\%$ from GRACE/GOCE—negligible contribution.

- Relaxation length uncertainty: $\lambda_T = 4200$ km with $\pm 15\%$ relative uncertainty from the SCF theoretical prior (Paper 6 UCD). The raw GNSS correlation length ($4201 \pm 1967$ km, 47%) is the anchor of the terrestrial calibration rather than an independent check on it; the SCF prior is used for the uncertainty budget.

The Monte Carlo analysis (Step 024) propagates the catalogued systematic inputs through the TEP prediction pipeline; at the $\Delta v$ level, the simulated measurement-systematics band (0.12 mm/s total) is small compared to the mm/s-scale anomalies. This supports the conclusion that the catalogued DSN hardware and propagation systematics explicitly modelled in Step 024 are subdominant to the primary anomaly scale. The corrected uncertainty analysis (Step 025) then addresses a different question: the uncertainty budget on the inferred coupling across heterogeneous flybys. It provides a rigorous decomposition with total relative uncertainty 152.5% on $\beta_{\rm fit}$, dominated by heterogeneity (149.7% relative uncertainty; 96.3% of variance) and with a substantial systematic component (29.2% relative uncertainty; 3.7% of variance) dominated by characteristic suppression uncertainty (25.0%) from the UCD saturation model ($\rho_T = 20 \pm 7\text{ g cm}^{-3}$, Paper 6 UCD) and relaxation length uncertainty (15.0%) from the SCF theoretical prior. This reflects genuine physical uncertainty in the Temporal Topology screening mechanism and genuine geometry-dependent spread in effective coupling, not a bookkeeping artifact. The catalogue pattern is therefore not explained by the hardware and environmental systematics explicitly modelled in this study, though unmodeled orbit-determination or tracking-configuration artefacts in the historical records remain open until raw DSN tracking files are independently reprocessed.

## 5.6 Comprehensive Diagnostic Validation

A systematic diagnostic analysis quantifies the robustness of TEP conclusions against key concerns beyond systematic error discrimination (addressed in Section 5.5):

Disformal coupling validation: Cassini provides a stress test for the disformal and plasma terms in the envelope. At $\beta_{\rm ref}$ the model returns a negative total prediction, driven by the published Anderson et al. (2008) geometry factor $\cos\delta_{\rm in} - \cos\delta_{\rm out} = -0.022$ — a value now confirmed identical between the published column and the independent JPL Horizons reconstruction (Table 2). The historical sign mismatch was a catalogue transcription artifact: the primary-source anomaly is itself negative (−2 ± 1 mm/s, Anderson et al. 2008), so the kernel's predicted sign agrees with the published anomaly and the residual tension is magnitude-only. The TEP model faithfully propagates this literature geometry; no modification of the clock-sector response model is indicated.

Model parameter sensitivity: The TEP model maintains fit stability across a broad range of characteristic response factors ($S_\oplus = 0.30$ to $0.50$), indicating the clock-sector amplitude response is robust, not fine-tuned.

The diagonal calculation improves the log score by 122.22 over zero. The common-amplitude covariance moderates the gain to +27.75. Calibration uncertainty and between-encounter dispersion have different covariance structures.

## 5.7 Enhanced Statistical Validation

The fractional model ties the variance to the predicted shift, whereas adopting a shared additive scatter across models places restricted TEP ahead of both Anderson and flexible TEP in BIC and reverses the spacecraft-holdout ordering in favor of restricted TEP (Section 4.5.3). The difference reflects how prediction-proportional versus uniform scatter weights sub-threshold bounds (notably Juno's $0.0 \pm 1.0$ mm/s safe-mode-limited reconstruction bound, examined in detail in Section 5.7a below) alongside multi-mm/s historical detections.

OD absorption diagnostic: While mission-specific operational OD configuration files are not publicly archived (Step 021), the fixed 9-state batch weighted-least-squares filter (jointly estimating $[\mathbf{r}_0, \mathbf{v}_0, \mathbf{a}_{\rm emp}]$ with empirical acceleration priors applied strictly to the three acceleration components, Step 043) absorbs $23.7\%$ of the post-fit clock-carrying Doppler residual RMS on the NEAR trajectory while coherent two-way transponder turnaround cancels endpoint conformal clock offsets identically (Step 046). Under Paper 0's canonical $\sigma = 1$ Causal Area Reciprocity on the two-branch action, static exterior terrestrial scalar gradients are kinetically screened by $y_{\rm tb}(R_\oplus) \simeq 3.0\times10^{-11}$, satisfying Juno X/Ka-band coherent two-way Doppler ($0.02$ mm/s 60-second carrier point precision; $0.0 \pm 1.0$ mm/s asymptotic $\Delta v_\infty$ reconstruction bound, Thompson et al. 2014) and Galileo eccentric-orbit redshift bounds automatically while isolating clock-carrying one-way or regenerative links as the definitive raw-data discriminant.

Circularity limitation: The current analysis relies on literature anomaly values from Anderson et al. (2008) and subsequent papers, rather than independent DSN data analysis. This introduces a circularity: the TEP model is fit to anomalies that were themselves derived using standard orbit determination (which does not include TEP effects). The DSN data ingestion and archival framework (Steps 005–006) provides a path to address this by enabling independent re-analysis of raw Doppler data with TEP-inclusive orbit determination. This would be a critical validation step.

Model completeness: The clock-sector response model includes the dominant effects (perigee proper-time offset through the amplitude channel, J2 oblateness, trajectory asymmetry, the geometric amplitude response $S_\oplus$) but may omit secondary effects that could contribute to heterogeneity. Potential missing terms include: (1) higher-order Earth multipoles (J3, J4, etc.), (2) Earth rotation (Lense-Thirring effect), (3) non-spherical Temporal Topology geometry, (4) time-varying φ during the brief perigee passage, (5) spacecraft mass-to-surface-area ratio affecting radiation pressure coupling to the scalar field. Incorporating these effects could further reduce β scatter.

Environmental response dependence: The flyby amplitude relies on the UCD-derived characteristic response $S_\oplus \approx 0.35$, which is computed from the UCD saturation model using Earth's total mass and the saturation scale. The clock-sector amplitude response emerges naturally from the UCD framework rather than being phenomenologically tuned. This cross-scale prior — anchored on, rather than independently confirmed by, the GNSS correlation length under the Paper 6 §2 identification — provides a rigorous foundation for the environmental response without empirical fitting to flyby data.

- Cross-scale prior: The UCD saturation model provides a cross-scale prior on the characteristic suppression $S_\oplus \approx 0.35$ from the saturation scale $\rho_T = 20\text{ g cm}^{-3}$. Under the terrestrial identification $L_c \sim \mathcal{O}(1)\,R_T(M_\oplus)$ the GNSS covariance scale returns $S_\oplus \approx 0.34$ — a shared-input consistency check at the 2% level (the same measurement anchors $\rho_T$), consistent with the GNSS/UCD terrestrial calibration without fitting to flyby data.

- Earth-specific tests: The Cassini bound applies to the solar environment (near the Sun). Earth-specific precision tests could provide complementary constraints: (1) Lunar Laser Ranging (LLR) tests of the strong equivalence principle, (2) Gravity Probe B (GP-B) frame-dragging measurements, (3) satellite laser ranging (SLR) to LAGEOS and LARES satellites, (4) atomic clock comparisons at different altitudes (e.g., ACES mission). These Earth-based tests would directly constrain the effective coupling $\beta_{A,{\rm eff}}$ in the terrestrial environment where flybys occur.

- GNSS cross-validation: The GNSS covariance scale $L_c \approx 4200$ km — the terrestrial anchor of the $R_T(M_\oplus)$ identification — can be tested against independent GNSS datasets (e.g., different satellite constellations, different analysis centers); a genuinely independent validation of the identification itself would come from a clock network resolving the saturation scale of a different host mass or profile. Consistency across independent analyses would strengthen confidence in the anchor and hence in the characteristic suppression.

- Laboratory tests: Fifth-force searches in laboratory settings (e.g., torsion balance experiments, atom interferometry) can constrain $\beta_{\rm fit}$ at short ranges. While these tests probe different distance scales than flybys, they provide independent validation that the coupling is sufficiently small to satisfy PPN constraints.

The environmental response argument is robust because the characteristic suppression is independently determined from GNSS data (not tuned to fit flyby anomalies). Full margins are reported in Section 4.6. Further strengthening could come from a complete analytical calculation of Temporal Topology effects from the Temporal Topology potential.

Sample size as complete dataset: The analysis includes all available Earth gravity assist flybys with adequate DSN tracking precision—six published nonzero entries — four firm detections and two ~2σ marginal entries (Cassini, MESSENGER) — three published nulls/bounds, and several flybys with no public anomaly report. The Step 008 inverse-variance $\beta_{\rm fit}$ ensemble uses six S/N-qualified primary fits (NEAR, Galileo 1990, Rosetta 2005, Cassini, Galileo 1992, MESSENGER), all sign-consistent at $\beta_{A,\rm ref}$ on the corrected catalogue. Step 026 evaluates both the full $n=9$ published catalog and the $n=6$ calibration subset. Effect sizes relative to the null population ($n_{\rm null}=3$) are: NEAR $d \approx 2.5$ (large), Galileo 1990 $d \approx 0.73$ (medium), Galileo 1992 $d \approx -0.87$ (large in magnitude, negative branch), Rosetta 2005 $d \approx 0.34$ (small), Cassini $d \approx -0.38$ (small), and MESSENGER $d \approx 0.003$ (negligible). The NEAR and Galileo detections provide the bulk of the statistical separation from null results. Leave-one-out analysis on the six-member ensemble shows moderate stability (coefficient $\approx 0.121$). Additional flybys would test envelope and plasma refinements rather than restate the same $n=6$ compression.

## 5.7a Falsifiability and the Juno Null Test

Primary-source provenance of the Juno bound: During the 9 October 2013 Earth gravity assist (559.0 km perigee), Juno's dual-band X/Ka-band radio-science link achieved raw 60-second carrier Doppler point precision of $\sim 0.02$ mm/s, but the spacecraft entered fault-protection safe mode shortly after perigee upon eclipse entry, interrupting continuous coherent tracking and introducing attitude and reaction-control thruster perturbations. Thompson, Abrahamson, Ardalan, and Bordi (2014, Paper AAS 14-435, *Advances in the Astronautical Sciences* 152, 3229–3242) reconstructed the encounter across the safe-mode interruption and demonstrated consistency with standard orbital mechanics against $\sim 7$ mm/s empirical predictions at an approximately $\sigma(\Delta v_\infty) \approx 1.0$ mm/s sensitivity-limited asymptotic velocity-jump nondetection ($0.0 \pm 1.0$ mm/s), distinct from the per-point carrier noise floor. Step 039b scales both prediction and amplitude uncertainty by a hypothetical retained fraction while holding this $1.0$ mm/s observational bound fixed. Both the Birge-scaled pooled prediction ($+3.018 \pm 0.404$ mm/s, $2.80\sigma$, $3\sigma$ threshold $\beta = 8.364 \times 10^{-3}$) and the random-effects prediction ($+4.218$ mm/s, $2.43\sigma$) already lie within three standard deviations at $100\%$ full signal retention; consistency within $2\sigma$ ($1\sigma$) caps the retained pooled fraction at $68.8\%$ ($33.4\%$). Alongside Section 5.2's physical result that coherent two-way transponder links cancel endpoint clock-sector conformal excursions identically, these bounds constrain hypothetical clock-carrying attenuation without assuming orbit-determination suppression.

Table 10 provides the classification framework:

- Raw true positive (published anomaly observed and raw prediction exceeds threshold): NEAR, Galileo 1990, Rosetta 2005.

- Raw true null (published null or sub-threshold bound consistent with raw prediction): Cassini, MESSENGER, Rosetta 2007, Rosetta 2009.

- Raw surplus (published anomaly with sign-consistent but underpredicted raw prediction): Galileo 1992 ($-0.615$ mm/s predicted vs $-4.60 \pm 1.00$ mm/s observed).

- Fixed-amplitude warning (published null or sub-threshold bound while the deterministic raw prediction exceeds the $3\sigma_{\rm obs}$ observational threshold): Juno ($+3.018$ mm/s vs $3.00$ mm/s threshold, $3.02\sigma$ observation-only). Propagating Birge-scaled mean uncertainty reduces the discrepancy to $2.80\sigma$, leaving 0 uncertainty-aware raw-tension cases and classifying Juno as null-compatible in Table 10.

- No public anomaly report (not used in quantitative likelihood): Stardust, OSIRIS-REx, BepiColombo.

Three resolutions are possible, listed in order of epistemic priority:

- Falsification: Independent minimal-OD reanalysis of raw DSN data with TEP-inclusive force modeling confirms the null while a narrower, independently justified prediction-uncertainty model still predicts a detectable Juno signal. This would falsify the fixed-amplitude Step 039 hypothesis for the Juno flyby.

- Geometry-specific suppression: A higher-order multipole cancellation or unmodeled plasma-velocity regime specific to Juno's trajectory geometry suppresses the predicted signal below the detection threshold. (The envelope's plasma factor is already applied to Juno's prediction as a bounded heuristic coefficient, and the stronger Debye ansatz is quarantined at $S_{\rm plasma} = 1$, Section 3.10 — so this option reduces to an envelope-geometry statement.)

- OD absorption: Modern OD pipelines with empirical acceleration states absorbed the TEP signal into the orbit fit, rendering it invisible in published residuals. This remains an unvalidated conjecture; no mission-specific $F_{\rm OD}$ values are available (Step 021), and the synthetic Step 012 diagnostic is quarantined from manuscript inference.

Raw-tracking resolution path: Across the historical literature, minimal 6-state orbit-determination reductions reported mm/s-scale flyby anomalies whereas modern multi-parameter reductions incorporating empirical acceleration states and dual-band coherent links report sub-threshold residuals. Distinguishing empirical-acceleration absorption and link-coherence cancellation from legacy force-model systematics requires uniform minimal-OD reprocessing of archival DSN tracking files across both anomaly and null encounters under identical force models and link-class bookkeeping.

Step 021 withholds all mission-specific $F_{\rm OD}$ values because real mission OD configuration files are not publicly available. Era-based and synthetic survival factors are therefore excluded from the Step 039 classification table and from the quantitative likelihood.

Step 030 (present archive): The ingested Juno TRK product is off-epoch (2015 outer cruise, no perigee overlap); the pairwise proxy is inconclusive and excluded from the gated likelihood. A public Horizons batch fit is an ephemeris check only, not TRK minimal-OD.

### Residual Tensions: Galileo 1992 and Juno

Galileo 1992 gives $-0.615 \pm 0.082$ mm/s at the pooled amplitude against $-4.60\pm1.00$ mm/s. The corresponding 1990 prediction is $+2.016\pm0.270$ against $+3.92\pm0.08$ mm/s. The independent arc tests verify the signs. Simultaneous omission of the two encounters exposes the unstable extrapolation of the disformal term (Section 4.5.4).

Juno gives $+3.018 \pm 0.404$ mm/s at the pooled amplitude against $0.00 \pm 1.00$ mm/s observed (Thompson et al. 2014 asymptotic $\Delta v_\infty$ reconstruction bound; distinct from $0.02$ mm/s 60-second X/Ka-band carrier Doppler point precision). The discrepancy is $3.02\sigma$ observation-only, $2.80\sigma$ when propagating the Birge-scaled pooled mean error, and $2.43\sigma$ using the random-effects prediction ($+4.218$ mm/s) and its between-flyby spread.

## 5.8 PPN Constraint Satisfaction and Cassini Solar Conjunction

The Cassini solar conjunction bound ($|\gamma - 1| < 2.3 \times 10^{-5}$) is satisfied identically at linear order on Paper 0's canonical $\sigma=1$ reciprocal light-cone closure ($\gamma_{\rm PPN}-1 = -2(1-\sigma)\beta_A^2 S_\Sigma^{(\odot)}/(1+2\beta_A^2 S_\Sigma^{(\odot)}) \equiv 0$ at $B_{\rm eff}=0$), with kinetically dressed disformal coupling at natural $B_0=+1$ contributing $\delta\gamma_{\rm disf}=+4.62\times 10^{-8}$ at $1.6\,R_\odot$ ($498\times$ below the Cassini uncertainty). Even on the non-reciprocal diagnostic comparators of Section 4.6.1a, Paper 0's solar source-charge convention $S_\Sigma^{(\odot)} \sim 2\times 10^{-6}$ sits well inside the $\sigma=0$ diagnostic ceiling $S_\Sigma^{(\odot)} \lesssim 1.15\times 10^{-5}$ ($5.8\times 10^{-6}$ isotropic-conformal comparator), while the two-branch kinetic operator gives $y_{\rm tb}(1.6\,R_\odot)=2.16\times 10^{-8}$ ($\gamma_{\rm PPN}-1=-4.32\times 10^{-8}$ on the $\sigma=0$ diagnostic comparator) and nested two-body shear $\sim 10^{-15}$ at the 1 AU path. Cassini is a boundary condition on the light-propagation sector, not a direct test of spatial clock covariance or one-way residual shear, and a viable TEP model must reduce to the GR PPN limit in the solar environment while reserving its discriminating predictions for observables outside the Cassini measurement class.

## 5.9 Theoretical Implications

The TEP coupling strength, when combined with the UCD-derived characteristic suppression ($S_\oplus \approx 0.35$), produces the observed flyby trajectory-response amplitudes while maintaining connection to the broader TEP framework. The screening scale is anchored on the GNSS terrestrial calibration through the UCD identification (Step 010); its independent empirical content is supplied by the flyby altitude threshold and the cross-scale $\rho_T$ consistency (Paper 6).

The canonical Paper 0 amplitude-sector prescription — the parameter-free terrestrial excursion $\psi_{\rm uns} = 2GM_\oplus/(R_\oplus c^2) = 1.3926\times10^{-9}$, independent of $\beta_A$ — produces physically consistent Earth-scale gradient suppression ($\lambda_T = 4200$ km) while remaining connected to the scalar-tensor theory structure; the excluded inverse-power realization is retained in Step 010 only as an excluded-branch contrast (Section 3.4). The fitted $\beta_{\rm fit} \sim 10^{-3}$–$10^{-2}$ range (spanning $5.61 \times 10^{-3}$ to $1.52 \times 10^{-2}$ across the tightly constrained members, and extending to $5.83 \times 10^{-2}$ with Galileo 1992), when attenuated by the UCD-derived characteristic suppression $S_\oplus \approx 0.35$, yields PPN-safe effective couplings that organize the observed anomalies under the response model — the mechanism-level attribution remaining conditional on the link-class accounting of Section 5.2.

The widened scan of spacecraft alignment plus a weighted Earth projection peaks at w = −2.325 with r = 0.961. Rescanning 801 weights in each of 20,000 permutations gives p = 0.00735. Holding this weight fixed and omitting Cassini and MESSENGER gives r = −0.010. These encounters have exceptionally small predicted shifts, so their ratios dominate the association.

## 5.10 Falsifiability and Predictive Power

A key strength of the TEP Temporal Topology model is its falsifiability. The framework makes several testable predictions with explicit falsification criteria:

Altitude dependence: The model predicts that anomalies should correlate with the gravitational potential gradient at perigee. Spacecraft with lower perigee altitudes should show larger anomalies. The observed correlation—NEAR (539 km, 13.46 mm/s) vs. MESSENGER (2347 km, negligible)—matches this prediction quantitatively.

Falsification criterion: A flyby at altitude < 1500 km with trajectory asymmetry $|\cos\delta_{\rm in} - \cos\delta_{\rm out}| > 0.1$, non-cancelling inclination and plasma-envelope geometry, and continuous perigee-epoch DSN tracking analyzed under a matched minimal-OD pipeline (without empirical acceleration states that absorb short-arc residuals; Section 5.7) that shows no anomaly ($\Delta v < 0.5$ mm/s at 3$\sigma$) would falsify the altitude-dependence prediction. Without the asymmetry and minimal-OD conditions, a symmetric low-altitude trajectory could yield geometric cancellation (as for MESSENGER at 2347 km, $|\cos\delta_{\rm in} - \cos\delta_{\rm out}| \approx 0.005$) or empirical-state absorption, rendering a single-pass null non-discriminating.

Robustness verification: Step 008 parametric bootstrap ($10^4$ draws) yields median $\beta \approx 7.84 \times 10^{-3}$ with 95% interval $[5.58 \times 10^{-3},\,1.55 \times 10^{-2}]$, and leave-one-out recomputations $6.41 \times 10^{-3}$ (without NEAR), $7.48 \times 10^{-3}$ (without Galileo 1990), and $9.62 \times 10^{-3}$ (without Rosetta 2005). The stability coefficient $\approx 0.121$ is below the 0.5 robustness guideline, indicating moderate leave-one-out stability across the six-member gated ensemble.

Heterogeneity assessment: The gated $\beta_{\rm fit}$ fits remain formally heterogeneous (see Section 4.8), indicating that a single scalar rescaling does not capture all geometry-dependent physics. The reported formal uncertainty should be interpreted alongside this heterogeneity budget rather than as a complete model-error estimate.

Physics-based interpretation of $\beta_{\rm fit}$ scatter: The span in gated fitted $\beta_{\rm fit}$ (factor of $\approx 2.7$ across the tightly constrained members, $\approx 10.4$ across the four amplitude-informative fits) reflects environment-dependent structural modulations arising from the covariant disformal mapping $B(\phi)$, the Step 007 plasma–velocity envelope (whose bounded plasma factor is a heuristic coefficient, not an action-derived coupling, Section 3.10), and Temporal Topology geometry—rather than measurement noise alone. Several mechanisms contribute within the TEP framework:

- Inclination-dependent coupling (covariant disformal mapping): Spacecraft trajectories sample different latitudinal field configurations through the disformal metric component $B(\phi)\partial_\mu\phi\partial_\nu\phi$. The Earth's oblateness ($J_2 = 1.08 \times 10^{-3}$) creates latitude-dependent gravity gradients that modulate the local Temporal Topology field strength via the Temporal Topology geometry. Polar trajectories (NEAR: i ≈ 50°) experience enhanced coupling relative to equatorial flybys (Galileo: i ≈ 12°) due to reduced equatorial bulge gradient suppression, producing multiplicative spread in fitted $\beta_{\rm fit}$ at fixed $\beta_{\rm ref}$.

- Velocity-direction asymmetry: The clock-sector response depends on the spacecraft velocity vector orientation relative to the field excursion $\nabla\phi$. Inbound and outbound trajectories sample different effective field configurations, with the template's velocity-projected term $B(\phi)(v \cdot \nabla\phi)^2$ introducing velocity-dependent anisotropy in the fitted response strength (template-level modulation; the propagating amplitude is null on the canonical branch, §3.5).

- Local-time plasma modulation (heuristic envelope coefficient): The ionospheric plasma density varies with local time, providing environment-dependent gradient suppression of the scalar field through $f_{\rm plasma}(\rho) = (1 + \rho/\rho_{\rm crit})^{-0.3}$ on IRI-derived densities. This factor is an active nominal coefficient of the Step 007 envelope — contributing modulation factors of 0.20–0.95 across the gated ensemble — carried as a template-layer term rather than an action-derived scalar–plasma coupling (Section 3.10), and distinct from the stronger Debye attenuation ansatz quarantined at $S_{\rm plasma} = 1$. Its day-side/night-side organisation remains a directional hypothesis pending a first-principles plasma coupling.

- Velocity-dependent template regime: High-velocity flybys ($v > 16$ km/s) enter the velocity-activated branch of the fitted response template (empirical scale $v_{\rm trans} \approx 16.8$ km/s, phenomenological ansatz per §3.5). Cassini’s high perigee velocity (19.0 km/s) samples this branch while also carrying a near-zero reference prediction, so its corrected anomaly is sign-consistent but its per-flyby amplitude rescaling is poorly constrained.

Model refinement opportunities: The $\beta_{\rm fit}$ scatter provides diagnostic power for improving the theory. Specifically:

- *Altitude-dependent gradient modulation:* The effective transition radius may vary with flyby geometry; a density-profile model incorporating Earth's crustal structure and core-mantle boundary could reduce tension for trajectories that currently show sign or amplitude mismatch at $\beta_{\rm ref}$.

- *Trajectory effects:* Full 3D trajectory integration (Section 4.1.2) confirms that inclination- and velocity-dependent modulation along the reconstructed path contributes modest corrections (≤20%) to the perigee approximation for primary detections. Larger deviations for Cassini and marginal cases reflect genuine sensitivity to trajectory geometry in cancellation regimes where the TEP signal is already small.

- *Spacecraft-specific factors:* Antenna configuration, solar panel orientation, and spacecraft mass distribution may introduce systematic variations not captured by the point-particle approximation.

Falsification criterion: A solar source-charge projection $\alpha_{\rm eff}^{(\odot)} = S_\Sigma^{(\odot)}\alpha_0$ incompatible with the Cassini PPN band after honest propagation of UCD uncertainties would falsify the current screening narrative. The solar-screened calculation (Section 4.6.1a) remains inside that band.

PPN constraints: Any solar system test that improves the Cassini bound on $\gamma$ would further constrain $\beta_{\rm fit}$. Tighter $|\gamma - 1|$ limits would place more stringent requirements on the geometric screening efficiency, potentially pushing the required transition radius to higher densities.

Falsification criterion: On Paper 0's canonical $\sigma=1$ reciprocal closure, $\gamma_{\rm PPN}-1\equiv 0$ identically at $B_{\rm eff}=0$ and $\delta\gamma_{\rm disf}=+4.62\times 10^{-8}$ at $1.6\,R_\odot$ for natural $B_0=+1$, while the $\sigma=0$ lapse-only diagnostic comparator predicts $\gamma_{\rm PPN}-1=-4.32\times 10^{-8}$ (ceiling $S_\Sigma^{(\odot)} \lesssim 1.15\times 10^{-5}$, or $5.8\times 10^{-6}$ isotropic). A next-generation solar-conjunction measurement detecting $|\gamma - 1|$ inconsistent with the canonical $\sigma=1$ prediction ($+4.62\times 10^{-8}$ at $B_0=+1$) or exceeding the screened source-charge bounds would exclude the corresponding branch.

Sharp kill criterion: If independent DSN/OD reanalysis of NEAR, Galileo 1990, or Rosetta 2005 confirms the published anomalies but with revised trajectory geometry that yields positive TEP predictions at $\beta_{\rm ref}$ and produces fitted $\beta_{\rm fit}$ violating the Cassini PPN bound ($|\gamma - 1| > 2.3 \times 10^{-5}$), the TEP screening mechanism would be falsified.

Directional dependence: The model predicts that anomalies should correlate with the spacecraft trajectory through Earth's gravity well, not with heliocentric position or other external factors. This prediction is satisfied: anomalies appear only during Earth gravity assists, not during interplanetary cruise.

Falsification criterion: Detection of anomalous velocity shifts during interplanetary cruise (far from any planetary gravity well) would falsify the TEP explanation, which requires proximity to massive bodies.

Null results: The TEP framework explains two distinct categories of null results observed in the data: (1) *High-altitude gradient suppression* — flybys above ~2500 km (Stardust, OSIRIS-REx, BepiColombo, Rosetta 2007, and the published Rosetta 2009 null/bound) where the field gradient is too small to produce detectable effects; and (2) *Geometric cancellation* — flybys with nearly symmetric trajectories where the non-radial component of the artefact kernel cancels (MESSENGER at 2347 km, $|\cos\delta_{\rm in} - \cos\delta_{\rm out}| \approx 0.005$; Rosetta 2007 and 2009 are comparably weak-geometry cases). Galileo 1992, formerly grouped here under the transcribed null entry, is on the corrected catalogue a genuine negative detection and is treated with the detections. Both categories are supported by existing data.

Consistency test: A flyby at altitude < 1500 km with symmetric trajectory geometry showing a large anomaly (> 5 mm/s) would be inconsistent with the geometric cancellation mechanism and would require revisiting the model assumptions.

Eccentric-orbit clock bound: An unscreened ($y=1$) Yukawa excursion $\psi_{\rm uns} = 2\Phi_N$ extended on $\lambda_T = 4200$ km would imply an orbit-modulated clock-rate offset $\Delta\eta \approx 2.1\times10^{-11}$ on the Galileo disposal-orbit pair GSAT-0201/0202 ($a \approx 2.8\times10^{4}$ km, $e \approx 0.162$; $r_p = 23{,}445$ km, $r_a = 32{,}510$ km), exceeding the Delva et al. (2018) anomalous eccentric-orbit redshift bound ($\alpha = (0.19 \pm 2.48)\times10^{-5}$, $2\sigma$ upper limit $\alpha < 5.15\times10^{-5}$ on $\Delta\Phi_N/c^2 = 5.27\times10^{-11}$) unless $\lambda_T \le 1.30\times10^{3}$ km. However, when evaluated under Paper 0's selected two-branch master action ($du/dr = y_{\rm tb}(g_\oplus)\,g_\oplus/c^2$, Step 045), kinetic screening at $r = 23{,}445$–$32{,}510$ km ($y_{\rm tb} \simeq 7.5\times10^{-7}$) suppresses the eccentric-orbit modulation to $\Delta u_{\rm master} = 3.93\times10^{-17}$, corresponding to $\alpha_{\rm master} = 7.45\times10^{-7}$ — passing the Delva et al. (2018) bound by a factor of $69.1\times$ with zero free parameters while leaving the lateral correlation scale $L_c \approx 4{,}200$ km and the non-integrable holonomy sector untouched. By the same token, evaluating Step 043 at the Delva-compliant radial relaxation scale $\lambda_T = 1{,}200$ km (within Papers 3 and 14's $1{,}070$–$1{,}925$ km raw-SPP/MGEX clock-correlation band) attenuates the Galileo disposal-orbit modulation by $6.62 \times 10^{-7}$ while retaining $2.1$–$7.1$ mm/s RMS postfit residuals (peaks $20.5$–$82.1$ mm/s) on low-perigee clock-carrying passes and sharpening the high-altitude cutoff above $2{,}500$ km to $\le 0.14$ mm/s (Section 4.6.3a); conversely, if quasi-static kinetic screening $y_{\rm tb}(g_\oplus)$ governs transported onboard clocks on hyperbolic trajectories as well, the clock-carrying excursion is suppressed unless $\lambda_T \le 1{,}300$ km or non-adiabatic perigee transit escapes elliptic pinning. Because archived DSN `TRK-2-34` tracking files routinely log one-way (`F1`) USO-referenced Doppler passes during station acquisition and handover windows, this clock-carrying residual signature is directly testable on existing flyby archives without awaiting a dedicated mission.

Testable predictions: The TEP framework makes falsifiable predictions that can be tested with additional Earth flyby data. Based on the gated fitted $\beta_{\rm fit}$ values (order $10^{-3}$), the model predicts:

- Flybys at perigee altitude < 2000 km should show detectable anomalies (1–10 mm/s)

- Flybys at perigee altitude 2000–3000 km should show marginal anomalies (0.1–5 mm/s)

- Flybys at perigee altitude > 5000 km should show no detectable anomaly (< 0.1 mm/s)

These predictions assume spacecraft velocity profiles similar to historical flybys. Precise predictions require detailed trajectory data from mission navigation teams. Any flyby with adequate DSN-quality tracking provides an opportunity for independent validation or falsification of the TEP framework.

## 5.11 Addressing the $\beta_{\rm fit}$ Parameter Scatter

The six flybys give Cochran Q = 1378.22, reduced χ² = 275.64 and I² = 99.64%. NEAR and Rosetta 2005 account for 95.9% of the weight, so the pooled amplitude is particularly sensitive to their geometry.

Testable predictions: With detailed trajectory reconstruction (velocity vectors at perigee), the following can be tested:

- $\beta_{\rm fit} \propto 1/|v_\perp|$ (anticorrelation with perpendicular velocity)

- $\beta_{\rm fit} \propto |\cos(i)|$ (correlation with equatorial inclination)

- $\beta_{\rm fit} \propto \cos({\rm latitude})$ (correlation with equatorial perigee)

The largest informative amplitude is Galileo 1992 (0.05833), followed by Galileo 1990 (0.01517), NEAR (0.00916) and Rosetta 2005 (0.00561). The relative roles of environment, tracking and template error remain unresolved.

## 5.12 Model Assumptions and Domain of Validity

The TEP Temporal Topology model relies on several explicit assumptions that define its domain of validity:

Assumption 1: Scalar-tensor gravity framework. The field-amplitude prescription uses the canonical Paper 0 amplitude-sector normalization — a conformally coupled scalar field $\phi$ whose terrestrial excursion $\psi_{\rm uns} = 2GM_\oplus/(R_\oplus c^2) = 1.3926\times10^{-9}$ is parameter-free and $\beta_A$-independent (Section 3.4). The earlier inverse-power realization ($V(\phi) \propto \Lambda^{4+n}/\phi^n$) is excluded by the Paper 0 F1 constraint under $\beta_A = -1$ and is retained in Step 010 only as an excluded-branch contrast. Alternative amplitude-sector completions would yield different predictions.

Assumption 2: Geometric screening via Temporal Shear suppression. This mechanism requires that Earth develops a continuous spatial profile (Temporal Topology) where the scalar field gradient is suppressed by the environmental-state operator $\mathcal{S}_\Sigma(\mathcal{E})$ — the density projection being the relevant coordinate in this near-Earth application. This transition radius is computed from the field equation and depends on the assumed density profile (5515 kg/m$^3$ for Earth interior, 2700 kg/m$^3$ for crust, 1.225 kg/m$^3$ for atmosphere). Different density profiles would modify the relaxation length by $\sim 10\%$.

Assumption 3: Instantaneous coupling. The model assumes the TEP effect manifests instantaneously during perigee passage, with no memory or hysteresis effects. This is consistent with the field equation structure but could be violated if the scalar field has dynamical relaxation times longer than the flyby duration ($\sim$hours).

Assumption 4: Negligible spacecraft mass. The model treats spacecraft as test particles, ignoring their self-gravity. This is justified as spacecraft masses ($\sim 500$–5000 kg) are 21 orders of magnitude smaller than Earth mass.

Assumption 5: Spherical Earth symmetry. The Disformal Temporal Topology field is computed assuming spherical symmetry. Earth's oblateness ($J_2 = 1.08 \times 10^{-3}$) introduces $\sim 0.1\%$ corrections to the gravitational potential, negligible compared to the three-order-of-magnitude anomaly amplitude variation.

Domain of validity: The model is valid for flybys with perigee altitudes below the transition region ($\sim 2500$ km) and velocities in the range 10–20 km/s. Extrapolation outside this parameter space requires caution. High-altitude or near-threshold null cases such as Rosetta 2007 (5301 km), Rosetta 2009 (2572 km), Stardust, OSIRIS-REx, and BepiColombo provide limited constraint on the fitted coupling but test that the anomaly does not persist where the geometry envelope predicts strong suppression or no public detection exists.

## 5.13 Limitations and Caveats

A rigorous assessment of this analysis requires explicit acknowledgment of several limitations, their impact on conclusions, and mitigation strategies:

1. Data provenance and independence:

- *Issue:* The analysis relies on published anomaly values from Anderson et al. (2008) and companion publications rather than independent reanalysis of raw DSN tracking data.

- *Impact:* Systematic errors in the original orbit determination (e.g., unmodeled spacecraft maneuvers, antenna offset corrections) would propagate directly to this analysis. The reported uncertainties (0.01–1.00 mm/s) may not fully capture all systematic contributions.

- *Mitigation:* The literature values are derived from NASA/JPL orbit determination using the same software (ODP) employed for interplanetary navigation, with established systematic error budgets. Cross-validation between independent analyses (JPL vs. ESA/ESOC for Rosetta) shows consistency at the 0.1 mm/s level.

- *Validation:* Direct access to DSN tracking archives would enable independent orbit fits with explicit systematic error modeling. The pipeline implements Steps 005–006 and 028–031 for that purpose; ingest is deferred in the present release (Step 028: no perigee-matched products; Step 030: inconclusive). Re-analysis when data are available is the key validation step.

2. Sample size and selection effects:

- *Issue:* Six flybys enter the Step 008 inverse-variance $\beta_{\rm fit}$ ensemble (NEAR, Galileo 1990, Rosetta 2005, Cassini, Galileo 1992, MESSENGER), all sign-consistent at $\beta_{\rm ref}$ on the corrected catalogue. Cassini and MESSENGER carry near-zero reference predictions, so their fitted $\beta_{\rm fit}$ are poorly constrained and contribute negligible weight; the amplitude-informative core remains four flybys. This yields modest statistical power for distinguishing fine-grained geometry hypotheses.

- *Impact:* Small sample size increases susceptibility to over-interpretation of single-proxy decompositions and reduces ability to test alternative screening functional forms.

- *Justification:* The accessible set of low-altitude, well-tracked Earth flybys is small by nature of the mission cadence.

- *Model-selection sensitivity:* As shown in Section 4.5.3, relative BIC and spacecraft-holdout rankings depend on whether prediction-proportional fractional scatter or shared additive scatter is adopted across the nine scored rows.

- *Sample expansion:* Additional Earth flybys with adequate tracking precision would strengthen the statistical analysis and enable tests of model variations. Approximately $n \approx 74$ primary detections would be required to achieve 80% power to distinguish between geometry-dependent modulation of effective coupling and a single pooled amplitude held fixed across rows (conservative estimate: $n \approx 153$).

3. Trajectory reconstruction uncertainties:

- *Issue:* Trajectories from JPL Horizons are post-fit ephemerides that already include the anomalous velocity shifts in their reconstruction. This introduces circularity: the trajectory used to compute TEP predictions incorporates the anomaly being modeled.

- *Impact:* The perigee altitude and velocity values may have systematic offsets of $\sim 1$ km and $\sim 1$ m/s respectively, propagating to $\sim 1\%$ uncertainty in TEP predictions.

- *Mitigation:* The TEP model depends primarily on the ratio of gravitational potential gradients, which is insensitive to small trajectory perturbations. A 1% trajectory error produces $\sim 1\%$ error in predicted $\Delta v$, negligible compared to the three-order-of-magnitude amplitude variation between flybys.

- *Previously unavailable flybys:* Rosetta 2007 (Δv = 0.02 mm/s reported) was initially unavailable in JPL Horizons due to spacecraft identifier conflicts (JPL ID -85 returns no ephemeris for these dates). This flyby is now included in the analysis using ESA SPICE kernels, which provide independent trajectory data. Rosetta 2009 is a published null/bound case (Δv = 0.00 ± 0.05 mm/s reported) with Horizons-reconstructed asymptotic geometry ($\cos\delta_{\rm in} - \cos\delta_{\rm out} = +0.0374$, Table 2); it enters the full $n = 9$ Step 026 model comparison and Step 039 prediction table (Table 10), while failing the S/N ≥ 2 pre-fit gate for the Step 008 individual-$\beta_{\rm fit}$ calibration subset.

Assumption 1: Post-fit trajectory independence: The analysis uses JPL Horizons ephemerides, which are post-fit trajectories incorporating all available tracking data including the anomalous velocity shifts. This introduces a potential circularity concern: if the orbit determination process absorbed the anomaly into the trajectory fit, the TEP predictions would be based on trajectories that already contain the effect under investigation. However, several factors mitigate this concern:

- Scale separation: The flyby anomalies are velocity shifts of order 1-10 mm/s, whereas the perigee velocities are order 10 km/s. The anomaly represents a fractional change of $10^{-7}$ to $10^{-6}$ in the velocity vector. Orbit determination processes typically converge to solutions with residuals at the mm/s level, meaning the anomaly is comparable to the solution precision rather than being absorbed into the trajectory.

- Global fit constraint: JPL Horizons trajectories are constrained by tracking data spanning years, not just the flyby epoch. The global fit includes pre-flyby and post-flyby arcs that are not affected by the anomaly. The perigee geometry (altitude, velocity) is determined by the global orbit solution, which is dominated by the long-arc data rather than the short perigee passage where the anomaly manifests.

- Independent verification: The Rosetta 2005 and 2007 trajectories were obtained from ESA SPICE kernels, which use independent orbit determination software and tracking networks. The consistency between JPL and ESA trajectory solutions for these flybys supports the validity of using post-fit trajectories.

- Rosetta 2007, Rosetta 2009 and Juno provide three published nulls or bounds. Stardust, OSIRIS-REx and BepiColombo have no public anomaly determination in the catalogue and contribute no null constraint. A common reanalysis would help distinguish trajectory effects from differences in orbit determination across missions.

While the circularity concern cannot be entirely eliminated without independent raw DSN data analysis, the scale separation, global fit constraints, and independent ESA verification provide sufficient justification for using JPL Horizons trajectories in this analysis.

4. Phenomenological gradient suppression model:

- *Issue:* The screened field model uses parameterized density-dependent field values and anchors the terrestrial excursion on the canonical amplitude-sector normalization ($\psi_{\rm uns}$, Section 3.4) with a phenomenological relaxation profile, rather than a full first-principles profile calculation from the microscopic scalar action.

- *Mitigation:* The canonical normalization is parameter-free — fixed by Earth's measured mass and radius and independent of $\beta_A$ — and the excluded inverse-power branch is retained only as a contrast diagnostic (Step 010). One free phenomenological parameter remains ($\beta_{\rm fit}$, a trajectory-response amplitude distinct from the bare coupling $\beta_A = -1$), preserving predictive power.

- *Validation:* Comparison with numerical Temporal Topology field solvers would validate the phenomenological approximation. Additionally, a plasma-model sensitivity analysis (`scripts/utils/plasma_screening.py`) tests three functional forms for plasma attenuation—exponential, power-law, and linear—quantifying the coefficient of variation across flybys under each form. If the CV and spread ratio are similar across forms, the conclusions are robust to the specific plasma ansatz choice.

5. Systematic error budget:

- *DSN measurement systematics:* Antenna phase center motion ($\sim 0.1$ mm/s), tropospheric delay modeling ($\sim 0.05$ mm/s), and station position errors ($\sim 0.02$ mm/s) contribute to the anomaly uncertainty budget. These are partially correlated across flybys, potentially affecting the weighted mean calculation.

- Galileo 1990 has a quoted error of 0.08 mm/s. Omitting it shifts the pooled amplitude from 0.00780 to 0.00748. The larger effect on the fitted disformal multiplier when both encounters are withheld motivates treating the spacecraft as the unit of validation.

- *Orbit determination methodology:* The pre-perigee to post-perigee residual comparison assumes constant systematic errors. Time-varying systematics (e.g., thermal expansion) could produce spurious velocity signatures.

If the Juno null is confirmed by independent minimal-OD reanalysis: The fixed-amplitude Step 039 cross-catalog hypothesis is stressed for this flyby. It fails only if the prediction-uncertainty model can be independently tightened enough that Juno remains a detectable forecast. The original detections in older analyses would then require re-evaluation as possible systematic errors in less sophisticated OD pipelines.

A recovered shift under uniform minimal-OD reprocessing would likewise require matched treatment of the historical anomaly encounters and controlled synthetic-injection tests (Section 5.7a) to determine whether empirical acceleration parameters absorbed a real perigee signature.

## 5.14 Evidence Ledger for Review

The following evidence ledger documents the core model-comparison and cross-check entries required for independent assessment:

- Restricted TEP vs Null gives BIC(Null) − BIC(restricted) = +16698.3 under the fractional model. The zero model receives no extra scatter.

- Restricted TEP vs Anderson gives BIC(Anderson) − BIC(restricted) = +0.86 under fractional scatter and +0.55 with shared additive scatter.

- External anchors: GNSS atomic-clock correlation anchors $\lambda_T = 4200$ km under the Paper 6 §2 identification (Step 016 records the bookkeeping consistency of the adopted constant with its own anchor); UCD saturation model gives $S_\oplus \approx 0.35$ (Step 010); Cassini solar conjunction constrains $|\gamma - 1|$ (Section 4.6).

- Null-catalog stress test. Step 039 gives a log likelihood gain of 122.22 under diagonal weighting and +27.75 under a shared amplitude covariance.

- Failure-mode accounting: velocity-template regime classification via the empirical scale $v_{\rm trans} \approx 16.8$ km/s (phenomenological ansatz, §3.5) and sign-rule consistency checks (Step 007/017).

- Machine-checked manuscript: this document is generated from `site/components/*.html` and audited against pipeline JSON outputs by Step 027.

## 5.15 Summary

Within these explicitly defined scope boundaries—link-class conditioning, literature-derived $\Delta v$ inputs, and finite-sample heterogeneity—TEP with Temporal Shear suppression within continuous Temporal Topology organizes the Earth flyby anomaly with a single fitted amplitude on pre-specified geometry and defines falsifiable predictions for future clock-carrying planetary encounters.

## 6. Conclusions

This study investigated whether the Temporal Equivalence Principle (TEP), through the clock-sector reduction-artefact channel identified in Paper 0 and scoped to its observable classes in Section 5.2, can organize the Earth flyby anomaly—unexplained velocity shifts observed during spacecraft gravity assists. The analysis of twelve Earth flyby events spanning nine spacecraft (Galileo 1990/1992, NEAR, Cassini, Rosetta 2005/2007/2009, MESSENGER, Juno, Stardust, OSIRIS-REx, BepiColombo) yields the following key findings:

- Six-member TEP ensemble: Inverse-variance fitting (Step 008) enters NEAR ($13.46 \pm 0.13$
mm/s), Galileo 1990 ($3.92 \pm 0.08$ mm/s), Rosetta 2005 ($1.80 \pm
0.03$ mm/s), Cassini ($-2.00 \pm 1.00$ mm/s), Galileo 1992 ($-4.60 \pm 1.00$ mm/s), and MESSENGER ($+0.02 \pm 0.01$ mm/s) under the S/N ≥ 2 pre-fit admission gate (with `strict_sign_gate = false` in the active pipeline configuration). Evaluated on the ungated catalogue prior to S/N filtering, all 7 of 7 published nonzero anomalies (including Rosetta 2007; one-sided binomial $p = 0.0078$) agree in sign with the reference prediction at $\beta_{\rm ref}=10^{-4}$, so the six S/N-qualified detections also satisfy sign concordance without selection circularity. At $\beta_{\rm ref}$, Rosetta 2005 predicts $\Delta v_{\rm TEP} = 0.0321$ mm/s vs $1.80$ mm/s observed, yielding $\beta_{\rm fit} = 5.61\times10^{-3}$. Cassini and MESSENGER carry near-zero reference predictions, so their per-flyby rescalings are poorly constrained and contribute negligible pooled weight. Across the tightly constrained positive detections (Rosetta 2005, NEAR at $9.16\times10^{-3}$, and Galileo 1990 at $1.52\times10^{-2}$), $\beta_{\rm fit}$ spans a factor of 2.7 ($5.61\times10^{-3}$ to $1.52\times10^{-2}$), extending to a factor of 10.4 overall with Galileo 1992 at $5.83\times10^{-2}$,
consistent with geometry-dependent modulation (the plasma term is a bounded heuristic envelope coefficient; the stronger Debye attenuation ansatz is quarantined at $S_{\rm plasma}=1$, Section 3.10). The flyby
trajectory-response amplitudes $\beta_{\rm fit}$ are distinct from the
bare conformal coupling $\beta_A = -1.0$ and from the Cassini source
charge $\alpha_{\rm eff}^{(\odot)} = S_\Sigma^{(\odot)}\alpha_0$. Cassini
PPN compliance is evaluated through the solar source-charge projection
(Section 4.6.1a), not through the fitted flyby amplitudes.

- The inverse-variance mean is $\beta_{\rm fit}=7.80 \times 10^{-3}$ with formal uncertainty $6.29 \times 10^{-5}$ and Birge-scaled uncertainty $1.04 \times 10^{-3}$. The random-effects estimate is $1.09 \times 10^{-2} \pm 1.82 \times 10^{-3}$ with between-flyby dispersion $\tau=3.18 \times 10^{-3}$. Heterogeneity is extreme (I² = 99.64%).

- PPN compliance via Temporal Topology screening: The Cassini solar conjunction experiment provides the tightest bound on the post-Newtonian light-propagation sector, measuring $\gamma = 1 + (2.1 \pm 2.3) \times 10^{-5}$. This constrains the solar-system Shapiro/light-propagation sector but does not directly test spatial clock-sector covariance, one-way residual shear, or low-density temporal-shear recovery. The fitted $\beta_{\rm fit}$ values are flyby trajectory-response amplitudes, not the Cassini source charge $\alpha_{\rm eff}^{(\odot)} = S_\Sigma^{(\odot)}\alpha_0$. Cassini PPN compliance is evaluated through Paper 0's canonical $\sigma=1$ reciprocal light-cone closure (Section 4.6.1a), where linear $\gamma_{\rm PPN}-1 = -2(1-\sigma)\beta_A^2 S_\Sigma^{(\odot)}/(1+2\beta_A^2 S_\Sigma^{(\odot)}) \equiv 0$ identically at $B_{\rm eff}=0$ and kinetically dressed disformal coupling at natural $B_0=+1$ gives $\delta\gamma_{\rm disf}=+4.62\times 10^{-8}$ at $1.6\,R_\odot$ ($498\times$ below the Cassini uncertainty). Even on the non-reciprocal $\sigma=0$ diagnostic comparator ($y_{\rm tb}(1.6\,R_\odot)=2.16\times 10^{-8}$, $\gamma_{\rm PPN}-1=-4.32\times 10^{-8}$), Paper 0's source-charge convention $S_\Sigma^{(\odot)} \sim 2\times 10^{-6}$ lies inside the $\sigma=0$ diagnostic ceiling $S_\Sigma^{(\odot)} \lesssim 1.15\times 10^{-5}$ ($5.8\times 10^{-6}$ isotropic-conformal comparator), while nested two-body kinetic screening evaluates at $\sim 10^{-15}$ along the 1 AU path. This supports the claim that TEP reduces to the GR PPN light-propagation limit in the screened solar environment while reserving its discriminating predictions for observables outside the Cassini measurement class.

- The published bounds for Rosetta 2007, Rosetta 2009, and Juno ($0.0 \pm 1.0$ mm/s safe-mode-limited trajectory-reconstruction sensitivity; Thompson et al. 2014) are consistent with the pooled template within $3\sigma$ once Birge-scaled amplitude uncertainty is propagated ($2.80\sigma$ for Juno; $3.02\sigma$ observation-only deterministic fixed-amplitude warning case). Step 021 withholds mission-specific survival factors. Three unreported flybys have no measured anomaly for scoring.

- Multiple independent lines of evidence: Altitude-dependent
anomaly pattern (see point 6), historical
timeline and the OD filtering mechanism motivate the hypothesis that
modern orbit determination can treat TEP-like signals as systematic
errors. However, mission-specific survival factors are not computed in
this paper: Step 021 withholds $F_{\rm OD}$ until real OD configuration
data are available, and the synthetic Step 012 OD run is quarantined
from manuscript inference.

- Temporal Topology screening support: The response template
organizes the catalogue pattern — null results on high-altitude flybys, where the conformal excursion is shallow, and large anomalies on low-altitude encounters — conditional on observable class: in the coherent two-way class of the published catalogue the organization measures how strongly the recorded anomalies track the trajectory geometry the artefact kernel encodes, while the mechanism-level signature is confined to clock-carrying links (Section 5.2). Altitude alone is not the relevant TEP discriminator; the pattern is governed by the full trajectory-geometry response, which combines altitude, asymmetry, velocity and field structure.

- Systematic uncertainty compression: Transitioning from
empirical characteristic suppression factors to a UCD-derived estimate via
the Self-Consistent Field (SCF) solver and the corrected uncertainty analysis (Step 025) provides a rigorous uncertainty budget. The total relative uncertainty is 152.5%, with heterogeneity contributing 149.7% and systematic uncertainty contributing 29.2%. The systematic component is dominated by characteristic suppression uncertainty (25.0%, Paper 6 UCD) and relaxation length uncertainty (15.0%, SCF theoretical prior). This shift from "parameter fitting" to "systematic prediction" with proper variance decomposition strengthens the theoretical foundation of the TEP analysis.

- The spacecraft holdouts distinguish the predictive performance of the templates from their fit to the full catalogue. The two scatter models produce different rankings.

- The widened scan of spacecraft alignment plus a weighted Earth projection peaks at w = −2.325 with r = 0.961. Rescanning 801 weights in each of 20,000 permutations gives p = 0.00735. Holding this weight fixed and omitting Cassini and MESSENGER gives r = −0.010. These encounters have exceptionally small predicted shifts, so their ratios dominate the association.

## Significance

The TEP interpretation of the Earth flyby anomaly provides a coherent theoretical framework connecting spacecraft dynamics to fundamental physics. The flyby trajectory-response amplitude $\beta_{\rm fit} \approx 7.80\times10^{-3}$ (weighted mean) is a trajectory-response coefficient, not the bare coupling $\beta_A$ or the Cassini source charge $\alpha_{\rm eff}$. Interpreted as the clock-sector amplitude response under the amplitude–shear split, the flyby catalogue's geometric organization is consistent with solar system constraints and organizes the anomalous velocity-shift pattern. What that organization attests is conditional on the tracking-link class: the published catalogue is assigned to the coherent-transponder class on the literature-based ledger of Section 5.2, pending encounter-specific tracking verification; in that class the clock-sector term is absent at the observable (Section 5.2), so the catalogue pattern constrains the response template's structure while the mechanism's claim is carried by the falsifiable prediction of an m/s-scale signature on the first clock-carrying flyby pass.

Unlike ad hoc modifications to gravity, the TEP framework preserves all successes of general relativity in solar system tests while supplying a structured account of the anomaly pattern in the specific regime of planetary gravity assists — an account whose mechanism-level claim is scoped to the clock-carrying link classes of Section 5.2 rather than asserted for the recorded catalogue. The geometric amplitude response, calibrated by independent UCD saturation analysis, is essential for the flyby amplitude and environmental response: without it, the required $\beta_{\rm fit}$ would not produce the observed trajectory-dependent residuals.

Template-organization metrics: The quantitative validation summarizes how the restricted geometric response template organizes the published catalogue (measuring empirical template compression rather than mechanism-level confirmation in the coherent two-way observable):

- Effect sizes: Cohen's $d$ relative to the published null population ($n_{\rm null}=3$) yields a large effect for NEAR ($d \approx 2.5$), medium for Galileo 1990 ($d \approx 0.73$), large-in-magnitude negative for Galileo 1992 ($d \approx -0.87$), and small effects for Rosetta 2005 ($d \approx 0.34$) and Cassini ($d \approx -0.38$). The coefficient of variation CV $\approx 149.7\%$ across the six gated $\beta_{\rm fit}$ fits is inflated by the near-zero-prediction members and reflects genuine geometry-dependent modulation at fixed envelope.

- Flexible TEP gives the lowest BIC (21.64) for nine rows under fractional scatter, while restricted TEP (31.41) edges Anderson (32.27). The fitted disformal response has the opposite sign to the nominal contribution.

- Anderson has the best fractional-scatter holdout score. Restricted TEP leads with shared additive scatter in both BIC (39.18 vs 39.72) and spacecraft holdout (−25.15 vs −34.35), largely through NEAR and Juno.

- Robustness: Bootstrap resampling, leave-one-out
recomputations, and auxiliary robust checks are reported in Step 008/013.

- The two Galileo encounters have the expected opposite signs. Both restricted predictions underestimate the magnitudes in the joint holdout.

- The disformal coefficient is sensitive to the plasma prescription and to which spacecraft are included in training (Section 4.5.3–4.5.4).

## Robustness Assessment

Several potential concerns have been investigated and addressed through rigorous statistical analysis (Step 024, Step 025, Step 026), complementing the full-catalogue rank statistics of Section 4.3:

Data provenance: The analysis relies on published anomaly values from Anderson et al. (2008) rather than independent DSN re-analysis. This is addressed by: (a) cross-referencing multiple literature sources for consistency, (b) demonstrating that TEP predictions match the observed anomaly pattern (altitude dependence, trajectory geometry), (c) providing a framework for raw DSN data re-analysis to independently test the suppression hypothesis. The current repository state provides mission discovery, structured requests, and an ingestion scaffold; in typical runs most missions do not yet have indexed local raw Doppler products available for reprocessing (pipeline ingest status `no_indexed_products`). The DSN pathway is therefore an explicit falsification route, not a completed independent reanalysis across the catalog.

The pooled mean is dominated by NEAR and Rosetta 2005. The four informative per-flyby amplitudes span a factor of 10.4. The dispersion limits transfer of an amplitude calibration to a new spacecraft.

The reference predictions have the observed signs for both Cassini and Galileo 1992. At the pooled amplitude the predictions are −0.00087 and −0.615 mm/s, respectively, neither reproducing the central observed magnitude, while Juno stands as a marginal deterministic fixed-amplitude warning case ($3.02\sigma$ observation-only against the $0.0 \pm 1.0$ mm/s Thompson et al. 2014 trajectory-reconstruction bound, dropping to $2.80\sigma$ with Birge-scaled pooled mean uncertainty and $2.43\sigma$ under random-effects dispersion; Section 5.7a) whose available public Doppler archive does not cover perigee.

Sample size as complete dataset: The analysis includes all accessible Earth gravity assist flybys with adequate DSN tracking between 1990–2020. The rarity of suitable flyby events (low altitude, Doppler tracking, no major maneuvers) means only a handful of literature anomalies exist; six enter the gated $\beta_{\rm fit}$ ensemble. Step 008 bootstrap 95% CI $[5.58\times10^{-3},\,1.55\times10^{-2}]$ brackets the tightly constrained fits (bootstrap median $7.84\times10^{-3}$). Additional flybys would test envelope refinements rather than restate the same $n=6$ compression.

PPN compliance: The UCD-derived characteristic suppression $S_\oplus \approx 0.35$ is determined from the UCD saturation model. The flyby trajectory-response amplitudes $\beta_{\rm fit}$ are distinct from the Cassini source charge $\alpha_{\rm eff}^{(\odot)} = S_\Sigma^{(\odot)}\alpha_0$; Cassini PPN compliance is evaluated through Paper 0's canonical $\sigma=1$ reciprocal light-cone closure (Section 4.6.1a), where linear $\gamma_{\rm PPN}-1\equiv 0$ at $B_{\rm eff}=0$ and natural $B_0=+1$ yields $\delta\gamma_{\rm disf}=+4.62\times 10^{-8}$ at $1.6\,R_\odot$; on the non-reciprocal diagnostic comparators, Paper 0's convention $S_\Sigma^{(\odot)} \sim 2\times 10^{-6}$ also sits inside the $\sigma=0$ ceiling $S_\Sigma^{(\odot)} \lesssim 1.15\times 10^{-5}$ ($5.8\times 10^{-6}$ isotropic-conformal comparator; $-4.32\times 10^{-8}$ at $y_{\rm tb}(1.6\,R_\odot)=2.16\times 10^{-8}$).

A useful test of the disformal term requires new trajectories with large projected velocities on both asymmetry branches. The scatter prescription, geometry and tracking pipeline should be fixed before examining the shifts.

Independent validation pathways: Several approaches can independently test the TEP hypothesis without relying on the published anomaly values:

- Raw DSN data re-analysis: Analysis of raw DSN tracking
archives from NASA's Planetary Data System using minimal orbit
determination (reduced gravity field expansion, unfiltered Doppler, no
continuity penalties) would test whether TEP signals are filtered by
modern orbit determination methods. This would provide an important test
of the suppression hypothesis.

- Additional flyby analysis: Earth gravity assist
missions provide opportunities for independent detection. Analysis with
both standard and minimal orbit determination methods would test the
suppression prediction.

- GNSS clock correlation: GNSS atomic clock
correlation analysis provides a
cross-consistency check with the GNSS/UCD terrestrial calibration on the transition radius ($R_{\rm sol} \approx
4146$ km, anchored on the GNSS correlation scale $\lambda_T \approx 4200$ km). This shared-input dependency is disclosed explicitly to avoid circular claims of independent validation.

- Lunar Laser Ranging: Precision LLR analysis in related work 
reports a synodic-phase signal consistent with the screening mechanism and 
Temporal Topology Saturation Scale (UCD) framework. Independent LLR validation would 
strengthen the screening mechanism established in this analysis.

## Data Availability

Spacecraft trajectories are available through the JPL Horizons ephemeris service. Literature anomaly values are from Anderson et al. (2008) and companion publications. Analysis code and processed data products are available at https://github.com/matthewsmawfield/TEP-EFA with archived DOI at 10.5281/zenodo.19454862.

## Acknowledgments

The NASA Deep Space Network and Jet Propulsion Laboratory provided the precision Doppler tracking that enabled flyby anomaly detection. The JPL Horizons system provided trajectory reconstruction. This work utilizes published literature values from the Orbit Determination Program analyses by Anderson et al. and collaborators. This research did not receive any specific grant from funding agencies in the public, commercial, or not-for-profit sectors. The author declares no conflicts of interest.

## Additional Considerations

Several avenues for extending this analysis are identified:

Raw DSN data re-analysis: Analysis of raw DSN tracking archives from NASA's Planetary Data System using minimal orbit determination (reduced gravity field expansion, unfiltered Doppler, no continuity penalties) would test whether TEP signals are filtered by modern orbit determination methods. This provides an important test of the suppression hypothesis.

Extended spacecraft sample: Additional flyby events would increase the sample size beyond the current six published nonzero entries (all six sign-consistent in the inverse-variance $\beta_{\rm fit}$ ensemble, with Cassini and MESSENGER marginal at ~2σ). A sample of $n \approx 74$ primary detections would provide sufficient statistical power to distinguish between geometry-dependent modulation of $\beta_{\rm fit}$ and a single universal coupling constant at 80% power (conservative estimate: $n \approx 153$).

- Full numerical Temporal Shear Suppression solver: Implementation of a
numerical Temporal Topology field solver (e.g., using the shooting method or
relaxation techniques) validates the phenomenological gradient
suppression model used in this analysis. This enables prediction of the
Temporal Topology profile without the phase-boundary approximation and
could explain the observed $\beta_{\rm fit}$ scatter through detailed
density-dependent effects.

- Inclination-dependent modeling: Incorporation of
Earth's oblateness ($J_2$) and latitude-dependent density variations
into the TEP model could explain part of the observed $\beta_{\rm fit}$ scatter.
Spacecraft with different orbital inclinations sample different
gravitational field geometries, which modulate the Temporal Topology field
strength.

- Disformal coupling exploration: Extension to
scalar-tensor theories with disformal coupling terms introduces
velocity-dependent gradient suppression that could explain the
correlation between fitted $\beta_{\rm fit}$ and flyby velocity. This provides a
more general framework for understanding the geometry-dependence of the
TEP effect.

- Local-time plasma effects: A first-principles scalar–plasma coupling
derived from the TEP action would test whether ionospheric density
variations with local time modulate the clock-sector response. At
present plasma enters only as a bounded heuristic envelope coefficient,
with the stronger Debye attenuation ansatz quarantined at
$S_{\rm plasma}=1$ (Section 3.10); this bullet records the question as an
open refinement, not a current mechanism.

## References

- Anderson, J. D., Campbell, J. K., Ekelund, J. E., Ellis, J., & Jordan, J. F. 2008, "Anomalous Orbital-Energy Changes Observed during Spacecraft Flybys of Earth," *Phys. Rev. Lett.*, 100, 091102

- Anderson, J. D., & Nieto, M. M. 2009, "Astrometric solar-system anomalies," in *Relativity in Fundamental Astronomy*, IAU Symp. 261, 189

- Antreasian, P. G., & Guinn, J. R. 1998, "Investigations into the Unexpected Delta-V during the Earth Gravity Assist of NEAR," Paper AAS 98-428

- Bertotti, B., Iess, L., & Tortora, P. 2003, "A test of general relativity using radio links with the Cassini spacecraft," *Nature*, 425, 374

- Brax, P., van de Bruck, C., Davis, A.-C., Khoury, J., & Weltman, A. 2004, "Detecting dark energy in orbit: The cosmological chameleon," *Phys. Rev. Lett.*, 93, 200405

- Delva, P., Puchades, N., Schönemann, E., et al. 2018, "Gravitational Redshift Test Using Eccentric Galileo Satellites," *Phys. Rev. Lett.*, 121, 231101

- Einstein, A. 1915, "Die Feldgleichungen der Gravitation," *Sitzungsberichte der Preussischen Akademie der Wissenschaften*, 844

- Halsey, D., et al. 2012, "Anomalous Earth flybys: Status and developments," *Adv. Space Res.*, 50, 362

- Khoury, J., & Weltman, A. 2004, "Chameleon cosmology," *Phys. Rev. D*, 69, 044026

- Lämmerzahl, C., Preuss, O., & Dittus, H. 2006, "Is the physics within the Solar system understood?" in *Lasers, Clocks and Drag-Free Control*, 75, 75

- McCulloch, M. E. 2008, "Modelling the flyby anomalies using a modification of inertia," *MNRAS*, 389, L57

- Meeus, J. 1998, *Astronomical Algorithms*, 2nd edn. (Richmond: Willmann-Bell)

- Mota, D. F., & Shaw, D. J. 2007, "Strongly coupled chameleon fields," *Phys. Rev. Lett.*, 97, 151102

- Nieto, M. M., & Anderson, J. D. 2007, "Search for a solution of the Pioneer anomaly," *Contemp. Phys.*, 48, 41

- Page, G., & McCulloch, M. E. 2009, "Modelling the flyby anomalies using a modification of inertia: Further investigations," *Int. J. Astron. Astrophys.*, 3, 1

- Schive, H.-Y., Chiueh, T., & Broadhurst, T. 2014, "Understanding the Core-Halo Relation of Quantum Wave Dark Matter from 3D Simulations," *Phys. Rev. Lett.*, 113, 261302

- Turyshev, S. G., & Toth, V. T. 2010, "The Pioneer anomaly," *Living Rev. Relativ.*, 13, 4

- Will, C. M. 2014, "The confrontation between general relativity and experiment," *Living Rev. Relativ.*, 17, 4

- Folkner, W. M., et al. 2022, "Planetary ephemeris DE440," *IPN Progress Report*, 42-284, 1

- JPL Horizons, "NASA/JPL Horizons System" https://ssd.jpl.nasa.gov/horizons/ (accessed 2024)

- Morley, T., & Budnik, F. 2007, "Rosetta Navigation at its First Earth-Swingby," *Proceedings of the 20th International Symposium on Space Flight Dynamics*

- Müller, J., Soffel, M., & Klioner, S. A. 2008, "Geodesy and relativity," *Journal of Geodesy*, 82, 133

- Müller, J., et al. 2010, "Relativistic models for spacecraft tracking," *Acta Astronautica*, 67, 975

- Thompson, P. F., Abrahamson, M. J., Ardalan, S., & Bordi, J. J. 2014, "Reconstruction of Earth Flyby by the Juno Spacecraft," *Advances in the Astronautical Sciences*, 152, 3229–3242 (Paper AAS 14-435; NASA NTRS 20160008163)

- Ciufolini, I., & Pavlis, E. C. 2004, "A confirmation of the general relativistic prediction of the Lense-Thirring effect," *Nature*, 431, 958

- IERS Conventions 2010, IERS Technical Note No. 36, eds. Petit, G. & Luzum, B.

- Brax, P., & Burrage, C. 2014, "Constraining screened modified gravity with the CASPEr experiment," *Phys. Rev. D*, 90, 104009

- Lemoine, F. G., et al. 1998, "The Development of the NASA GSFC and NIMA Joint Geopotential Model," in *Proceedings of the International Symposium on Gravity, Geoid, and Marine Geodesy*, Tokyo, Japan

- Pavlis, N. K., et al. 2012, "The development and evaluation of the Earth Gravitational Model 2008 (EGM2008)," *J. Geophys. Res.*, 117, B04406

- Mocz, P., Vogelsberger, M., Robles, V., et al. 2018, "Galaxy Halos from Fuzzy Dark Matter," *Phys. Rev. Lett.*, 121, 141102

- Moyer, T. D. 2000, *Formulation for Observed and Computed Values of Deep Space Network Data Types*, JPL Publication 00-7

- Burrage, C., & Sakstein, J. 2016, "Tests of Ambient Symmetry Restoration," *Living Rev. Relativ.*, 21, 1

- Upadhye, A., Hu, W., & Khoury, J. 2012, "Quantum stability of chameleon field theories," *Phys. Rev. Lett.*, 109, 041301

- Joyce, A., Jain, B., Khoury, J., & Trodden, M. 2015, "Beyond the cosmological standard model," *Phys. Rept.*, 568, 1

- Kass, R. E., & Raftery, A. E. 1995, "Bayes Factors," *J. Am. Stat. Assoc.*, 90, 773

- Clifton, T., Ferreira, P. G., Padilla, A., & Skordis, C. 2012, "Modified gravity and cosmology," *Phys. Rept.*, 513, 1

- Higgins, J. P., & Thompson, S. G. 2002, "Quantifying heterogeneity in a meta-analysis," *Stat. Med.*, 21, 1539

### TEP Research Series

Smawfield, M. L. (2025). *Temporal Equivalence Principle: Dynamic Time & Emergent Light Speed*. Preprint (Jakarta). Zenodo. DOI: 10.5281/zenodo.16921911 (Paper 0)

Smawfield, M. L. (2025). *Global Time Echoes: Distance-Structured Correlations in GNSS Clocks*. Preprint (Jaipur). Zenodo. DOI: 10.5281/zenodo.17127229 (Paper 1)

Smawfield, M. L. (2025). *Global Time Echoes: 25-Year Analysis of CODE Precise Clock Products*. Preprint (Cairo). Zenodo. DOI: 10.5281/zenodo.17517141 (Paper 2)

Smawfield, M. L. (2025). *Global Time Echoes: Raw RINEX Consistency Test*. Preprint (Kathmandu). Zenodo. DOI: 10.5281/zenodo.17860166 (Paper 3)

Smawfield, M. L. (2025). *Temporal-Spatial Coupling in Gravitational Lensing: A Reinterpretation of Dark Matter Observations*. Preprint (Tortola). Zenodo. DOI: 10.5281/zenodo.17982540 (Paper 4)

Smawfield, M. L. (2025). *Global Time Echoes: Empirical Synthesis*. Preprint (Singapore). Zenodo. DOI: 10.5281/zenodo.18004832 (Paper 5)

Smawfield, M. L. (2025). *Temporal Topology Saturation Scale: Cross-Scale Consistency of $\rho_T$*. Preprint (New Delhi). Zenodo. DOI: 10.5281/zenodo.18064365 (Paper 6)

Smawfield, M. L. (2025). *The Soliton Wake: Exploring RBH-1 as a Temporal Topology Candidate*. Preprint (Blantyre). Zenodo. DOI: 10.5281/zenodo.18059250 (Paper 7)

Smawfield, M. L. (2025). *Global Time Echoes: Optical-Domain Consistency Test via Satellite Laser Ranging*. Preprint (Mombasa). Zenodo. DOI: 10.5281/zenodo.18064581 (Paper 8)

Smawfield, M. L. (2025). *What Do Precision Tests of General Relativity Actually Measure?*. Preprint (Istanbul). Zenodo. DOI: 10.5281/zenodo.18109760 (Paper 9)

Smawfield, M. L. (2026). *Temporal Equivalence Principle: Suppressed Density Scaling in Globular Cluster Pulsars*. Preprint (Caracas). Zenodo. DOI: 10.5281/zenodo.18165798 (Paper 10)

Smawfield, M. L. (2026). *The Cepheid Bias: Resolving the Hubble Tension*. Preprint (Kingston upon Hull). Zenodo. DOI: 10.5281/zenodo.18209702 (Paper 11)

Smawfield, M. L. (2026). *Temporal Equivalence Principle: A Unified Resolution to the JWST High-Redshift Anomalies*. Preprint (Kos). Zenodo. DOI: 10.5281/zenodo.19000827 (Paper 12)

Smawfield, M. L. (2026). *Temporal Equivalence Principle: Temporal Shear Recovery in Gaia DR3 Wide Binaries*. Preprint (Kilifi). Zenodo. DOI: 10.5281/zenodo.19102061 (Paper 13)

Smawfield, M. L. (2026). *Temporal Equivalence Principle: Lunar Laser Ranging and the Nordtvedt Effect*. Preprint (Lucknow). Zenodo. DOI: 10.5281/zenodo.19446028 (Paper 17)

Smawfield, M. L. (2026). *Temporal Equivalence Principle: A Covariant Alternative to Cosmic Expansion*. Preprint (Athens). Zenodo. DOI: 10.5281/zenodo.20370143 (Paper 26)

Smawfield, M. L. (2026). *Temporal Equivalence Principle: Black Holes and the Temporal Horizon*. Preprint (Bahrain). Zenodo. DOI: 10.5281/zenodo.21677826 (Paper 28)

## Data Availability & Reproducibility

This work follows open-science practices. All results are fully reproducible from the repository’s raw inputs using the documented pipeline. All numerical results, figures, and statistics are generated by deterministic Python scripts processing real mission ephemerides and peer-reviewed, published Doppler-derived anomaly measurements.

### Cross-corpus theory registry (TEP-EFA ↔ manuscript series)

The flyby pipeline fixes a single set of conventions so numerical results agree with the manuscript HTML in `site/components/`. The following table is the authoritative map between this repository and the numbered theory papers under `manuscripts/` (Paper 0 = Jakarta, Paper 6 = UCD, Paper 10 = Caracas COS, Paper 12 = JWST Kos, etc.).

Canonical EFA quantities aligned to the manuscript corpus

| Quantity | EFA implementation | Manuscript anchor(s) |
| --- | --- | --- |
| Matter metric / conformal factor | $A(\phi) = \exp(\beta_A \phi / M_{\rm Pl})$ (reduced Planck mass in GeV) | Paper 0 (Jakarta) axioms; Papers 4–5, 8–9, 12 (notation) |
| Artefact kernel (flyby sector) | Clock-sector excursion: $\Delta v_{\rm TEP} = \beta \times g(\text{geometry})$ with canonical normalization $\Delta\phi/M_{\rm Pl} = \psi_{\rm uns} = M_\oplus/(4\pi M_{\rm Pl}^2 R_\oplus) = 1.39\times 10^{-9}$ (dimensionless $\eta$); the direct shear-force mapping $F_\phi = \beta_{A,{\rm eff}} c^2 \nabla\phi / M_{\rm Pl}$ is suppressed under the amplitude–shear split ($S_\Sigma$ screened; the effect lives in the clock sector) | Paper 0; Paper 4 (Phantom Mass); methodology §3.2 |
| Terrestrial clock-sector radial profile $S_\oplus(r)$ | Parameter-free $\beta$-independent geometric saturation profile with $R_{\rm sol} = R_T(M_\oplus) = [3 M_\oplus / (4\pi\rho_T)]^{1/3} \approx 4{,}146\text{ km}$ ($\rho_T \approx 20\text{ g cm}^{-3}$), normalized to unit unscreened surface excursion $\Delta\phi/M_{\rm Pl} = \psi_{\rm uns} = M_\oplus / (4\pi M_{\rm Pl}^2 R_\oplus) = 1.39\times 10^{-9}$ and evaluated at linear reference response amplitude $\beta_{\rm ref} = 10^{-4}$ in `step_007_tep_model.py`, `step_011_trajectory_integration.py`, and `step_019_3d_field_integration.py` (replacing historical inverse-power $\phi_{\min}(\rho)$ parameterizations excluded on $\beta_A = -1$) | Paper 0 Sec. 2.2 (constraint F1 & amplitude–shear split); Paper 6 ($R_T(M)$ geometric saturation anchor); Section 3.2 |
| PPN $\gamma$ (magnitude checks) | `ppn_gamma_deviation`: report $\|\gamma - 1\| \approx 2\|1 - \sigma\|\beta_A^2 S_\Sigma^{(\odot)}$ ($\equiv 0$ at linear order on canonical $\sigma = 1$); conservative $\sigma = 0$ and isotropic diagnostic ceilings are compared against Cassini | Paper 0 Sec. 7: $\gamma_{\rm PPN} - 1 = -2(1 - \sigma)\beta_A^2 S_\Sigma / (1 + 2\beta_A^2 S_\Sigma) \equiv 0$ on canonical $\sigma = 1$ ($B_{\rm eff} = 0$), with $B_0 = +1$ disformal shift $+4.62\times 10^{-8}$ at $1.6\,R_\odot$; $\sigma = 0$ ($-4.32\times 10^{-8}$) and isotropic DEF comparators archived |
| Screening / UCD radius | $R_{\rm sol} \approx 4146\text{ km}$, $S_\oplus = (R_\oplus - R_{\rm sol})/R_\oplus \approx 0.35$; $\rho_T \approx 20\text{ g cm}^{-3}$ | Paper 6 (UCD); Step 010 / `physics.py` |
| Scalar field equation (sign reference) | Pipeline uses explicit `field_gradient` / TEP screening relaxation outside Earth; trace source uses $\beta_A$, $M_{\rm Pl}$ as in Step 007 comments | Paper 12 Appendix A.1.2: $K(\phi)\Box\phi - V' = -(\beta/M_{\rm Pl})T^{({\rm matter})}$ (Einstein-frame convention; overall sign of $T$ follows chosen action) |

*Residual ambiguities:* Individual papers sometimes use illustrative potentials or linearized $V_{\rm eff}$ without the Einstein-frame factor 2; any updated analytic appendix should match the table above before reusing EFA numerical $\phi_{\rm Earth}$, $\phi_{\rm space}$, or $\Delta\phi$ in secondary calculations.

### Repository & Code

The repository contains a deterministic, version-controlled analysis pipeline with analysis steps for Earth flyby trajectory data. All steps are orchestrated by `scripts/run_all.py` with comprehensive logging.

#### Repository Structure

```
TEP-EFA/
├── data/                          # Raw and processed data
│   ├── raw/                       # Raw DSN tracking, trajectories
│   │   ├── dsn_tracking/           # Deep Space Network archives
│   │   ├── flyby_trajectories/     # JPL Horizons ephemeris data
│   │   └── spice_kernels/        # Navigation SPICE kernels
│   └── processed/                 # Pipeline outputs (JSON/CSV)
├── scripts/
│   ├── steps/                     # Analysis pipeline steps
│   │   ├── step_001_download_spice.py
│   │   ├── step_002_spice_to_json.py
│   │   ├── step_003_archival_data_mining.py
│   │   ├── step_004_jpl_horizons_fetch.py
│   │   ├── step_005_dsn_data_ingestion.py
│   │   ├── step_006_dsn_framework.py
│   │   ├── step_007_tep_model.py
│   │   ├── step_008_fitting.py
│   │   ├── step_009_variance_analysis.py
│   │   ├── step_010_tep_first_principles.py
│   │   ├── step_011_trajectory_integration.py
│   │   ├── step_012_od_filter_simulation.py
│   │   ├── step_013_cross_validation.py
│   │   ├── step_014_sensitivity_analysis.py
│   │   ├── step_015_hierarchical_bayesian.py
│   │   ├── step_016_gnss_validation.py
│   │   ├── step_017_plasma_modulation.py
│   │   ├── step_018_space_weather.py
│   │   ├── step_019_3d_field_integration.py
│   │   ├── step_020_plasma_environment_reconstruction.py
│   │   ├── step_021_mission_specific_od_absorption.py
│   │   ├── step_022_atmospheric_drag_simulation.py
│   │   ├── step_023_thermal_recoil_modeling.py
│   │   ├── step_024_systematic_error_monte_carlo.py
│   │   ├── step_025_corrected_uncertainty.py
│   │   ├── step_026_stable_model_comparison.py
│   │   ├── step_026b_geometry_validation.py
│   │   ├── step_027_claim_consistency_audit.py
│   │   ├── step_028_dsn_processing.py
│   │   ├── step_029_read_trk234.py
│   │   ├── step_030_juno_reanalysis.py
│   │   ├── step_031_pds_search.py
│   │   ├── step_032_tep_suppression.py
│   │   ├── step_033_iri_trajectory_profile.py
│   │   ├── step_034_covariant_holonomy.py
│   │   ├── step_035_cross_corpus_export.py
│   │   ├── step_036_final_report.py
│   │   ├── step_037_visualizations.py
│   │   ├── step_038_extract_3d_vectors.py
│   │   ├── step_039_flyby_prediction_table.py
│   │   ├── step_039b_juno_falsification_pathway.py
│   │   ├── step_040_cosmographic_shear.py
│   │   ├── step_040b_widened_w_scan.py
│   │   ├── step_041_envelope_heuristic_sensitivity.py
│   │   ├── step_042_time_resolved_cosmography.py
│   │   ├── step_043_clock_sector_od.py
│   │   ├── step_044_lense_thirring.py
│   │   ├── step_045_eccentric_orbit_bound.py
│   │   ├── step_046_two_way_cancellation.py
│   │   └── step_anderson_audit.py
│   ├── utils/                     # Utility functions
│   └── build_markdown.js          # Manuscript builder
├── site/
│   └── components/                # Manuscript HTML sections
├── config/                        # Pipeline configuration
│   └── pipeline_config.json
├── logs/                          # Per-step execution logs
├── requirements.txt               # Python dependencies
├── README.md                      # Documentation
└── LICENSE                        # CC-BY-4.0
```

### Data Provenance

| Data Source | Provider | Access Method | Size | Location |
| --- | --- | --- | --- | --- |
| JPL Horizons Ephemeris | NASA/JPL | Astroquery API | ~2 MB | `data/raw/flyby_trajectories/` |
| DSN Doppler Archives | NASA DSN | Literature values | ~500 KB | Anderson et al. (2008) |
| Flyby Anomaly Catalog | Peer-reviewed literature | Manual compilation | ~50 KB | `results/step003_archival_flyby_catalog.json` |
| SPICE Kernels | NASA NAIF | Auto-downloaded | ~100 MB | `data/raw/spice_kernels/` |

### Pipeline Architecture

The analysis pipeline comprises 49 numbered deterministic steps (`step_001`–`step_046`, including `026b`, `039b`, and `040b`) plus the primary-source audit script `step_anderson_audit.py` (50 scripts total), organized into logical groups. Each step is a standalone Python script in `scripts/steps/` that produces JSON outputs and detailed logs in `logs/step_*.log`.

#### Complete Step Inventory & Runtime

| Group | Step | Script | Description | Runtime |
| --- | --- | --- | --- | --- |
| Phase 1: Data Acquisition & Preparation (001-006) |  |  |  |  |
| Data | 001 | `step_001_download_spice.py` | SPICE kernel download (NAIF archive) | ~30s |
| Data | 002 | `step_002_spice_to_json.py` | SPICE to JSON conversion | ~1s |
| Data | 003 | `step_003_archival_data_mining.py` | Archival flyby catalog compilation | ~2s |
| Data | 004 | `step_004_jpl_horizons_fetch.py` | JPL Horizons ephemeris data fetch | ~5s |
| Data | 005 | `step_005_dsn_data_ingestion.py` | DSN tracking data ingestion | ~1s |
| Data | 006 | `step_006_dsn_framework.py` | DSN raw data acquisition framework | ~1s |
| Phase 2: Core Physics & Geometry Modulation Analysis (007-010) |  |  |  |  |
| Core | 007 | `step_007_tep_model.py` | TEP Temporal Topology model with screening | ~1s |
| Core | 008 | `step_008_fitting.py` | β parameter fitting with PPN validation | ~1s |
| Core | 009 | `step_009_variance_analysis.py` | Deterministic geometry modulation analysis (formal variance partitioning deferred to n ≥ 10) | ~2s |
| Core | 010 | `step_010_tep_first_principles.py` | UCD saturation derivation | ~10s |
| Phase 3: Trajectory & Observational Pipeline (011-012) |  |  |  |  |
| Traj | 011 | `step_011_trajectory_integration.py` | Numerical trajectory integration | ~5s |
| OD | 012 | `step_012_od_filter_simulation.py` | Synthetic OD diagnostic: noise-only control, perigee state bias vs TEP truth, station/two-way sensitivity (not $F_{\rm OD}$) | ~10s |
| Phase 4: Validation & Robustness (013-016) |  |  |  |  |
| Valid | 013 | `step_013_cross_validation.py` | Cross-validation analysis | ~5s |
| Valid | 014 | `step_014_sensitivity_analysis.py` | Parameter sensitivity analysis | ~2s |
| Valid | 015 | `step_015_hierarchical_bayesian.py` | Hierarchical Bayesian model | ~30s |
| Valid | 016 | `step_016_gnss_validation.py` | GNSS atomic clock validation | ~1s |
| Phase 5: Extended Physics (017-019) |  |  |  |  |
| Phys | 017 | `step_017_plasma_modulation.py` | Plasma-dependent gradient modulation | ~2s |
| Phys | 018 | `step_018_space_weather.py` | Space weather correlation analysis | ~1s |
| Phys | 019 | `step_019_3d_field_integration.py` | 3D integrator diagnostic (idealized analytic hypoflyby; see JSON metadata) | ~1s |
| Phase 6: Plasma & Environmental (020-023) |  |  |  |  |
| Plasma | 020 | `step_020_plasma_environment_reconstruction.py` | Plasma environment reconstruction | ~3s |
| OD | 021 | `step_021_mission_specific_od_absorption.py` | Mission-specific OD absorption | ~1s |
| Env | 022 | `step_022_atmospheric_drag_simulation.py` | Atmospheric drag simulation | ~1s |
| Env | 023 | `step_023_thermal_recoil_modeling.py` | Thermal recoil modeling | ~1s |
| Phase 7: Statistical Analysis (024-026b) |  |  |  |  |
| Stat | 024 | `step_024_systematic_error_monte_carlo.py` | Systematic error Monte Carlo analysis | ~5s |
| Stat | 025 | `step_025_corrected_uncertainty.py` | Corrected uncertainty analysis | ~1s |
| Stat | 026 | `step_026_stable_model_comparison.py` | Stable model comparison | ~2s |
| Stat | 026b | `step_026b_geometry_validation.py` | Separate-arc asymptote, coefficient-constraint, and spacecraft-holdout validation | ~2s |
| Phase 8: Advanced Topics (027-028) |  |  |  |  |
| Audit | 027 | `step_027_claim_consistency_audit.py` | Claim consistency audit | ~1s |
| DSN | 028 | `step_028_dsn_processing.py` | DSN processing framework | ~1s |
| Phase 9: DSN Reanalysis (029-032) |  |  |  |  |
| DSN | 029 | `step_029_read_trk234.py` | Read TRK-2-34 data format | ~1s |
| DSN | 030 | `step_030_juno_reanalysis.py` | Juno 2013: archive ingest, pairwise-Doppler residual proxy (& optional Horizons range/velocity batch; not MONTE/ODP OD) | ~5s |
| DSN | 031 | `step_031_pds_search.py` | NASA PDS archive search | ~2s |
| DSN | 032 | `step_032_tep_suppression.py` | TEP suppression analysis | ~1s |
| Phase 10: Advanced Analysis (033-035) |  |  |  |  |
| IRI | 033 | `step_033_iri_trajectory_profile.py` | Continuous IRI trajectory profiles | ~5s |
| Holo | 034 | `step_034_covariant_holonomy.py` | Covariant temporal shear impulse | ~1s |
| Export | 035 | `step_035_cross_corpus_export.py` | Cross-corpus parameter export | ~1s |
| Phase 11: Reporting & Extended Validation (036–046 + audit) |  |  |  |  |
| Report | 036 | `step_036_final_report.py` | Final report generation | ~1s |
| Fig | 037 | `step_037_visualizations.py` | Publication-quality figure generation | ~3s |
| Vec | 038 | `step_038_extract_3d_vectors.py` | Extract 3D state vectors from JPL Horizons | ~2s |
| Pred | 039 | `step_039_flyby_prediction_table.py` | Flyby prediction table with uncertainty-aware classification | ~1s |
| Pred | 039b | `step_039b_juno_falsification_pathway.py` | Juno falsification pathway and prediction-uncertainty power analysis | ~1s |
| Cosmo | 040 | `step_040_cosmographic_shear.py` | Cosmographic temporal shear modulation test | ~1s |
| Cosmo | 040b | `step_040b_widened_w_scan.py` | Widened interior cosmographic weight scan with grid-rescanning permutation null | ~1s |
| Env | 041 | `step_041_envelope_heuristic_sensitivity.py` | Geometry envelope heuristic sensitivity | ~1s |
| Cosmo | 042 | `step_042_time_resolved_cosmography.py` | Time-resolved cosmography (after Horizons + optional Juno DSN sidecar) | ~2s |
| Analysis | 043 | `step_043_clock_sector_od.py` | Clock-sector forward model: proper-time excursion and reconstructed apparent velocity on clock-carrying links | ~1s |
| Analysis | 044 | `step_044_lense_thirring.py` | Lense–Thirring frame-dragging bound check on the flyby trajectories (auxiliary; not in CORE_STEPS) | ~2s |
| Analysis | 045 | `step_045_eccentric_orbit_bound.py` | Eccentric-orbit clock bound on $\Lambda_{\rm TEP}$ from Galileo eccentric-orbit redshift measurements | ~1s |
| Analysis | 046 | `step_046_two_way_cancellation.py` | Coherent two-way link cancellation verification across the flyby catalogue | ~1s |
| Audit | — | `step_anderson_audit.py` | Primary-source catalogue cross-check against Anderson et al. tabulations (auxiliary; not in CORE_STEPS) | <1s |

#### Total Runtime Summary

| Component | Steps | Runtime |
| --- | --- | --- |
| Data Acquisition (001-006) | 6 | ~40s |
| Core Physics & Variance (007-010) | 4 | ~14s |
| Trajectory & Observational (011-012) | 2 | ~8s |
| Validation & Robustness (013-016) | 4 | ~38s |
| Extended Physics (017-019) | 3 | ~4s |
| Plasma & Environmental (020-023) | 4 | ~6s |
| Statistical Analysis (024-026b) | 4 | ~10s |
| Advanced Topics (027-028) | 2 | ~2s |
| DSN Reanalysis (029-032) | 4 | ~9s |
| Advanced Analysis (033-035) | 3 | ~7s |
| Reporting, Primary-Source Audit & Extended Validation (036–046 + `step_anderson_audit.py`) | 14 | ~17s |
| Total | 50 | ~2 min |

### Reproduction Instructions

#### Quick Start (Full Reproduction)

```
# 1. Clone repository
git clone https://github.com/matthewsmawfield/TEP-EFA.git
cd TEP-EFA

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run full pipeline (generates all results & figures)
python scripts/run_all.py

# 4. Results are located in:
#    - results/          (JSON data products and figures)
#    - logs/             (Detailed execution logs)
#    - site/dist/        (Built static site)
```

#### System Requirements

| Component | Minimum | Recommended | Tested On |
| --- | --- | --- | --- |
| CPU | 2 cores | 4+ cores | Apple M4 Pro (14-core) |
| RAM | 4 GB | 8 GB | 24 GB (M4 Pro) |
| Storage | 500 MB | 1 GB | NVMe SSD |
| Runtime | ~2 min | ~1 min | ~40s (M4 Pro) |

#### Key Analysis Outputs

- `results/step003_archival_flyby_catalog.json` — Literature flyby catalog with provenance

- `results/step007_tep_predictions.json` — TEP model predictions for all modeled flybys

- `results/step008_fitting_results.json` — β fitting results with PPN validation

- `results/step027_claim_consistency_audit.json` — Machine-readable manuscript/pipeline claim audit, including evidence-frame pass/fail status

- `results/step036_final_report.json` — Comprehensive results with Temporal Topology screening

- `results/step039_flyby_prediction_table.json` — Per-flyby raw pooled-β classification (post-OD columns withheld until Step 021 supplies $F_{\rm OD}$)

- `results/step039b_juno_falsification_bounds.json` — Juno falsification thresholds and prediction-uncertainty power analysis

- `results/step026b_geometry_validation.json` records separate-arc asymptotes, coefficient constraints and spacecraft holdouts from `step_026b_geometry_validation.py`.

- `results/step040b_widened_w_scan.json` — Widened cosmographic scan interior optimum and grid-rescanning permutation calibration

- `results/step_045_eccentric_orbit_bound.json` — Galileo eccentric-orbit redshift bound on the clock-sector normalization

- `results/step046_two_way_cancellation.json` — Coherent two-way link cancellation verification

- `results/step032_tep_suppression_analysis.json` — Legacy empirical suppression diagnostic; superseded by Step 039 for manuscript inference

- `results/step037_figure1_altitude_anomaly.png` — Altitude vs anomaly correlation (embedded as Figure 1 in Section 4)

- `results/step037_figure2_beta_comparison.png` — Fitted β comparison by spacecraft (embedded as Figure 2 in Section 4)

- `results/step037_figure3_ppn_constraints.png` — PPN constraint analysis (embedded as Figure 3 in Section 4)

- `results/step037_figure4_screening_profile.png` — Temporal Topology profile (embedded as Figure 4 in Section 4)

#### Log Files

Each step produces detailed logs:

- `logs/pipeline.log` — Master pipeline execution log

- `logs/step_*.log` — Individual step logs

### Software Dependencies

| Package | Version | Purpose |
| --- | --- | --- |
| Python | 3.10+ | Language runtime |
| NumPy | 1.24+ | Numerical computing |
| SciPy | 1.10+ | Statistical functions |
| Matplotlib | 3.7+ | Visualization |
| Astroquery | 0.4.6+ | JPL Horizons interface |
| spiceypy | 5.1+ | SPICE kernel handling |
| PyIRI | (package current) | Ionospheric electron density for Step 033 trajectory profiles |
| pytest | 7+ | Smoke tests (`pytest` from repository root) |

All dependencies are specified in `requirements.txt`.

### Validation & Testing

The pipeline includes comprehensive validation:

- Bootstrap Resampling: n=10,000 iterations for uncertainty quantification

- Leave-One-Out Cross-Validation: Tests robustness against single-flyby exclusion

- Heterogeneity Assessment: Cochran's Q and I² statistics for model scatter

- GNSS clock correlation: The GNSS atomic clock correlation analysis provides a cross-consistency check with the GNSS/UCD terrestrial calibration on the transition radius ($R_{\rm sol} \approx 4146$ km). This shared-input dependency is disclosed explicitly to avoid circular claims of independent validation.

- Claim-consistency audit: Step 027 machine-checks manuscript claims against pipeline outputs, including model-comparison values, Table 3 fitted parameters, variance decomposition, Cassini exclusion status, Step 039 Juno classification, and evidence framing. The audit fails if the manuscript reverses the TEP-vs-Null comparison, omits the random-effects uncertainty, or promotes Juno from a deterministic warning case to an uncertainty-aware falsification.

- Uncertainty discipline: Formal inverse-variance summaries, random-effects scatter, the fractional-floor model comparison, and published-uncertainty plus constant-floor stress tests are reported as separate layers rather than blended into a single headline number.

- Automated smoke tests: `pytest` (see `tests/` and `pytest.ini`) checks repository layout and step logger conventions.

### Reproducibility Checklist

To verify successful reproduction:

- All configured pipeline steps complete with "SUCCESS" status

- Primary JSON products are present in `results/`

- Figure files are present in `results/` (PNG)

- The four informative individual amplitudes span 0.00561 to 0.05833. The pooled amplitude is 0.00780.

- Key result: $S_\oplus \approx 0.35$ terrestrial clock-amplitude shell fraction ($R_{\rm sol} \approx 4146$ km)

- Key result: Paper 0's canonical $\sigma=1$ reciprocal closure gives linear $\gamma_{\rm PPN}-1 \equiv 0$ at $B_{\rm eff}=0$; the $B_0=+1$ disformal shift is $+4.62\times 10^{-8}$ at $1.6\,R_\odot$, $498\times$ below the Cassini bound $2.3 \times 10^{-5}$, while the historical $\sigma=0$ lapse-only diagnostic comparator is $|{-4.32}\times 10^{-8}|$

- Key result: $I^2 \approx 99.64\%$ heterogeneity across the six fitted amplitudes

- Key result: Altitude-anomaly correlation $\rho$ = -0.65 ($p = 0.06$, $n$ = 9); the TEP envelope predicts near-zero for high-altitude null trajectories and large for low-altitude high-asymmetry encounters, which is the relevant test

- Rosetta 2007 and 2009 agree with the pooled raw prediction at the detection threshold. Juno remains the deterministic fixed-amplitude warning case ($3.02\sigma$ observation-only against $0.0 \pm 1.0$ mm/s; 0 uncertainty-aware raw-tension cases at $2.80\sigma$ with Birge-scaled mean uncertainty). Three flybys lack public anomaly values.

### Data Availability Statement

Spacecraft trajectories are available through the NASA JPL Horizons ephemeris service. Literature anomaly values are from Anderson et al. (2008) and companion publications. Analysis code and processed data products are available at https://github.com/matthewsmawfield/TEP-EFA with archived DOI at 10.5281/zenodo.19454862.

Raw DSN tracking products may be obtained from the NASA Deep Space Network and the Planetary Data System following institutional access procedures; per-mission pointers appear under `data/raw/dsn_tracking/<mission>/DOWNLOAD_INSTRUCTIONS.txt`. The present manuscript release does not bundle perigee-matched Level-1 TRK archives: Steps 005–006 and 028–031 implement ingest and audit only, and Step 030 remains inconclusive until such products are added. Headline flyby inference uses literature $\Delta v$ and JPL Horizons trajectories (Steps 007–026, 039).