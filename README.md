# Full-Body ADC Payload PBPK Modeling Framework

A portfolio-ready, production-style Python project for a **full-body antibody-drug conjugate (ADC) payload PBPK prototype**. It is designed to support applications to DMPK/PBPK modeling teams working on **ADC payload disposition, linker stability, tissue exposure, ADME characterization, sensitivity analysis, and model-informed drug development**.

> This is a scientific prototype, not a clinical decision tool. Parameter values are illustrative and should be replaced with internal or literature-derived values during real model development.

## Why this project matters

The model translates key ADC processes into a reusable computational structure:

- Conjugated ADC distribution across plasma and major tissues
- Linker/deconjugation-driven payload release
- Free payload tissue distribution
- Hepatic and renal elimination pathways
- Tumor exposure estimation
- Sensitivity analysis for identifying data gaps

## Model compartments

The prototype includes:

- Plasma / central compartment
- Liver
- Kidney
- Tumor
- Lung
- Spleen
- Rest-of-body
- Eliminated payload sink

Each biological tissue has two state layers:

1. **Conjugated ADC amount**
2. **Released payload amount**

## State vector

```text
ADC:     plasma, liver, kidney, tumor, lung, spleen, rest
Payload: plasma, liver, kidney, tumor, lung, spleen, rest, eliminated
```

## Run the model

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python examples/run_full_body_simulation.py
python examples/run_sensitivity_analysis.py
```

Outputs are saved to `figures/` and `outputs/`.

## Interview positioning

Use this project to say:

> “I built a modular full-body PBPK prototype for ADC payload disposition. It separates conjugated ADC distribution from released payload kinetics, includes linker-driven payload release, tissue partitioning, hepatic and renal clearance, and sensitivity analysis. The structure is designed to scale toward Simcyp-style workflows once compound-specific ADME and linker stability data are available.”

## GSK role alignment

| GSK ADC PBPK requirement | How this project demonstrates readiness |
|---|---|
| ADC payload ADME characterization | Explicit payload distribution + clearance compartments |
| Independent PBPK model development | Full ODE-based full-body framework |
| Trastuzumab-based exemplar systems | Parameter file can be adapted to HER2/trastuzumab ADC assumptions |
| mAb PK, linker stability, payload exposure | Separate ADC distribution, deconjugation, and payload exposure layers |
| QSAR/mechanistic integration | Parameter schema supports predicted Kp, clearance, and linker rates |
| Reusable template model | Modular package with parameter-driven simulation |
| Publication potential | Includes methods narrative, plots, and sensitivity outputs |

## Next scientific extensions

- Add FcRn recycling and TMDD for monoclonal antibody disposition
- Add intracellular tumor processing and bystander payload diffusion
- Add multiple payload chemotypes with chemotype-specific clearance and Kp values
- Add QSAR-predicted logP, pKa, fu, Clint, and permeability inputs
- Calibrate against published ADC concentration-time curves
- Export parameter templates for Simcyp translation
