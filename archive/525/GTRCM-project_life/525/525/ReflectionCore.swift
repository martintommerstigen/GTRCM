//
// ReflectionCore.SWIFT
//  525
//
//  Created by Martin Tømmerstigen on 26/01/2026.
//

import Foundation

// MARK: - ReflectionCore
// GTRCM – Refleksjon som kausal forklaring (ikke bevissthet)

public enum ReflectionCore {

    /// Ren, deterministisk refleksjon av én overgang
    public static func reflect(from trace: TransitionTrace) -> Reflection {

        var summary = ""
        var rationale: [String] = []
        var costs: [String] = []
        var avoided: [String] = []

        // 1. Utfallet
        switch trace.verdict {
        case .allow:
            summary = "Handling tillatt. Systemet aksepterte overgangen."
            rationale.append("Overgangen tilfredsstilte gjeldende etiske kriterier.")
        case .block:
            summary = "Handling blokkert. Etisk grense nådd."
            avoided.append("Videre eskalering av systemisk risiko.")
        }

        // 2. Kostnader
        if trace.deltaStructuralDebt > 0 {
            costs.append("Strukturell gjeld økte med \(trace.deltaStructuralDebt).")
        }

        if trace.deltaEnergy != 0 {
            costs.append("Energiendring: \(trace.deltaEnergy).")
        }

        if trace.deltaTrust != 0 {
            costs.append("Tillit endret med \(trace.deltaTrust).")
        }

        // 3. Hendelser
        if trace.seedCreated {
            rationale.append("Et nytt frø ble opprettet.")
        }

        return Reflection(
            step: -1,              // Steg eies av Ledger, ikke Trace
            summary: summary,
            rationale: rationale,
            costs: costs,
            avoided: avoided
        )
    }
}
