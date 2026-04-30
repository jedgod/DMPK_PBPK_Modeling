from dataclasses import dataclass, field
from typing import Dict

@dataclass
class PBPKParameters:
    """Illustrative parameter set for a full-body ADC-payload PBPK prototype.

    Units are intentionally normalized for portfolio demonstration:
    - volumes: L
    - flows: L/hour
    - amounts: normalized mg-equivalent
    - first-order rates: 1/hour
    - clearances: L/hour
    """

    # Dose and ADC-specific parameters
    dose_adc: float = 100.0
    drug_antibody_ratio: float = 4.0
    adc_systemic_clearance: float = 0.015

    # Plasma and tissue volumes
    volumes: Dict[str, float] = field(default_factory=lambda: {
        "plasma": 3.0,
        "liver": 1.8,
        "kidney": 0.3,
        "tumor": 0.15,
        "lung": 0.8,
        "spleen": 0.2,
        "rest": 35.0,
    })

    # Tissue blood flows (L/hr). Non-lung flows sum to 5.0 = lung flow (cardiac output).
    flows: Dict[str, float] = field(default_factory=lambda: {
        "liver": 1.2,
        "kidney": 0.9,
        "tumor": 0.08,
        "lung": 5.0,
        "spleen": 0.25,
        "rest": 2.57,
    })

    # ADC tissue partition coefficients
    kp_adc: Dict[str, float] = field(default_factory=lambda: {
        "liver": 0.10,
        "kidney": 0.08,
        "tumor": 0.18,
        "lung": 0.07,
        "spleen": 0.12,
        "rest": 0.05,
    })

    # Free payload partition coefficients
    kp_payload: Dict[str, float] = field(default_factory=lambda: {
        "liver": 4.0,
        "kidney": 3.0,
        "tumor": 6.0,
        "lung": 2.5,
        "spleen": 2.0,
        "rest": 1.2,
    })

    # Tissue-specific linker/deconjugation rates generating released payload
    linker_release_rates: Dict[str, float] = field(default_factory=lambda: {
        "plasma": 0.002,
        "liver": 0.010,
        "kidney": 0.006,
        "tumor": 0.030,
        "lung": 0.004,
        "spleen": 0.008,
        "rest": 0.003,
    })

    # Free payload clearance terms
    hepatic_clearance: float = 0.8
    renal_clearance: float = 0.35
    payload_plasma_clearance: float = 0.05

    # Tumor local sink/retention approximation
    tumor_payload_retention_rate: float = 0.015


def default_parameters() -> PBPKParameters:
    return PBPKParameters()
