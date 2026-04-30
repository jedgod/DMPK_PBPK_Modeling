import copy
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from adc_pbpk import FullBodyADCPBPKModel, default_parameters
from adc_pbpk.simulation import run_simulation
from adc_pbpk.plots import plot_sensitivity

root = Path(__file__).resolve().parents[1]
outputs = root / "outputs"
figures = root / "figures"
outputs.mkdir(exist_ok=True)
figures.mkdir(exist_ok=True)

base = default_parameters()
release_rates = [0.01, 0.03, 0.06]
results = {}

for rate in release_rates:
    p = copy.deepcopy(base)
    p.linker_release_rates["tumor"] = rate
    model = FullBodyADCPBPKModel(p)
    time, sol = run_simulation(model, hours=336, n_points=600)
    df = model.to_concentration_frame(time, sol)
    label = f"tumor k_release={rate:.3f} 1/hr"
    results[label] = df
    df.to_csv(outputs / f"sensitivity_tumor_release_{rate:.3f}.csv", index=False)

plot_sensitivity(results, figures / "sensitivity_tumor_release.png")
print("Saved sensitivity results and figures/sensitivity_tumor_release.png")
