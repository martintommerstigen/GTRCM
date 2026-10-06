//
// DecisionLoop.swift
//  525
//
//  Created by Martin Tømmerstigen on 26/01/2026.
//
import Foundation

public struct DecisionLoop {

    public var strictness: Double
    public var relationPriority: Double
    public let ledger: ConsequenceLedger

    public init(
        strictness: Double,
        relationPriority: Double,
        ledger: ConsequenceLedger
    ) {
        self.strictness = strictness
        self.relationPriority = relationPriority
        self.ledger = ledger
    }

    public mutating func stepOnce(
        futures: [PossibleFuture]
    ) -> TransitionTrace {

        let scored = futures.map {
            (
                $0,
                FutureRanking.score(
                    future: $0,
                    strictness: strictness,
                    relationPriority: relationPriority,
                    ledger: ledger
                )
            )
        }

        guard let best = scored.max(by: { $0.1 < $1.1 }),
              best.1 >= 0
        else {
            return TransitionTrace(
                verdict: .block,
                deltaEnergy: 0,
                deltaTrust: 0,
                deltaStructuralDebt: 0,
                seedCreated: false
            )
        }

        return TransitionTrace(
            verdict: .allow,
            deltaEnergy: 0.02,
            deltaTrust: 0.01,
            deltaStructuralDebt: 0.02,
            seedCreated: true
        )
    }
}
