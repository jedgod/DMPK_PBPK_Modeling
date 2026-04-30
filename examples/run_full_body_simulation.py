import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from adc_pbpk import FullBodyADCPBPKModel, default_parameters
from adc_pbpk.simulation import run_simulation
from adc_pbpk.plots import plot_payload_concentrations, plot_adc_concentrations

root = Path(__file__).resolve().parents[1]
outputs = root / "outputs"
figures = root / "figures"
outputs.mkdir(exist_ok=True)
figures.mkdir(exist_ok=True)

params = default_parameters()
model = FullBodyADCPBPKModel(params)
time, solution = run_simulation(model, hours=336, n_points=600)
df = model.to_concentration_frame(time, solution)

df.to_csv(outputs / "full_body_simulation_results.csv", index=False)
plot_payload_concentrations(df, figures / "payload_exposure.png")
plot_adc_concentrations(df, figures / "adc_distribution.png")

print("Saved outputs/full_body_simulation_results.csv")
print("Saved figures/payload_exposure.png")
print("Saved figures/adc_distribution.png")
