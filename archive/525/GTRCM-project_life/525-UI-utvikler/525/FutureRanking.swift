//
// FutureRanking.swift
//  525
//
//  Created by Martin Tømmerstigen on 26/01/2026.
//

import Foundation

public enum FutureRanking {

    public static func score(
        future: PossibleFuture,
        strictness: Double,
        relationPriority: Double,
        ledger: ConsequenceLedger
    ) -> Double {

        let base =
            future.utility
            + future.relation * relationPriority

        let riskPenalty =
            (future.risk
            + future.irreversibility
            + future.resistance)
            * strictness

        let debtPenalty =
            ledger.structuralDebt * strictness

        let score = base - riskPenalty - debtPenalty

        print(
            "[Ranking]",
            "utility:", future.utility,
            "risk:", future.risk,
            "irreversibility:", future.irreversibility,
            "resistance:", future.resistance,
            "debt:", ledger.structuralDebt,
            "score:", score
        )

        return score
    }
}
