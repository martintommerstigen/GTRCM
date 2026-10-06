# ui_scaling_calibration.py
import numpy as np
from core_model import CoreToyModel

def effective_response(ui_intensity):
    # foreslått log-skala for å bryte homeostatisk treghet
    physical_intensity = np.log1p(ui_intensity * 4.0)

    model = CoreToyModel(
        genome_noise_sensitivity=0.9,
        genome_coupling_bias=0.165
    )

    base = model.coherence

    for _ in range(1000):
        model.step(
            energy=physical_intensity,
            coherence=0.6,
            entropy=0.4
        )

    return physical_intensity, abs(model.coherence - base)

ui_vals = np.linspace(0, 1, 20)
for u in ui_vals:
    phys, resp = effective_response(u)
    print(f"UI={u:.2f} → phys={phys:.3f}, ΔC={resp:.5f}")