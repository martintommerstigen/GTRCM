//
//  SeedCompressor.swift
//  525
//
//  Created by Martin Tømmerstigen on 26/01/2026.
//
//  GTRCM: Etisk frøkomprimering
//
//  SeedCompressor avgjør hva som er verdt å ta med videre
//  når et system har relasjonert.
//
//  Ikke som hukommelse.
//  Ikke som narrativ.
//  Kun som struktur.
//


import Foundation

// MARK: - SeedCompressor

public enum SeedCompressor {

    /// Komprimerer en overgang mellom to systemtilstander
    /// til et MemorySeed dersom overgangen er strukturelt verdifull.
    ///
    /// - Parameters:
    ///   - initial: Systemets tilstand før relasjonering
    ///   - final:   Systemets tilstand etter relasjonering
    ///
    /// - Returns:
    ///   MemorySeed dersom erfaringen øker systemisk koherens
    ///   uten å være systemtruende, ellers nil.
    public static func compress(
        from initial: SystemState,
        to final: SystemState
    ) -> MemorySeed? {

        // MARK: 1. Differanser (det eneste som teller)

        let deltaCoherence =
            GTRCMCore.coherence(of: final)
            - GTRCMCore.coherence(of: initial)

        let deltaEntropy =
            GTRCMCore.entropy(of: final)
            - GTRCMCore.entropy(of: initial)

        let deltaStructuralDebt =
            final.structuralDebt - initial.structuralDebt

        // MARK: 2. Hard etisk fysikk (ingen tolkning)

        guard GTRCMCore.ethicalGate(
            before: initial,
            after: final
        ) else {
            return nil
        }

        // MARK: 3. Relevansfilter
        // Vi forkaster erfaringer som ikke flytter struktur

        guard deltaCoherence > 0 || deltaStructuralDebt != 0 else {
            return nil
        }

        // MARK: 4. Entropiresistens
        // Hvor godt frøet tåler fremtidig støy

        let entropyResistance: Double = {
            if deltaEntropy <= 0 {
                return 1.0
            }
            let tolerance = max(initial.entropyTolerance, 0.0001)
            return max(0, min(1.0, 1.0 - (deltaEntropy / tolerance)))
        }()

        // MARK: 5. Vekting
        // Hvor sterkt frøet bør påvirke fremtidig relasjonering

        let weight = max(
            0,
            GTRCMCore.fieldQuality(of: final)
            * entropyResistance
        )

        // MARK: 6. Frøkonstruksjon (krystallisering)

        return MemorySeed(
            coherenceGain: deltaCoherence,
            entropyDelta: deltaEntropy,
            structuralImpact: max(0, deltaStructuralDebt),
            entropyResistance: entropyResistance,
            weight: weight
        )
    }
}
