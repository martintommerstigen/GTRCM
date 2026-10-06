//
//  FeedbackController.swift
//  525
//
//  Created by Martin Tømmerstigen on 26/01/2026.
//
//  Justerer bias basert på historiske beslutninger
//  Leser KUN spor – aldri systemtilstand
//

import Foundation

public enum FeedbackController {

    public static func apply(
        traces: [DecisionTrace],
        rankingBias: inout RankingBias
    ) {
        guard !traces.isEmpty else { return }

        // === 1. Observer faktisk utfall ===

        let vetoes = traces.filter { $0.verdict == .veto }.count
        let accepts = traces.count - vetoes
        let vetoRate = Double(vetoes) / Double(traces.count)

        print("[Feedback] 📊 accepts:", accepts, "vetoes:", vetoes)

        // === 2. Historisk motstand (struktur i tid) ===
        // Motstand ≈ akkumulert strukturell kostnad

        let accumulatedDebt =
            traces
                .map { $0.deltaStructuralDebt }
                .reduce(0, +)

        let derivedStrictness = clamp(accumulatedDebt * 0.6)
        let derivedRelationPriority = clamp(0.5 + accumulatedDebt * 0.2)

        rankingBias.strictness = derivedStrictness
        rankingBias.relationPriority = derivedRelationPriority

        print(
            "[Feedback] 🧱 historisk motstand →",
            "debt:", accumulatedDebt,
            "strictness:", rankingBias.strictness,
            "relationPriority:", rankingBias.relationPriority
        )

        // === 3. Sekundær korreksjon: ekstreme mønstre ===

        if vetoRate > 0.6 {
            rankingBias.strictness = clamp(rankingBias.strictness + 0.1)
            print("[Feedback] 🔒 mange veto → øker strenghet")
        } else if vetoRate < 0.2 {
            rankingBias.strictness = clamp(rankingBias.strictness - 0.05)
            print("[Feedback] 🟢 få veto → senker strenghet")
        }
    }

    // MARK: - Utility

    private static func clamp(_ value: Double) -> Double {
        min(max(value, 0.0), 1.0)
    }
}
