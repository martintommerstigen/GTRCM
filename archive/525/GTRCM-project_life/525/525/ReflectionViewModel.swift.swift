//
//  ReflectionViewModel.swift
//  525
//
//  Created by Martin Tømmerstigen on 26/01/2026.
//
//  Bro mellom beslutningsmotor og UI
//  Leser konsekvenser – tar ingen valg
//

import Foundation
import Combine

@MainActor
public final class ReflectionViewModel: ObservableObject {

    // MARK: - Publisert til UI

    @Published public private(set) var reflections: [ReflectionItem] = []
    @Published public private(set) var isRunning: Bool = false

    // MARK: - Intern tilstand

    private var hasProcessed = false

    // MARK: - Init

    public init() {}

    // MARK: - Motta ferdig ledger fra motoren

    public func processLedgerIfNeeded(_ ledger: ConsequenceLedger) {
        guard !hasProcessed else { return }
        hasProcessed = true

        isRunning = true
        reflections.removeAll()

        reflections = ledger.traces.enumerated().map { index, trace in
            let reflection = ReflectionCore.reflect(from: trace)

            return ReflectionItem(
                step: index + 1,
                summary: reflection.summary,
                rationale: reflection.rationale,
                costs: reflection.costs,
                avoided: reflection.avoided
            )
        }

        isRunning = false
    }

    // MARK: - Reset (ved ny kjøring)

    public func reset() {
        hasProcessed = false
        reflections.removeAll()
        isRunning = false
    }
}
