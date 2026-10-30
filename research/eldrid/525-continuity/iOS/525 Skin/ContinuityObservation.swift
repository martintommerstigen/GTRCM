import Foundation

/// The only Core-derived data the membrane can export.
/// This is a chosen observation, not a complete physical state or a claim
/// that a remote participant has the same individuation as the source.
struct ContinuityObservation: Sendable {
    let lineageShort: String
    let transitions: UInt64
    let accepted: UInt64
    let hue: Double
    let energy: Double
    let coherence: Double
    let entropy: Double
    let lastEffect: Double
    let storageWarning: String?

    init(_ state: ContinuityState, warning: String?) {
        storageWarning = warning
        lineageShort = String(state.lineageID.uuidString.prefix(8))
        transitions = state.transitions
        accepted = state.accepted
        hue = state.phases[0] / (2 * Double.pi)
        energy = state.energy
        coherence = state.coherence
        entropy = state.entropy
        lastEffect = state.lastEffect
    }
}
