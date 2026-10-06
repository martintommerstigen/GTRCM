import numpy as np

def smoothstep(x, e0, e1):
    t = np.clip((x - e0) / (e1 - e0), 0, 1)
    return t * t * (3 - 2 * t)

def step(state, intensity, wave_shape, wavelength, dt=0.1):
    C, E, I = state  # coherence (0-1), energy, integral

    # normaliser
    Cn = (C - 0.5) * 2.0
    order = abs(Cn)

    # forenklet alpha
    critical_threshold = 0.20
    alpha = min(1.5, (E - critical_threshold) * 2.0)

    vitality = smoothstep(E, 0.02, critical_threshold + 0.2) * smoothstep(order, 0.0, 0.2)

    # UI → fysikk mapping (skalering vi tester)
    input_coherence = np.clip(0.5 + (wave_shape - 0.5) * 0.6, 0, 1)
    input_signal = (input_coherence - 0.5) * 2.0

    coupling = 0.3 * vitality
    reaction = (alpha * Cn) - (Cn ** 3)
    diffusion = coupling * (input_signal - Cn)

    dC = (reaction + diffusion) * dt
    Cn_new = Cn + dC
    C_new = np.clip((Cn_new / 2.0) + 0.5, 0, 1)

    # energi: intensity styrer harvest
    resonance = 1.0 - abs(C_new - input_coherence)
    intake = intensity * resonance * 0.2
    expense = 0.01 + abs(dC) * 0.1

    E_new = np.clip(E + intake - expense, 0, 1)

    I_new = I * 0.98 + C_new * 0.02

    return np.array([C_new, E_new, I_new])

def simulate(intensity, wave_shape, wavelength, steps=2000):
    state = np.array([0.5, 0.5, 0.5])
    trace = []

    for _ in range(steps):
        state = step(state, intensity, wave_shape, wavelength)
        trace.append(state.copy())

    return np.array(trace)

# sweep
intensities = np.linspace(0.1, 1.0, 10)
shapes = np.linspace(0.0, 1.0, 10)

results = {}

for i in intensities:
    for s in shapes:
        tr = simulate(i, s, 0.5)
        mean_c = tr[:,0].mean()
        mean_e = tr[:,1].mean()
        var_c = tr[:,0].var()
        results[(i, s)] = (mean_c, mean_e, var_c)

# print kritiske soner
for (i, s), (mc, me, vc) in results.items():
    if 0.45 < mc < 0.65 and me > 0.3:
        print(f"HOMEOSTATIC: intensity={i:.2f}, shape={s:.2f}, C={mc:.3f}, E={me:.3f}")