import Foundation

/// Outside events are never commands to set CORE state. Only SKIN interprets these.
public enum ExteriorEvent: Sendable, Equatable {
    case ambient(coherence: Double, intensity: Double)
    case active(coherence: Double, intensity: Double)
    case word(String, coherence: Double)
    case network(coherence: Double, intensity: Double, channel: String)
}

public enum SkinReceipt: Sendable, Equatable {
    case offered         // Queued for CORE consideration; NOT guaranteed acceptance.
    case filtered        // Invalid exterior stimulus rejected at the SKIN boundary.
    case capacityLimited // CORE's bounded mailbox is full; no state was assigned.
}

public enum CoreRegime: String, Codable, Sendable {
    case stable, metastable, unstable, collapsed
}

public enum CorePhase: String, Codable, Sendable {
    case awake, drowsy, sleeping
}

/// Value-only projection. Mutating your copy cannot mutate the CORE.
public struct CoreObservation: Sendable, Codable, Equatable {
    public let processID: UUID
    public let step: UInt64
    public let internalTime: Double
    public let coherence: Double
    public let energyReserve: Double
    public let entropy: Double
    public let coherenceIntegral: Double
    public let couplingBias: Double
    public let noiseSensitivity: Double
    public let phase: CorePhase
    public let regime: CoreRegime
    public let acceptedSignals: UInt64
    public let vetoedSignals: UInt64
    public let discardedSignals: UInt64
    public let storedWordCount: Int
}
