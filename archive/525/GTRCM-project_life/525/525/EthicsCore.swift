//
//  EthicsCore.swift
//  525
//
//  Created by Martin Tømmerstigen on 26/01/2026.
//
//  GTRCM – Etikk som koherensport
//

import Foundation

public enum EthicsCore {

    public enum Verdict {
        case allow
        case veto
        case indeterminate
    }

    /// Evaluerer om en overgang er bærekraftig
    public static func evaluate(
        before: SystemState,
        after: SystemState
    ) -> Verdict {

        // 1. Irreversibel skade → veto
        if causesIrreversibleDamage(before: before, after: after) {
            return .veto
        }

        // 2. Kritisk vitalitetstap → veto
        if GTRCMCore.requiresVeto(after) {
            return .veto
        }

        // 3. Stabil koherensforbedring → allow
        if improvesCoherence(before: before, after: after) {
            return .allow
        }

        // 4. Ellers: usikkert
        return .indeterminate
    }

    // MARK: - Fysiske kriterier

    private static func causesIrreversibleDamage(
        before: SystemState,
        after: SystemState
    ) -> Bool {

        let debtIncrease =
            after.structuralDebt > before.structuralDebt

        let coherenceLoss =
            GTRCMCore.coherence(of: after) <
            GTRCMCore.coherence(of: before)

        let entropySpike =
            GTRCMCore.entropy(of: after) -
            GTRCMCore.entropy(of: before) >
            before.entropyTolerance

        return debtIncrease && (coherenceLoss || entropySpike)
    }

    private static func improvesCoherence(
        before: SystemState,
        after: SystemState
    ) -> Bool {

        let deltaCoherence =
            GTRCMCore.coherence(of: after) -
            GTRCMCore.coherence(of: before)

        let deltaEntropy =
            GTRCMCore.entropy(of: after) -
            GTRCMCore.entropy(of: before)

        return deltaCoherence > 0 && deltaEntropy <= 0
    }
}
