//
//  LocalCore.swift
//  525 Skin
//
//  Created by Martin Tømmerstigen on 09/02/2026.
//
import Foundation
import Combine

@MainActor
final class LocalCore: ObservableObject {

    // Publisert sanntidsbilde
    @Published var currentSnapshot: CoreSnapshot

    // Intern tilstand
    private var state: CoreState
    private var expression: CoreExpression
    private var resonance: ResonanceData

    private var cancellables = Set<AnyCancellable>()

    init() {
        self.state = CoreState(
            trustLevel: 0.5,
            stressLevel: 0.1,
            entropy: 0.1
        )

        self.expression = CoreExpression(
            textContent: "",
            isProcessing: false
        )

        self.resonance = ResonanceData(
            dominantColorHex: "#000000",
            frequency: 0.1
        )

        self.currentSnapshot = CoreSnapshot(
            timestamp: Date(),
            state: state,
            expression: expression,
            resonance: resonance,
            connectedNodes: []
        )

        startMetabolism()
    }

    // MARK: - Metabolisme

    private func startMetabolism() {
        Timer.publish(every: 0.1, on: .main, in: .common)
            .autoconnect()
            .sink { [weak self] _ in
                self?.tick()
            }
            .store(in: &cancellables)
    }

    private func tick() {
        // Lett naturlig drift
        state.entropy = min(1.0, state.entropy + 0.001)

        publishSnapshot()
    }

    // MARK: - Input

    func receiveInput(
        text: String?,
        entropy: Double,
        pulse: Double,
        colors: [String]
    ) {
        expression.textContent = text ?? ""
        expression.isProcessing = true

        state.entropy = entropy
        resonance.frequency = pulse
        resonance.dominantColorHex = colors.first ?? "#000000"

        publishSnapshot()

        expression.isProcessing = false
    }

    private func publishSnapshot() {
        currentSnapshot = CoreSnapshot(
            timestamp: Date(),
            state: state,
            expression: expression,
            resonance: resonance,
            connectedNodes: []
        )
    }
}
