//
// ConsequenceLedger.swift
//  525
//
//  Created by Martin Tømmerstigen on 26/01/2026.
//

import Foundation

public final class ConsequenceLedger {

    public private(set) var step: Int = 0
    public private(set) var structuralDebt: Double = 0.0
    public private(set) var traces: [TransitionTrace] = []

    public init() {}

    public func record(trace: TransitionTrace) {
        step += 1
        structuralDebt += trace.deltaStructuralDebt
        traces.append(trace)

        print(
            "[Ledger] 🧾 steg:", step,
            "| verdict:", trace.verdict,
            "| structuralDebt:", structuralDebt
        )
    }

    public func reset() {
        step = 0
        structuralDebt = 0
        traces.removeAll()
    }
}
