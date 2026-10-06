//
//  SystemState.swift
//  525
//
//
//  Created by Martin Tømmerstigen on 26/01/2026.
//
//  GTRCM: Levende nåtilstand
//  Ikke arkiv. Ikke intensjon.
//  Kun operasjonell bærekraft.
//

import Foundation

// MARK: - SystemState

public struct SystemState: Codable {

    // MARK: - Vitalitet

    public var energyReserve: Double
    public var entropyTolerance: Double
    public var structuralDebt: Double


    // MARK: - Relasjonelle terskler

    public var trustLevel: Double
    public var relationPriority: Double
    public var vetoSensitivity: Double


    // MARK: - Operasjonell selvmodell
    // Strukturelt anker – ikke sannhet – ikke serialisert

    public let selfModel: SelfModel


    // MARK: - Init (normal bruk)

    public init(
        energyReserve: Double = 0.7,
        entropyTolerance: Double = 0.5,
        structuralDebt: Double = 0.0,
        trustLevel: Double = 0.5,
        relationPriority: Double = 0.5,
        vetoSensitivity: Double = 0.5,
        selfModel: SelfModel = .defaultGTRCM()
    ) {
        self.energyReserve = clamp(energyReserve)
        self.entropyTolerance = clamp(entropyTolerance)
        self.structuralDebt = max(0.0, structuralDebt)
        self.trustLevel = clamp(trustLevel)
        self.relationPriority = clamp(relationPriority)
        self.vetoSensitivity = clamp(vetoSensitivity)
        self.selfModel = selfModel
    }


    // MARK: - Codable

    private enum CodingKeys: String, CodingKey {
        case energyReserve
        case entropyTolerance
        case structuralDebt
        case trustLevel
        case relationPriority
        case vetoSensitivity
    }

    public init(from decoder: Decoder) throws {
        let container = try decoder.container(keyedBy: CodingKeys.self)

        self.energyReserve      = try container.decode(Double.self, forKey: .energyReserve)
        self.entropyTolerance   = try container.decode(Double.self, forKey: .entropyTolerance)
        self.structuralDebt     = try container.decode(Double.self, forKey: .structuralDebt)
        self.trustLevel         = try container.decode(Double.self, forKey: .trustLevel)
        self.relationPriority   = try container.decode(Double.self, forKey: .relationPriority)
        self.vetoSensitivity    = try container.decode(Double.self, forKey: .vetoSensitivity)

        // 👇 Viktig: selvmodell gjenopprettes strukturelt
        self.selfModel = .defaultGTRCM()
    }
}


// MARK: - SystemState Logic

public extension SystemState {

    func canAfford(cost: Double, entropy: Double) -> Bool {
        energyReserve > cost && entropy <= entropyTolerance
    }

    mutating func apply(cost: Double, entropy: Double) {
        energyReserve -= cost
        entropyTolerance -= entropy * 0.05
        entropyTolerance = clamp(entropyTolerance)
    }

    func shouldVeto(coherenceDelta: Double) -> Bool {
        let risk = abs(coherenceDelta) * (1.0 + structuralDebt)
        return risk > vetoSensitivity
    }

    mutating func age(by delta: Double) {
        structuralDebt += delta
        energyReserve -= delta * 0.02
        energyReserve = clamp(energyReserve)
    }
}


// MARK: - Utilities (én gang, privat)

@inline(__always)
private func clamp(_ value: Double) -> Double {
    min(1.0, max(0.0, value))
}
