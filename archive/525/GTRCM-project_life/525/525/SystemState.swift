//
//  SystemState.swift
//  525
//
//  Created by Martin Tømmerstigen on 26/01/2026.
//
//  GTRCM: Levende nåtilstand
//  Ikke arkiv. Ikke intensjon.
//  Kun operasjonell bærekraft.
//
import Foundation

// MARK: - SystemState (Core Compatible)

public struct SystemState: Codable, Sendable {

    // MARK: - Vitalitet
    public var energyReserve: Double
    public var entropy: Double          // <-- Denne manglet!
    public var entropyTolerance: Double
    public var structuralDebt: Double

    // MARK: - Relasjonelle terskler
    public var trustLevel: Double
    public var relationPriority: Double
    public var vetoSensitivity: Double

    // MARK: - Init
    public init(
        energyReserve: Double = 0.7,
        entropy: Double = 0.0,          // <-- Default verdi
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
}

// Enkle hjelpere for Core
public extension SystemState {
    /// Beregnet indre belastning (0.0 – 1.0)
    var distressLevel: Double {
        let exhaustion = 1.0 - energyReserve
        let burden = min(1.0, structuralDebt)
        let insecurity = 1.0 - trustLevel
        let chaos = entropy

        let baseLoad = (exhaustion + burden + chaos) / 3.0
        return min(1.0, max(0.0, baseLoad + insecurity * 0.3))
    }

    /// Operasjonell indikator
    var isCrying: Bool {
        return distressLevel > 0.7
    }
}
