import Foundation

/// Experimental GTRCM candidate, never presented as a derived law of nature.
/// Pure, deterministic transition functions; no UI, sockets, or global clock.
struct ContinuityState: Codable, Equatable, Sendable {
    var schema: Int = 1
    var lineageID: UUID
    var transitions: UInt64 = 0
    var phases: [Double] = [0.16, 1.05, 2.52, 4.60]
    var sensitivities: [Double] = [0.91, 1.14, 0.83, 1.07]
    var traces: [Double] = [0, 0, 0, 0]
    var energy: Double = 0.74
    var coherence: Double = 0.0
    var entropy: Double = 0.0
    var integral: Double = 0.0
    var openness: Double = 0.7
    var debt: Double = 0.0
    var lastEffect: Double = 0.0
    var accepted: UInt64 = 0
    var refused: UInt64 = 0

    static func initial(id: UUID = UUID()) -> ContinuityState {
        var state = ContinuityState(lineageID: id)
        ContinuityRule.measure(&state)
        return state
    }
}

/// One finite, sense-transduced event, not a command to set a Core register.
/// Its four numerical components are deliberately not linguistic semantics.
struct ContinuityImpulse: Sendable {
    let channels: [Double]
    let intensity: Double
}

enum ContinuityRule {
    static let twoPi = 2.0 * Double.pi

    static func bounded(_ x: Double, _ a: Double, _ b: Double) -> Double {
        min(b, max(a, x))
    }

    /// A physical circle must not emit negative phase coordinates when
    /// Swift's truncatingRemainder sees a negative perturbation.
    static func wrapped(_ angle: Double) -> Double {
        let candidate = angle.truncatingRemainder(dividingBy: twoPi)
        return candidate < 0 ? candidate + twoPi : candidate
    }

    static func measure(_ state: inout ContinuityState) {
        let n = Double(state.phases.count)
        let x = state.phases.reduce(0.0) { $0 + cos($1) } / n
        let y = state.phases.reduce(0.0) { $0 + sin($1) } / n
        state.coherence = bounded(hypot(x, y), 0, 1)
        state.entropy = 1 - state.coherence
    }

    /// The Core evolves from its present relational organization even
    /// when there are no sensory events. A step is not an external time claim.
    static func advance(_ state: inout ContinuityState) {
        precondition(state.phases.count == 4 && state.traces.count == 4)
        let before = state.phases
        for i in 0..<4 {
            let left = before[(i + 3) % 4]
            let right = before[(i + 1) % 4]
            let coupling = sin(left - before[i]) * 0.35
                         + sin(right - before[i]) * 0.65
            let inertia = 0.031 + Double(i) * 0.006
            let influence = 0.13 * state.energy * state.sensitivities[i] * coupling
                          + 0.065 * state.traces[i]
            state.phases[i] = wrapped(before[i] + inertia + influence)
            state.traces[i] = bounded(0.973 * state.traces[i] + 0.027 * coupling, -1, 1)
            state.sensitivities[i] = bounded(
                state.sensitivities[i] + 0.0006 * (abs(coupling) - 0.22),
                0.45, 1.55
            )
        }

        state.debt = bounded(state.debt * 0.998, 0, 2)
        state.energy = bounded(
            state.energy + 0.0017 * (0.82 - state.energy) - 0.0002 * state.debt,
            0.0, 1.0
        )
        state.openness = bounded(
            0.997 * state.openness + 0.003 * (0.32 + 0.60 * state.energy),
            0.1, 1
        )
        state.lastEffect *= 0.93
        measure(&state)
        state.integral = bounded(state.integral * 0.994 + state.coherence * 0.006, 0, 1)
        state.transitions &+= 1
    }

    /// This is the Core's own decision, after Skin has offered an event.
    /// Rejection is possible; no outside setter determines the new state.
    @discardableResult
    static func receive(_ input: ContinuityImpulse, into state: inout ContinuityState) -> Bool {
        guard input.channels.count == 4,
              input.channels.allSatisfy({ $0.isFinite && abs($0) <= 1 }),
              input.intensity.isFinite, (0...1).contains(input.intensity) else {
            state.refused &+= 1
            return false
        }
        let cost = 0.006 + 0.035 * input.intensity
        guard state.energy >= max(0.08, cost), state.debt < 1.8 else {
            state.refused &+= 1
            return false
        }

        let permeability = bounded(state.openness * (1 - state.entropy * 0.30), 0.04, 1)
        let acceptedForce = permeability * input.intensity
        for i in 0..<4 {
            // A sense can modify the Core only through this internal rule.
            let effect = acceptedForce * input.channels[i] * state.sensitivities[i]
            state.traces[i] = bounded(state.traces[i] + 0.28 * effect, -1, 1)
            state.phases[i] = wrapped(state.phases[i] + 0.25 * effect)
        }
        state.energy = bounded(state.energy - cost, 0, 1)
        state.debt = bounded(state.debt + cost * 0.45, 0, 2)
        state.lastEffect = acceptedForce
        state.accepted &+= 1
        measure(&state)
        return true
    }
}
