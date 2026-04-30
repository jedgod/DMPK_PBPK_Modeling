import numpy as np
from .parameters import PBPKParameters

class FullBodyADCPBPKModel:
    """Full-body ADC payload PBPK prototype.

    The model has two molecular layers:
      1. Conjugated ADC amounts across plasma and tissues.
      2. Released payload amounts across plasma and tissues.

    It captures distribution, linker-driven payload release, hepatic/renal clearance,
    and tumor payload exposure in a reusable ODE structure.
    """

    tissues = ["liver", "kidney", "tumor", "lung", "spleen", "rest"]
    adc_states = ["adc_plasma", "adc_liver", "adc_kidney", "adc_tumor", "adc_lung", "adc_spleen", "adc_rest"]
    payload_states = ["payload_plasma", "payload_liver", "payload_kidney", "payload_tumor", "payload_lung", "payload_spleen", "payload_rest", "payload_eliminated"]
    state_names = adc_states + payload_states

    def __init__(self, params: PBPKParameters):
        self.p = params
        self.index = {name: i for i, name in enumerate(self.state_names)}

    def initial_conditions(self):
        y0 = np.zeros(len(self.state_names), dtype=float)
        y0[self.index["adc_plasma"]] = self.p.dose_adc
        return y0

    def concentration(self, amount, compartment):
        return amount / self.p.volumes[compartment]

    def rhs(self, y, t):
        dy = np.zeros_like(y)
        p = self.p

        # ADC plasma concentration
        A_adc_plasma = y[self.index["adc_plasma"]]
        C_adc_plasma = self.concentration(A_adc_plasma, "plasma")

        # ADC distribution and linker release
        total_adc_flux_from_plasma = 0.0
        payload_release_to_plasma = p.linker_release_rates["plasma"] * A_adc_plasma * p.drug_antibody_ratio

        for tissue in self.tissues:
            idx_adc = self.index[f"adc_{tissue}"]
            A_adc_tissue = y[idx_adc]
            C_adc_tissue = self.concentration(A_adc_tissue, tissue)
            q = p.flows[tissue]
            kp = p.kp_adc[tissue]

            # Perfusion-limited ADC exchange
            flux_adc = q * (C_adc_plasma - C_adc_tissue / kp)
            total_adc_flux_from_plasma += flux_adc
            dy[idx_adc] += flux_adc

            # Linker/deconjugation generates free payload locally and reduces conjugated ADC pool
            krel = p.linker_release_rates[tissue]
            local_payload_release = krel * A_adc_tissue * p.drug_antibody_ratio
            dy[idx_adc] -= krel * A_adc_tissue
            dy[self.index[f"payload_{tissue}"]] += local_payload_release

        # ADC central balance
        dy[self.index["adc_plasma"]] += -total_adc_flux_from_plasma
        dy[self.index["adc_plasma"]] += -p.adc_systemic_clearance * C_adc_plasma
        dy[self.index["adc_plasma"]] += -p.linker_release_rates["plasma"] * A_adc_plasma
        dy[self.index["payload_plasma"]] += payload_release_to_plasma

        # Free payload distribution
        A_payload_plasma = y[self.index["payload_plasma"]]
        C_payload_plasma = self.concentration(A_payload_plasma, "plasma")
        total_payload_flux_from_plasma = 0.0

        for tissue in self.tissues:
            idx_payload = self.index[f"payload_{tissue}"]
            A_payload_tissue = y[idx_payload]
            C_payload_tissue = self.concentration(A_payload_tissue, tissue)
            q = p.flows[tissue]
            kp = p.kp_payload[tissue]

            flux_payload = q * (C_payload_plasma - C_payload_tissue / kp)
            total_payload_flux_from_plasma += flux_payload
            dy[idx_payload] += flux_payload

        # Free payload clearance
        hepatic_elim = p.hepatic_clearance * (y[self.index["payload_liver"]] / p.volumes["liver"])
        renal_elim = p.renal_clearance * (y[self.index["payload_kidney"]] / p.volumes["kidney"])
        plasma_elim = p.payload_plasma_clearance * C_payload_plasma
        tumor_retention = p.tumor_payload_retention_rate * y[self.index["payload_tumor"]]

        dy[self.index["payload_plasma"]] += -total_payload_flux_from_plasma - plasma_elim
        dy[self.index["payload_liver"]] += -hepatic_elim
        dy[self.index["payload_kidney"]] += -renal_elim
        dy[self.index["payload_tumor"]] += -tumor_retention
        dy[self.index["payload_eliminated"]] += hepatic_elim + renal_elim + plasma_elim + tumor_retention

        return dy

    def to_concentration_frame(self, time, solution):
        import pandas as pd
        rows = []
        for i, t in enumerate(time):
            row = {"time_hr": t}
            for name in self.state_names:
                amount = solution[i, self.index[name]]
                if name.endswith("eliminated"):
                    # Cumulative eliminated amount (not a concentration); suffixed _amount to avoid unit confusion.
                    row["payload_eliminated_amount"] = amount
                else:
                    comp = name.replace("adc_", "").replace("payload_", "")
                    row[name] = amount / self.p.volumes[comp]
            rows.append(row)
        return pd.DataFrame(rows)
