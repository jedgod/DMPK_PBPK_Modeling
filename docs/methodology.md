# Methodology Narrative

This PBPK prototype approximates ADC behavior using a two-layer compartmental structure: conjugated ADC distribution and released payload disposition. Conjugated ADC begins in plasma, distributes across tissues through perfusion-limited exchange terms, and undergoes tissue-specific linker/deconjugation. Released payload enters local tissue compartments and redistributes based on perfusion-limited exchange and tissue partition coefficients.

## Core processes

1. **ADC distribution**
   - Plasma-to-tissue distribution uses tissue flows and ADC partition coefficients.

2. **Linker stability / payload release**
   - Tissue-specific first-order release rates approximate linker cleavage or deconjugation.

3. **Payload ADME**
   - Released payload distributes into plasma, liver, kidney, tumor, lung, spleen, and rest-of-body.
   - Hepatic and renal clearance are represented as concentration-driven elimination terms.

4. **Model-informed data gap analysis**
   - Sensitivity analysis helps determine which parameters most influence tumor payload exposure.

## Translation to Simcyp-style thinking

The model can be translated into a Simcyp workflow by replacing illustrative values with compound-specific parameters, literature-derived physiological values, predicted partition coefficients, and measured linker stability values.
