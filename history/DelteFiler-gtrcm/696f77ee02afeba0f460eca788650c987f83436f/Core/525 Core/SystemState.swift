//
//  SystemState.swift
//  525 Core
//
//  Created by Martin Tømmerstigen on 30/01/2026.
//
import Foundation

// MARK: - SystemState (Clean Version)

public struct SystemState: Codable, Sendable {

    public var energyReserve: Double
    public var entropy: Double          // <-- Denne må være her!
    public var entropyTolerance: Double
    public var structuralDebt: Double

    public var trustLevel: Double
    public var relationPriority: Double
    public var vetoSensitivity: Double

    public init(
        energyReserve: Double = 0.7,
        entropy: Double = 0.0,
        entropyTolerance: Double = 0.5,
        structuralDebt: Double = 0.0,
        trustLevel: Double = 0.5,
        relationPriority: Double = 0.5,
        vetoSensitivity: Double = 0.5
    ) {
        self.energyReserve = min(1.0, max(0.0, energyReserve))
        self.entropy = min(1.0, max(0.0, entropy))
        self.entropyTolerance = min(1.0, max(0.0, entropyTolerance))
        self.structuralDebt = max(0.0, structuralDebt)
        self.trustLevel = min(1.0, max(0.0, trustLevel))
        self.relationPriority = min(1.0, max(0.0, relationPriority))
        self.vetoSensitivity = min(1.0, max(0.0, vetoSensitivity))
    }
    
    // Beregnet stressnivå
    var distressLevel: Double {
        let exhaustion = 1.0 - energyReserve
        let burden = min(1.0, structuralDebt)
        let insecurity = 1.0 - trustLevel
        let chaos = entropy
        let baseLoad = (exhaustion + burden + chaos) / 3.0
        return min(1.0, max(0.0, baseLoad + insecurity * 0.3))
    }
}
