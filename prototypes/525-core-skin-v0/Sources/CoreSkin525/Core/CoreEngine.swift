import Foundation

// Intentionally INTERNAL: callers outside CoreSkin525 can only address SkinSurface.
// No setter/field reference for CORE state crosses the SKIN interface.
internal enum ImpulseKind: Sendable { case ambient, active, word, network }
internal struct CoreImpulse: Sendable {
    let kind: ImpulseKind
    let coherence: Double   // sanitized 0...1
    let intensity: Double   // sanitized 0...1
    let word: String?       // sanitized by SKIN
}

internal actor CoreEngine {
    private struct State {
        let processID = UUID()
        var step: UInt64 = 0
        var internalTime: Double = 0
        var c: Double = 0               // normalized order parameter: -1...1
        var previousC: Double = 0
        var energy: Double = 0.65
        var entropy: Double = 0.35
        var integral: Double = 0.5
        var couplingBias: Double = 0
        var noiseSensitivity: Double = 1
        var phase: CorePhase = .awake
        var regime: CoreRegime = .metastable
        var accepted: UInt64 = 0
        var vetoed: UInt64 = 0
        var discarded: UInt64 = 0
        var words: [String: Double] = [:] // register; currently NOT used as feedback
        var randomState: UInt64 = 0xD1B54A32D192ED03
    }

    private var state = State()
    private var mailbox: [CoreImpulse] = []
    private let capacity = 128
    private var heartbeat: Task<Void, Never>?
    private let dt = 0.1

    internal init(initialEnergy: Double = 0.65) {
        state.energy = min(1, max(0, initialEnergy))
    }

    /// This only puts an immutable proposal in CORE's own queue.
    /// It does NOT assign CORE's coherence, energy, genome or phase.
    internal func offer(_ proposed: CoreImpulse) -> SkinReceipt {
        guard mailbox.count < capacity else {
            state.discarded += 1 // CORE accounts for mailbox pressure itself.
            return .capacityLimited
        }
        mailbox.append(proposed)
        return .offered
    }

    /// Every mutation happens inside this CORE-owned transition.
    internal func advance() {
        let incoming = Array(mailbox.prefix(4))
        mailbox.removeFirst(incoming.count)

        var weightedInput = 0.0
        var inputWeight = 0.0
        var netEnergy = -0.0006 // endogenous metabolic cost on every tick

        for message in incoming {
            // CORE, not SKIN, chooses whether this input can be integrated.
            let overloaded = state.energy < 0.08 || state.entropy > 0.95
            if overloaded && message.kind != .ambient {
                state.vetoed += 1
                continue
            }
            state.accepted += 1

            switch message.kind {
            case .ambient:
                netEnergy += 0.0015 * message.intensity
            case .active, .network:
                netEnergy -= 0.004 * message.intensity
                state.entropy += 0.001 * message.intensity
            case .word:
                if let word = message.word {
                    state.words[word, default: 0] += 1
                }
                netEnergy -= 0.001
            }
            let permeability = max(0.03, (1 - state.entropy) * (0.45 + state.integral * 0.4))
            let weight = message.intensity * permeability
            weightedInput += (message.coherence * 2 - 1) * weight
            inputWeight += weight
        }

        state.energy = clamp01(state.energy + netEnergy)

        // The internal dynamics continues even with an empty mailbox.
        let oldC = state.c
        let E = state.energy
        let I = state.integral
        let alpha = min(1.5, (E - 0.2) * 2)
        let inertia = 0.80 + 0.17 * I
        let adaptiveCoupling = max(0.02, 0.30 - 0.15 * I + state.couplingBias)
        let target = inputWeight > 0 ? weightedInput / inputWeight : nil
        let diffusion = target.map { adaptiveCoupling * ($0 - oldC) } ?? 0
        let reaction = alpha * oldC - oldC * oldC * oldC
        let viscosity = -0.20 * (oldC - state.previousC)
        let endogenous = 0.003 * sin(state.internalTime * 0.71 + 0.23) * max(0.05, E)
        let internalNoise = nextInternalNoise() * state.noiseSensitivity * state.entropy * 0.002
        let proposed = oldC + (reaction + diffusion + viscosity + endogenous + internalNoise) * dt
        state.c = clampSigned(inertia * proposed + (1 - inertia) * state.previousC)
        state.previousC = oldC

        let nextCoherence = (state.c + 1) / 2
        state.integral = clamp01(0.98 * I + 0.02 * nextCoherence)
        state.entropy = clamp01(state.entropy * 0.997 + abs(state.c - oldC) * 0.012)

        // Slow self-adjustment belongs to CORE and uses the consequence of its own transition.
        if let input = target {
            let match = 1 - abs(state.c - input) / 2
            state.couplingBias = clamp(state.couplingBias + 0.00005 * (match - 0.5), -0.2, 0.2)
            state.noiseSensitivity = clamp(state.noiseSensitivity + 0.00001 * (0.5 - match), 0.5, 1.5)
        }

        if E <= 0.08 { state.phase = .sleeping }
        else if E <= 0.22 { state.phase = .drowsy }
        else { state.phase = .awake }

        if E <= 0.02 { state.regime = .collapsed }
        else if abs(state.c) > 0.7 { state.regime = .stable }
        else if abs(state.c) > 0.3 { state.regime = .metastable }
        else { state.regime = .unstable }

        state.step += 1
        state.internalTime += dt
    }

    /// Deterministic pseudo-random perturbations owned by CORE, not by SKIN.
    private func nextInternalNoise() -> Double {
        state.randomState = state.randomState &* 6364136223846793005 &+ 1442695040888963407
        let uniform = Double(state.randomState >> 11) / 9007199254740992.0
        return uniform * 2 - 1
    }

    internal func observation() -> CoreObservation {
        CoreObservation(
            processID: state.processID,
            step: state.step,
            internalTime: state.internalTime,
            coherence: clamp01((state.c + 1) / 2),
            energyReserve: state.energy,
            entropy: state.entropy,
            coherenceIntegral: state.integral,
            couplingBias: state.couplingBias,
            noiseSensitivity: state.noiseSensitivity,
            phase: state.phase,
            regime: state.regime,
            acceptedSignals: state.accepted,
            vetoedSignals: state.vetoed,
            discardedSignals: state.discarded,
            storedWordCount: state.words.count)
    }

    /// CORE owns its heartbeat. SKIN may request starting/stopping the runtime,
    /// never supply a replacement CORE state on each tick.
    internal func start() {
        guard heartbeat == nil else { return }
        heartbeat = Task { [weak self] in
            while !Task.isCancelled {
                await self?.advance()
                try? await Task.sleep(for: .milliseconds(100))
            }
        }
    }

    internal func stop() {
        heartbeat?.cancel()
        heartbeat = nil
    }
}

private func clamp(_ x: Double, _ minValue: Double, _ maxValue: Double) -> Double {
    Swift.min(maxValue, Swift.max(minValue, x))
}
private func clamp01(_ x: Double) -> Double { clamp(x, 0, 1) }
private func clampSigned(_ x: Double) -> Double { clamp(x, -1, 1) }
