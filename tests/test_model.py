import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

import numpy as np
from adc_pbpk import FullBodyADCPBPKModel, default_parameters
from adc_pbpk.simulation import run_simulation


def test_model_runs_and_preserves_shape():
    model = FullBodyADCPBPKModel(default_parameters())
    t, sol = run_simulation(model, hours=24, n_points=50)
    assert sol.shape == (50, len(model.state_names))
    assert np.all(np.isfinite(sol))


def test_payload_is_generated():
    model = FullBodyADCPBPKModel(default_parameters())
    t, sol = run_simulation(model, hours=72, n_points=100)
    df = model.to_concentration_frame(t, sol)
    assert df["payload_tumor"].max() > 0
    assert df["payload_eliminated_amount"].iloc[-1] > 0
