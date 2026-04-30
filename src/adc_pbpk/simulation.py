import numpy as np
from scipy.integrate import solve_ivp


def run_simulation(model, hours=336, n_points=500):
    t_eval = np.linspace(0, hours, n_points)
    result = solve_ivp(
        fun=lambda t, y: model.rhs(y, t),
        t_span=(0, hours),
        y0=model.initial_conditions(),
        t_eval=t_eval,
        method="LSODA",
        rtol=1e-6,
        atol=1e-9,
    )
    if not result.success:
        raise RuntimeError(f"ODE solver failed: {result.message}")
    return result.t, result.y.T
