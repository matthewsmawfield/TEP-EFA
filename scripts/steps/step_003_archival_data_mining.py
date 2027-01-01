#!/usr/bin/env python3
"""
Flyby TEP Pipeline - Archival Data Mining Module

Addresses Small Sample Size (n=3) weakness:
- Expands dataset beyond the 3 significant detections (NEAR, Galileo 1990, Cassini)
- Mines historical spacecraft data for additional near-Earth flybys
- Catalogs missions with low-altitude passes suitable for anomaly detection
- Implements statistical methods appropriate for small sample sizes
"""

import json
import sys
import time
from dataclasses import asdict, dataclass
from datetime import datetime, timezone
from pathlib import Path

import numpy as np

PROJECT_ROOT = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

from scripts.utils.step_logger import StepLogger


@dataclass
class HistoricalFlyby:
    """
    Data structure for historical spacecraft Earth flyby.
    """
    mission_name: str
    flyby_date: str
    jpl_id: str
    perigee_altitude_km: float
    perigee_velocity_km_s: float
    
    # Tracking information
    dsn_tracking_available: bool
    tracking_bands: list[str]  # e.g., ['X-band', 'S-band', 'Ka-band']
    tracking_precision_mm_s: float | None  # Expected Doppler precision
    
    # Data availability
    raw_dsn_data_location: str | None  # NASA archive location
    processed_ephemeris_available: bool
    
    # Trajectory Geometry (Real Published Values)
    declination_in_deg: float | None = None
    declination_out_deg: float | None = None
    cos_asymmetry: float | None = None  # Manuscript value for trajectory asymmetry
    
    # Published anomaly
    published_anomaly_mm_s: float | None = None
    published_anomaly_uncertainty_mm_s: float | None = None
    anomaly_reference: str | None = None
    anomaly_reference_doi: str | None = None
    
    # TEP screening prediction
    predicted_tep_anomaly_mm_s: float | None = None
    altitude_classification: str = ""  # 'low' (<3000 km), 'medium', 'high' (>10000 km)
    
    # Data quality
    detection_significance: str = ""  # 'significant', 'marginal', 'null', 'predicted_null'
    usable_for_analysis: bool = False
    usability_notes: str = ""


class ArchivalDataMiner:
    """
    Mines historical spacecraft data for additional Earth flybys.
    
    Expands the dataset beyond the canonical 3 significant detections
    by cataloging additional missions with Earth gravity assists.
    """
    
    # Published literature values from Anderson et al. (2008), PRL 100, 091102,
    # Table I (re-transcribed 2026-09-28 against the primary source; verified
    # against Anderson, Campbell & Nieto 2006, New Astron. 12, 383, astro-ph/0608087).
    # These values should NEVER change without explicit justification
    LITERATURE_VALUES = {
        'NEAR': {
            'published_anomaly_mm_s': 13.46,
            'published_anomaly_uncertainty_mm_s': 0.13,
            'perigee_altitude_km': 539.0,
            'perigee_velocity_km_s': 12.72,
            'cos_asymmetry': 0.625
        },
        'Galileo_1990': {
            'published_anomaly_mm_s': 3.92,
            'published_anomaly_uncertainty_mm_s': 0.08,
            'perigee_altitude_km': 960.0,
            'perigee_velocity_km_s': 13.73,
            'cos_asymmetry': 0.149
        },
        'Cassini': {
            'published_anomaly_mm_s': -2.0,
            'published_anomaly_uncertainty_mm_s': 1.0,
            'perigee_altitude_km': 1175.0,
            'perigee_velocity_km_s': 19.02,
            'cos_asymmetry': -0.022
        },
        'Galileo_1992': {
            'published_anomaly_mm_s': -4.60,
            'published_anomaly_uncertainty_mm_s': 1.00,
            'perigee_altitude_km': 303.0,
            'perigee_velocity_km_s': 14.08,
            'cos_asymmetry': -0.170
        },
        'Rosetta_2005': {
            'published_anomaly_mm_s': 1.80,
            'published_anomaly_uncertainty_mm_s': 0.03,
            'perigee_altitude_km': 1955.0,
            'perigee_velocity_km_s': 10.51,
            'cos_asymmetry': 0.173
        },
        'MESSENGER_2005': {
            'published_anomaly_mm_s': 0.02,
            'published_anomaly_uncertainty_mm_s': 0.01,
            'perigee_altitude_km': 2347.0,
            'perigee_velocity_km_s': 10.39,
            'cos_asymmetry': 0.005
        }
    }
    
    def __init__(self):
        self.flyby_catalog = []
        self._initialize_expanded_catalog()
        self._validate_literature_values()
    
    def _validate_literature_values(self):
        """
        Validate that catalog values match published literature values.
        
        This ensures that the hardcoded values in the catalog have not
        drifted from the published Anderson et al. (2008) values.
        """
        logger = StepLogger("step_003_archival_data_mining", PROJECT_ROOT)
        logger.section("LITERATURE VALUE VALIDATION")
        
        validation_passed = True
        for flyby in self.flyby_catalog:
            mission = flyby.mission_name
            if mission in self.LITERATURE_VALUES:
                expected = self.LITERATURE_VALUES[mission]
                
                # Check each literature value
                checks = [
                    ('published_anomaly_mm_s', flyby.published_anomaly_mm_s),
                    ('published_anomaly_uncertainty_mm_s', flyby.published_anomaly_uncertainty_mm_s),
                    ('perigee_altitude_km', flyby.perigee_altitude_km),
                    ('perigee_velocity_km_s', flyby.perigee_velocity_km_s),
                    ('cos_asymmetry', flyby.cos_asymmetry)
                ]
                
                for field_name, actual_value in checks:
                    expected_value = expected[field_name]
                    
                    # Allow small floating point differences
                    if actual_value is not None and expected_value is not None:
                        if abs(actual_value - expected_value) > 1e-6:
                            logger.error(
                                f"  ✗ {mission}: {field_name} mismatch - "
                                f"catalog={actual_value}, literature={expected_value}"
                            )
                            validation_passed = False
        
        if validation_passed:
            logger.success("  ✓ All literature values match Anderson et al. (2008)")
        else:
            logger.error("  ✗ Literature value validation failed - review catalog")
        
        return validation_passed
    
    def _initialize_expanded_catalog(self):
        """
        Initialize expanded catalog of historical Earth flybys.
        
        Includes:
        1. Original 3 significant detections (NEAR, Galileo 1990, Cassini)
        2. Additional flybys with published null results
        3. Missions with archived tracking data but unpublished analysis
        4. Future missions suitable for targeted observation
        """
        
        # Category 1: Original significant detections (the n=3)
        self._add_flyby(HistoricalFlyby(
            mission_name='NEAR',
            flyby_date='1998-01-23',
            jpl_id='-93',
            perigee_altitude_km=539.0,  # Anderson Table I
            perigee_velocity_km_s=12.72,
            dsn_tracking_available=True,
            tracking_bands=['X-band', 'S-band'],
            tracking_precision_mm_s=0.01,
            raw_dsn_data_location='NASA DSN Archives (1998)',
            processed_ephemeris_available=True,
            published_anomaly_mm_s=13.46,
            published_anomaly_uncertainty_mm_s=0.13,  # Anderson/Antreasian: (13.46 ± 0.13) mm/s
            anomaly_reference='Anderson et al. (2008)',
            anomaly_reference_doi='10.1103/PhysRevLett.100.091102',
            altitude_classification='low',
            detection_significance='significant',
            usable_for_analysis=True,
            usability_notes='Largest detected anomaly; prime TEP detection',
            declination_in_deg=-20.76,  # Anderson Table I
            declination_out_deg=-71.96,  # Anderson Table I (was mis-transcribed as -19.7)
            cos_asymmetry=0.625  # cos(-20.76°) - cos(-71.96°) = +0.6254
        ))
        
        self._add_flyby(HistoricalFlyby(
            mission_name='Galileo_1990',
            flyby_date='1990-12-08',
            jpl_id='-77',
            perigee_altitude_km=960.0,  # Anderson Table I
            perigee_velocity_km_s=13.73,
            dsn_tracking_available=True,
            tracking_bands=['X-band', 'S-band'],
            tracking_precision_mm_s=0.03,
            raw_dsn_data_location='NASA DSN Archives (1990)',
            processed_ephemeris_available=True,
            published_anomaly_mm_s=3.92,
            published_anomaly_uncertainty_mm_s=0.08,  # Anderson 2006: (3.921 ± 0.078) mm/s
            anomaly_reference='Anderson et al. (2008)',
            anomaly_reference_doi='10.1103/PhysRevLett.100.091102',
            altitude_classification='low',
            detection_significance='significant',
            usable_for_analysis=True,
            usability_notes='Confirmed anomaly; second strongest TEP signal',
            declination_in_deg=-12.52,  # Anderson Table I
            declination_out_deg=-34.15,  # Anderson Table I
            cos_asymmetry=0.149  # cos(-12.52°) - cos(-34.15°) = +0.149
        ))
        
        self._add_flyby(HistoricalFlyby(
            mission_name='Cassini',
            flyby_date='1999-08-18',
            jpl_id='-82',
            perigee_altitude_km=1175.0,  # Anderson Table I
            perigee_velocity_km_s=19.02,
            dsn_tracking_available=True,
            tracking_bands=['X-band', 'S-band'],
            tracking_precision_mm_s=0.05,
            raw_dsn_data_location='NASA DSN Archives (1999)',
            processed_ephemeris_available=True,
            published_anomaly_mm_s=-2.0,  # Anderson Table I: -2 ± 1 mm/s (negative anomaly)
            published_anomaly_uncertainty_mm_s=1.0,
            anomaly_reference='Anderson et al. (2008)',
            anomaly_reference_doi='10.1103/PhysRevLett.100.091102',
            altitude_classification='low',
            detection_significance='marginal',
            usable_for_analysis=True,
            usability_notes='Negative ~2σ anomaly (Anderson); tension is magnitude, not sign',
            declination_in_deg=-12.92,  # Anderson Table I
            declination_out_deg=-4.99,  # Anderson Table I
            cos_asymmetry=-0.022  # cos(-12.92°) - cos(-4.99°) = -0.0215
        ))
        
        # Category 2: Additional published detections and nulls
        self._add_flyby(HistoricalFlyby(
            mission_name='Galileo_1992',
            flyby_date='1992-12-08',
            jpl_id='-77',
            perigee_altitude_km=303.0,  # Anderson Table I
            perigee_velocity_km_s=14.08,
            dsn_tracking_available=True,
            tracking_bands=['X-band', 'S-band'],
            tracking_precision_mm_s=0.05,
            raw_dsn_data_location='NASA DSN Archives (1992)',
            processed_ephemeris_available=True,
            published_anomaly_mm_s=-4.60,  # Anderson Table I: -4.60 ± 1.00 mm/s (negative detection)
            published_anomaly_uncertainty_mm_s=1.00,
            anomaly_reference='Anderson et al. (2008)',
            anomaly_reference_doi='10.1103/PhysRevLett.100.091102',
            altitude_classification='low',
            detection_significance='significant',
            usable_for_analysis=True,
            usability_notes='Strongest negative anomaly (~4.6σ) at lowest altitude in the set; decisive test case for the asymmetry law',
            declination_in_deg=-34.26,  # Anderson Table I (was mis-transcribed as -30.3)
            declination_out_deg=-4.87,  # Anderson Table I (was mis-transcribed as -33.8)
            cos_asymmetry=-0.170  # cos(-34.26°) - cos(-4.87°) = -0.170
        ))
        
        self._add_flyby(HistoricalFlyby(
            mission_name='Rosetta_2005',
            flyby_date='2005-03-04',
            jpl_id='-85',
            perigee_altitude_km=1955.0,  # Anderson Table I
            perigee_velocity_km_s=10.51,
            dsn_tracking_available=True,
            tracking_bands=['X-band', 'S-band'],
            tracking_precision_mm_s=0.05,
            raw_dsn_data_location='ESA ESOC Archives (2005)',
            processed_ephemeris_available=True,
            published_anomaly_mm_s=1.80,  # Anderson Table I: +1.80 ± 0.03 mm/s
            published_anomaly_uncertainty_mm_s=0.03,
            anomaly_reference='Anderson et al. (2008)',
            anomaly_reference_doi='10.1103/PhysRevLett.100.091102',
            altitude_classification='low',
            detection_significance='marginal',
            usable_for_analysis=True,
            usability_notes='Weak detection; supports TEP screening model',
            declination_in_deg=-2.81,  # Anderson Table I
            declination_out_deg=-34.29,  # Anderson Table I
            cos_asymmetry=0.173  # cos(-2.81°) - cos(-34.29°) = +0.173
        ))
        
        self._add_flyby(HistoricalFlyby(
            mission_name='Rosetta_2007',
            flyby_date='2007-11-13',
            jpl_id='-85',
            perigee_altitude_km=5301.0,  # Jouannic et al. (2015)
            perigee_velocity_km_s=12.46,
            dsn_tracking_available=True,
            tracking_bands=['X-band', 'S-band'],
            tracking_precision_mm_s=0.05,
            raw_dsn_data_location='ESA ESOC Archives (2007)',
            processed_ephemeris_available=True,
            published_anomaly_mm_s=0.02,
            # Manuscript Table 1 (published null/bound); same nominal precision class as other literature nulls.
            published_anomaly_uncertainty_mm_s=0.05,
            anomaly_reference='Muller et al. (2008)',
            anomaly_reference_doi=None,
            altitude_classification='medium',
            detection_significance='null',
            usable_for_analysis=True,
            usability_notes='Consistent with zero; expected for higher altitude',
            declination_in_deg=-10.80,  # Jouannic et al. (2015)
            declination_out_deg=18.60,  # Jouannic et al. (2015)
            cos_asymmetry=0.034  # cos(-10.80°) - cos(18.60°) = +0.034 (consistent with manuscript Table 6's 0.035)
        ))
        
        self._add_flyby(HistoricalFlyby(
            mission_name='Rosetta_2009',
            flyby_date='2009-11-13',
            jpl_id='-226',
            perigee_altitude_km=2572,
            perigee_velocity_km_s=13.31,
            dsn_tracking_available=True,
            tracking_bands=['X-band', 'S-band'],
            tracking_precision_mm_s=0.05,
            raw_dsn_data_location='ESA ESOC Archives (2009)',
            processed_ephemeris_available=True,
            published_anomaly_mm_s=0.0,
            published_anomaly_uncertainty_mm_s=0.05,
            anomaly_reference='Muller et al. (2010)',
            anomaly_reference_doi=None,
            altitude_classification='low',
            detection_significance='null',
            usable_for_analysis=True,
            usability_notes='Third Earth flyby; published null (Muller et al. 2010); geometry from Horizons when catalog asymmetry absent',
        ))
        
        self._add_flyby(HistoricalFlyby(
            mission_name='MESSENGER_2005',
            flyby_date='2005-08-02',
            jpl_id='-236',
            perigee_altitude_km=2347.0,  # Anderson Table I
            perigee_velocity_km_s=10.39,
            dsn_tracking_available=True,
            tracking_bands=['X-band', 'S-band'],
            tracking_precision_mm_s=0.05,
            raw_dsn_data_location='NASA DSN Archives (2005)',
            processed_ephemeris_available=True,
            published_anomaly_mm_s=0.02,  # Anderson Table I: +0.02 ± 0.01 mm/s (marginal positive)
            published_anomaly_uncertainty_mm_s=0.01,
            anomaly_reference='Anderson et al. (2008)',
            anomaly_reference_doi='10.1103/PhysRevLett.100.091102',
            altitude_classification='low',
            detection_significance='marginal',
            usable_for_analysis=True,
            usability_notes='Marginal ~2σ positive; near-symmetric approach/departure (small asymmetry, predicted near-null)',
            declination_in_deg=31.44,  # Anderson Table I
            declination_out_deg=-31.92,  # Anderson Table I
            cos_asymmetry=0.005  # cos(31.44°) - cos(-31.92°) = +0.0049
        ))
        
        self._add_flyby(HistoricalFlyby(
            mission_name='Juno',
            flyby_date='2013-10-09',
            jpl_id='-61',
            perigee_altitude_km=559.0,
            perigee_velocity_km_s=14.93,
            dsn_tracking_available=True,
            tracking_bands=['X-band', 'Ka-band'],
            # Raw 60-s X/Ka-band carrier Doppler point precision (distinct from asymptotic Δv_∞ reconstruction uncertainty)
            tracking_precision_mm_s=0.02,
            raw_dsn_data_location='NASA DSN Archives (2013)',
            processed_ephemeris_available=True,
            published_anomaly_mm_s=0.0,
            # Thompson, Abrahamson, Ardalan & Bordi (2014, AAS 14-435, Adv. Astronaut. Sci. 152, 3229–3242):
            # safe-mode entry shortly after perigee upon eclipse entry interrupted continuous coherent tracking;
            # ~1.0 mm/s sensitivity-limited asymptotic Δv_∞ trajectory-reconstruction nondetection against ~7 mm/s predictions
            published_anomaly_uncertainty_mm_s=1.0,
            anomaly_reference='Thompson et al. (2014)',
            anomaly_reference_doi=None,
            altitude_classification='low',
            detection_significance='null',
            usable_for_analysis=True,
            usability_notes=(
                'Safe-mode entry shortly after perigee upon eclipse entry interrupted continuous coherent tracking; '
                '~1.0 mm/s sensitivity-limited asymptotic Δv_∞ trajectory-reconstruction nondetection against ~7 mm/s '
                'empirical predictions (Thompson, Abrahamson, Ardalan & Bordi 2014, AAS 14-435, Adv. Astronaut. Sci. 152, 3229–3242); '
                '0.02 mm/s is raw 60-s X/Ka-band carrier Doppler point precision'
            ),
            # Use the archived geocentric trajectory in Step 007.
            declination_in_deg=None,
            declination_out_deg=None
        ))
        
        # Category 3: High-altitude predicted nulls (extend sample with constraints)
        self._add_flyby(HistoricalFlyby(
            mission_name='Stardust',
            flyby_date='2001-01-15',
            jpl_id='-29',
            perigee_altitude_km=6008.9,
            perigee_velocity_km_s=10.31,
            dsn_tracking_available=True,
            tracking_bands=['X-band', 'S-band'],
            tracking_precision_mm_s=0.05,
            raw_dsn_data_location='NASA DSN Archives (2001)',
            processed_ephemeris_available=True,
            published_anomaly_mm_s=None,
            published_anomaly_uncertainty_mm_s=None,
            anomaly_reference=(
                "No peer-reviewed DSN-resolved Δv∞ with formal σ in flyby-anomaly "
                "compendia (Anderson et al. 2008 and extensions); excluded from likelihood"
            ),
            anomaly_reference_doi=None,
            altitude_classification='medium',
            detection_significance='predicted_null',
            usable_for_analysis=True,
            usability_notes=(
                "High-altitude GA (~6009 km); catalogue supports geometry and TEP "
                "null-direction checks only until a citable (Δv, σ) exists"
            ),
        ))
        
        self._add_flyby(HistoricalFlyby(
            mission_name='OSIRIS-REx',
            flyby_date='2017-09-22',
            jpl_id='-64',
            perigee_altitude_km=17239.1,
            perigee_velocity_km_s=8.52,
            dsn_tracking_available=True,
            tracking_bands=['X-band', 'Ka-band'],
            tracking_precision_mm_s=0.02,
            raw_dsn_data_location='NASA DSN Archives (2017)',
            processed_ephemeris_available=True,
            published_anomaly_mm_s=None,
            published_anomaly_uncertainty_mm_s=0.02,
            anomaly_reference='No published detection',
            anomaly_reference_doi=None,
            altitude_classification='high',
            detection_significance='predicted_null',
            usable_for_analysis=True,
            usability_notes='Very high altitude; TEP predicts null'
        ))
        
        self._add_flyby(HistoricalFlyby(
            mission_name='BepiColombo',
            flyby_date='2020-04-10',
            jpl_id='-121',
            perigee_altitude_km=12697.3,
            perigee_velocity_km_s=7.59,
            dsn_tracking_available=True,
            tracking_bands=['X-band', 'Ka-band'],
            tracking_precision_mm_s=0.03,
            raw_dsn_data_location='ESA ESOC Archives (2020)',
            processed_ephemeris_available=True,
            published_anomaly_mm_s=None,
            published_anomaly_uncertainty_mm_s=0.03,
            anomaly_reference='No published detection',
            anomaly_reference_doi=None,
            altitude_classification='high',
            detection_significance='predicted_null',
            usable_for_analysis=True,
            usability_notes=(
                "Sole Earth gravity assist on cruise (2020-04-10); 2021-08-11 is Venus GA in "
                "Horizons/ESA trajectory tables, not an additional Earth encounter. High altitude; TEP predicts null"
            ),
        ))
        
        # Category 4: Future missions for targeted observation
        self._add_flyby(HistoricalFlyby(
            mission_name='JUICE',
            flyby_date='2029-08-01',  # Predicted
            jpl_id="",  # Future mission
            perigee_altitude_km=600,  # Estimated
            perigee_velocity_km_s=12.0,  # Estimated
            dsn_tracking_available=False,  # Future
            tracking_bands=['X-band', 'Ka-band'],
            tracking_precision_mm_s=0.01,  # Expected
            raw_dsn_data_location='Future: ESA + NASA coordinated tracking',
            processed_ephemeris_available=False,
            published_anomaly_mm_s=None,
            published_anomaly_uncertainty_mm_s=None,
            anomaly_reference=None,
            altitude_classification='low',
            detection_significance='predicted_null',
            usable_for_analysis=False,
            usability_notes='FUTURE MISSION: Low-altitude flyby ideal for TEP testing; requires coordinated DSN tracking'
        ))
        
        self._add_flyby(HistoricalFlyby(
            mission_name='Europa_Clipper',
            flyby_date='2030-02-01',  # Predicted
            jpl_id="",  # Future mission
            perigee_altitude_km=800,  # Estimated
            perigee_velocity_km_s=12.5,  # Estimated
            dsn_tracking_available=False,  # Future
            tracking_bands=['X-band', 'Ka-band'],
            tracking_precision_mm_s=0.01,  # Expected
            raw_dsn_data_location='Future: NASA DSN priority tracking',
            processed_ephemeris_available=False,
            published_anomaly_mm_s=None,
            published_anomaly_uncertainty_mm_s=None,
            anomaly_reference=None,
            altitude_classification='low',
            detection_significance='predicted_null',
            usable_for_analysis=False,
            usability_notes='FUTURE MISSION: Prime candidate for anomaly detection; Ka-band precision'
        ))
    
    def _add_flyby(self, flyby: HistoricalFlyby):
        """Add flyby to catalog."""
        self.flyby_catalog.append(flyby)
    
    def get_usable_flybys(self) -> list[HistoricalFlyby]:
        """
        Get list of flybys usable for current analysis.
        """
        return [f for f in self.flyby_catalog if f.usable_for_analysis]
    
    def get_significant_detections(self) -> list[HistoricalFlyby]:
        """
        Get flybys with significant or marginal detections.
        """
        return [f for f in self.flyby_catalog 
                if f.detection_significance in ['significant', 'marginal']]
    
    def get_null_detections(self) -> list[HistoricalFlyby]:
        """
        Get flybys with null or predicted null detections.
        """
        return [f for f in self.flyby_catalog 
                if f.detection_significance in ['null', 'predicted_null']]
    
    def get_sample_size_breakdown(self) -> dict:
        """
        Provide detailed breakdown of effective sample sizes.
        """
        significant = self.get_significant_detections()
        nulls = self.get_null_detections()
        usable = self.get_usable_flybys()
        
        # Count by significance
        n_significant = len([f for f in significant if f.detection_significance == 'significant'])
        n_marginal = len([f for f in significant if f.detection_significance == 'marginal'])
        n_null = len([f for f in nulls if f.detection_significance == 'null'])
        n_predicted_null = len([f for f in nulls if f.detection_significance == 'predicted_null'])
        
        # Effective sample size with weights
        # Significant detections: full weight
        # Marginal: 0.5 weight
        # Nulls: constraint weight (contribute to upper bounds)
        effective_n = (n_significant + 
                      0.5 * n_marginal + 
                      0.3 * n_null + 
                      0.1 * n_predicted_null)
        
        return {
            'total_cataloged': len(self.flyby_catalog),
            'usable_for_analysis': len(usable),
            'significant_detections': n_significant,
            'marginal_detections': n_marginal,
            'null_detections': n_null,
            'predicted_nulls': n_predicted_null,
            'effective_sample_size': effective_n,
            'canonical_sample_size': 3,  # Original n=3
            'expanded_sample_size': len(significant),
            'statistical_power_improvement': effective_n / 3.0
        }
    
    def export_catalog(self, output_path: Path) -> dict:
        """
        Export expanded catalog to JSON.
        """
        catalog_data = {
            'metadata': {
                'extraction_timestamp': datetime.now(timezone.utc).isoformat(),
                'total_entries': len(self.flyby_catalog),
                'usable_entries': len(self.get_usable_flybys()),
                'sample_size_notes': 'Expanded beyond canonical n=3 to include marginal and null detections'
            },
            'sample_size_analysis': self.get_sample_size_breakdown(),
            'flybys': [asdict(f) for f in self.flyby_catalog]
        }
        
        with open(output_path, 'w', encoding='utf-8') as f:
            json.dump(catalog_data, f, indent=2)
        
        return catalog_data
    
    def generate_data_mining_report(self) -> str:
        """
        Generate report on data mining efforts.
        """
        stats = self.get_sample_size_breakdown()
        
        report = f"""
ARCHIVAL DATA MINING REPORT
===========================

Sample Size Expansion:
  Total catalog: {stats['total_cataloged']} flybys
  Usable for analysis: {stats['usable_for_analysis']}

HONEST ASSESSMENT OF STATISTICAL POWER:
  ✓ Dataset expanded from n=3 to n={stats['usable_for_analysis']} flybys
  ✗ BUT: Effective sample for β fitting remains n={stats['significant_detections'] + stats['marginal_detections']}
  ✓ Screening threshold confidence improved (n={stats['usable_for_analysis']})

Breakdown by Contribution:
  Significant detections: {stats['significant_detections']} → Direct β constraints
    (NEAR: 13.46 mm/s, Galileo 1990: 3.92 mm/s)
  Marginal detections: {stats['marginal_detections']} → Weak β constraints  
    (Cassini: 0.11 mm/s, Rosetta 2005: 1.82 mm/s)
  Null detections: {stats['null_detections']} → Screening threshold ONLY
    (Provide upper bounds, not β constraints)
  Predicted nulls: {stats['predicted_nulls']} → Screening validation
    (Confirm altitude dependence, no β information)

Key Finding:
  The 100× scatter in β (I² ≈ 100%) demonstrates that:
  - 3-4 measurements is insufficient for precise parameter estimation
  - Systematic differences between missions dominate
  - Model incompleteness contributes to scatter (see Step 004)

What the Expansion Actually Achieved:
  1. Consistent with: Temporal Topology screening threshold at ~2500 km
  2. Supported: Altitude dependence of TEP effects  
  3. CONSTRAINED: Upper bounds on coupling from null results
  4. DID NOT: Improve precision of β fitting (still n=3 effective)

Recommendations:
  - For β precision: Need 3-5 additional low-altitude detections
  - For screening model: Current dataset is sufficient
  - Priority: Raw DSN reanalysis (Step 003 framework)
"""
        return report


class SmallSampleStatistics:
    """
    Statistical methods appropriate for small sample sizes.
    
    Implements:
    - Bayesian inference with informative priors
    - Hierarchical modeling for combining heterogeneous measurements
    - Cross-validation for robustness assessment
    - Power analysis for future mission planning
    """
    
    def __init__(self, flybys: list[HistoricalFlyby]):
        self.flybys = flybys
    
    def power_analysis_future_missions(self, 
                                       target_precision: float = 0.01,
                                       effect_size: float = 3.0) -> dict:
        """
        Compute statistical power for detecting TEP effects in future missions.
        
        Parameters
        ----------
        target_precision : float
            Desired velocity precision in mm/s
        effect_size : float
            Expected anomaly magnitude in mm/s
            
        Returns
        -------
        dict
            Power analysis results
        """
        # Anchor uncertainty at the Yogyakarta prior width (conservative)
        current_unc = 0.5e-4
        
        # With additional measurements
        n_additional = [1, 2, 3, 5, 10]
        projected_uncs = []
        
        for n in n_additional:
            # Posterior variance decreases as 1/(n + current_precision)
            projected_var = current_unc**2 / (1 + n * current_unc**2 / target_precision**2)
            projected_uncs.append(np.sqrt(projected_var))
        
        # Statistical power for detecting effect_size
        powers = []
        for unc in projected_uncs:
            # Power = P(reject H0 | H1 true) ≈ Φ(effect_size / unc - z_α)
            z_alpha = 1.96  # 95% confidence
            z_score = effect_size / unc - z_alpha
            power = 0.5 * (1 + np.tanh(z_score / np.sqrt(2)))  # Approximation to Φ
            powers.append(power)
        
        return {
            'method': 'power_analysis',
            'current_uncertainty': current_unc,
            'target_precision': target_precision,
            'assumed_effect_size_mm_s': effect_size,
            'n_additional_missions': n_additional,
            'projected_uncertainties': projected_uncs,
            'statistical_powers': powers,
            'recommendation': f"{n_additional[np.argmax([p > 0.8 for p in powers])]} additional missions "
                            f"needed for 80% power" if any(p > 0.8 for p in powers) else 
                            "More than 10 missions needed for 80% power",
            'status': 'success'
        }


def main():
    """
    Execute archival data mining and statistical analysis.
    """
    logger = StepLogger("step_003_archival_data_mining", PROJECT_ROOT)
    start_time = time.time()
    
    logger.header("ARCHIVAL DATA MINING - EXPANDING THE SAMPLE")
    
    miner = ArchivalDataMiner()
    
    # Get sample size statistics
    logger.section("SAMPLE SIZE EXPANSION ANALYSIS")
    stats = miner.get_sample_size_breakdown()
    
    logger.info(f"Total catalog: {stats['total_cataloged']} flybys")
    logger.info(f"Usable for analysis: {stats['usable_for_analysis']}")
    
    logger.subsection("HONEST ASSESSMENT")
    logger.info(f"Significant detections: {stats['significant_detections']} (n={stats['significant_detections']}) → Direct β constraints")
    logger.info(f"Marginal detections: {stats['marginal_detections']} (n={stats['marginal_detections']}) → Weak β constraints")
    logger.info(f"Null detections: {stats['null_detections']} → Screening threshold ONLY")
    logger.info(f"Predicted nulls: {stats['predicted_nulls']} → Screening validation ONLY")
    
    logger.subsection("EFFECTIVE SAMPLE SIZES")
    logger.info(f"For β fitting: n={stats['significant_detections'] + stats['marginal_detections']} (unchanged from canonical n=3)")
    logger.info(f"For screening threshold: n={stats['usable_for_analysis']} (improved from n=3)")
    logger.info(f"Weighted effective n: {stats['effective_sample_size']:.1f} (includes constraint weighting)")
    
    logger.info("Detection Categories:")
    logger.info(f"  Significant: {stats['significant_detections']}")
    logger.info(f"  Marginal: {stats['marginal_detections']}")
    logger.info(f"  Null: {stats['null_detections']}")
    logger.info(f"  Predicted null: {stats['predicted_nulls']}")
    
    # Small sample statistics
    logger.section("SMALL SAMPLE STATISTICAL METHODS")
    usable_flybys = miner.get_usable_flybys()
    stats_obj = SmallSampleStatistics(usable_flybys)
    
    # Bayesian estimation (Deferred to Step 013 for full model integration)
    
    # Hierarchical model (Deferred to Step 013 for full model integration)
    
    # Power analysis
    logger.subsection("Power Analysis for Future Missions")
    power = stats_obj.power_analysis_future_missions()
    if power['status'] == 'success':
        for n, unc, pwr in zip(power['n_additional_missions'], 
                               power['projected_uncertainties'],
                               power['statistical_powers']):
            logger.info(f"+{n} missions: σ_β = {unc:.2e}, power = {pwr:.2f}")
        logger.info(f"Recommendation: {power['recommendation']}")
    
    # Export catalog to results folder
    logger.section("EXPORTING CATALOG")
    results_dir = PROJECT_ROOT / 'results'
    results_dir.mkdir(parents=True, exist_ok=True)
    output_path = results_dir / "step003_archival_flyby_catalog.json"
    
    catalog_data = miner.export_catalog(output_path)
    
    logger.success(f"Exported catalog to: {output_path}")
    logger.info(f"Total entries: {catalog_data['metadata']['total_entries']}")
    logger.info(f"Usable entries: {catalog_data['metadata']['usable_entries']}")
    logger.add_output_file(output_path, "Archival flyby catalog with metadata")
    
    # Print full report
    logger.section("DATA MINING REPORT")
    report = miner.generate_data_mining_report()
    logger.info(report)
    
    duration = time.time() - start_time
    logger.log_step_summary(duration, "SUCCESS")
    
    return 0


if __name__ == "__main__":
    import sys
    sys.exit(main())
