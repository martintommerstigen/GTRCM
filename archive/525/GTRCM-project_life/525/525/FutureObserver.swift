//
//  FutureObserver.swift
//  525
//
//  Created by Martin Tømmerstigen on 26/01/2026.
//

import Foundation

/// Observerer systemets faktiske overgangsspor.
/// Har ingen beslutningsmyndighet.
/// Brukes kun til innsikt, logging og analyse.
public final class FutureObserver {

    // MARK: - Lagret observasjon

    private(set) var traces: [TransitionTrace] = []

    // MARK: - Mottak

    public func record(_ trace: TransitionTrace) {
        traces.append(trace)
        log(trace)
    }

    // MARK: - Analyse (enkle, men viktige)

    /// Andel blokkerte overganger
    public var blockRate: Double {
        guard !traces.isEmpty else { return 0 }
        let blocks = traces.filter { $0.verdict == .block }.count
        return Double(blocks) / Double(traces.count)
    }

    /// Andel overganger som skapte irreversible frø
    public var seedCreationRate: Double {
        guard !traces.isEmpty else { return 0 }
        let seeds = traces.filter { $0.seedCreated }.count
        return Double(seeds) / Double(traces.count)
    }

    // MARK: - Konsollobservasjon

    private func log(_ trace: TransitionTrace) {
        print("[Observer] 📊 Transition registrert")
        print("  verdict:", trace.verdict)
        print("  Δenergy:", trace.deltaEnergy)
        print("  Δtrust:", trace.deltaTrust)
        print("  Δdebt:", trace.deltaStructuralDebt)
        print("  seedCreated:", trace.seedCreated)
    }
}
