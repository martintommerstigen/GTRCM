//
//  MemorySeed.swift
//  525
//
//  GTRCM: Krystallisert relasjonering
//  Ikke minne. Ikke arkiv. Strukturell effekt.
//
//  Created by Martin Tømmerstigen on 21/01/2026.
//

import Foundation

/// Et MemorySeed representerer en komprimert erfaring
/// som har strukturell effekt på fremtidige relasjoneringer.
public struct MemorySeed: Identifiable, Codable {

    // MARK: - Identitet

    public let id: UUID
    public let timestamp: Date

    // MARK: - Strukturelle bidrag

    /// Positiv eller negativ endring i koherens
    public let coherenceGain: Double

    /// Endring i entropisk belastning
    public let entropyDelta: Double

    /// Irreversibel strukturell kostnad
    /// ≥ 0, monoton
    public let structuralImpact: Double

    /// Hvor motstandsdyktig frøet er mot entropisk forfall
    /// Høy verdi = varer lenge
    public let entropyResistance: Double

    /// Relativ betydning i feltet
    public let weight: Double

    // MARK: - Init

    public init(
        coherenceGain: Double,
        entropyDelta: Double,
        structuralImpact: Double,
        entropyResistance: Double,
        weight: Double,
        timestamp: Date = Date()
    ) {
        self.id = UUID()
        self.timestamp = timestamp
        self.coherenceGain = coherenceGain
        self.entropyDelta = entropyDelta
        self.structuralImpact = max(0, structuralImpact)
        self.entropyResistance = max(0, entropyResistance)
        self.weight = max(0, weight)
    }

    // MARK: - Tidsdynamikk

    /// Returnerer et nytt frø etter entropisk forfall
    /// Dersom motstanden er brukt opp → nil
    public func decayed(by amount: Double) -> MemorySeed? {
        let remainingResistance = entropyResistance - amount
        guard remainingResistance > 0 else { return nil }

        return MemorySeed(
            coherenceGain: coherenceGain,
            entropyDelta: entropyDelta,
            structuralImpact: structuralImpact,
            entropyResistance: remainingResistance,
            weight: weight,
            timestamp: timestamp
        )
    }
}
