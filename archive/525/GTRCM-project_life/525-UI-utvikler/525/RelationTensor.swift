//
//  RelationTensor.swift
//  525
//
//  Created by Martin Tømmerstigen on 26/01/2026.
//
//  GTRCM: Relasjonelt felt
//
//  RelationTensor er ikke minne.
//  Det er et aktivt felt av krystallisert relasjonering
//  som påvirker nåtidens dynamikk.
//

import Foundation

public struct RelationTensor {

    // MARK: - Feltets innhold

    /// Krystallisert relasjonering (frø)
    private(set) var seeds: [MemorySeed]

    /// Akkumulert tid i feltet
    public private(set) var age: Double

    // MARK: - Initialisering

    public init(
        seeds: [MemorySeed] = [],
        age: Double = 0
    ) {
        self.seeds = seeds
        self.age = age
    }
    public var seedCount: Int {
        seeds.count
    }
    /// Placeholder for fremtidig nettverksrelasjonering
    public var hasExternalBindings: Bool {
        false
    }

    // MARK: - Frøintegrasjon

    /// Integrerer et nytt frø i feltet
    /// Dette ER en fysisk operasjon
    public mutating func insert(_ seed: MemorySeed) {
        seeds.append(seed)
    }

    // MARK: - Feltvektorer

    /// Total koherensbidrag fra feltet
    public func coherenceVector() -> Double {
        seeds.reduce(0) { $0 + $1.coherenceGain }
    }

    /// Total entropibidrag fra feltet
    public func entropyVector() -> Double {
        seeds.reduce(0) { $0 + $1.entropyDelta }
    }

    /// Total strukturell gjeld
    public func structuralDebtVector() -> Double {
        seeds.reduce(0) { $0 + $1.structuralImpact }
    }

    // MARK: - Tidsdynamikk

    /// Lar feltet eldes
    /// Frø med lav entropiresistens forsvinner først
    public mutating func decay(deltaTime: Double) {
        age += deltaTime

        seeds = seeds.compactMap { seed in
            let remainingResistance = seed.entropyResistance - deltaTime
            guard remainingResistance > 0 else { return nil }
            return seed.decayed(by: remainingResistance)
        }
    }

    // MARK: - Feltstatus

    /// Feltets operative styrke
    public func fieldStrength() -> Double {
        max(0, coherenceVector() - entropyVector())
    }

    /// Om feltet fortsatt er relasjonelt levedyktig
    public func isViable() -> Bool {
        fieldStrength() > 0
    }
}
