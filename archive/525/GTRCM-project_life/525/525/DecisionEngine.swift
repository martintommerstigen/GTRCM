//
//  DecisionEngine.swift
//  525
//
//  Created by Martin Tømmerstigen on 26/01/2026.
//

import Foundation

public struct DecisionEngine {

    public let maxSteps: Int

    public init(maxSteps: Int) {
        self.maxSteps = maxSteps
    }

    public func run() {

        print("[Engine] 🚀 Starter beslutningsmotor")
        print("[Engine] 🔢 Maks steg:", maxSteps)

        let ledger = ConsequenceLedger()

        var loop = DecisionLoop(
            strictness: 0.5,
            relationPriority: 0.5,
            ledger: ledger
        )

        // 🔹 Starttilstand (må finnes)
        var state = SystemState()

        // 🔹 Handlingsrom
        let actions = SystemAction.basicSet

        for step in 1...maxSteps {
            print("\n[Engine] ⏱ Steg", step)

            // 1. Generer mulige fremtider
            let futures = FutureGenerator.generate(
                from: state,
                actions: actions
            )

            // 2. Velg og utfør ett steg
            let trace = loop.stepOnce(futures: futures)
            ledger.record(trace: trace)

            // 3. Avbryt ved blokkering
            if trace.verdict == TransitionTrace.Verdict.block {
                print("[Engine] ⛔ BLOCK ved steg \(step)")
                return
            }

            // 4. Oppdater systemtilstand (midlertidig enkel)
            state.energyReserve += trace.deltaEnergy
            state.trustLevel += trace.deltaTrust
            state.structuralDebt += trace.deltaStructuralDebt
        }

        print("[Engine] ■ Ferdig")
    }
}
