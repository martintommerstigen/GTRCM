//
//  CoreServiceMock.swift
//  525 Skin
//
//  Created by Martin Tømmerstigen on 30/01/2026.
//
import Foundation
import Combine

protocol CoreServiceProtocol {
    var currentSnapshot: CoreSnapshot { get }
    func sendInput(_ input: GuardianInput)
}

final class MockCoreService: ObservableObject, CoreServiceProtocol {

    @Published var currentSnapshot: CoreSnapshot = .initial
    private var timer: AnyCancellable?

    init() {
        timer = Timer
            .publish(every: 3.0, on: .main, in: .common)
            .autoconnect()
            .sink { _ in self.simulateCoreThinking() }
    }

    func sendInput(_ input: GuardianInput) {
        print("📤 SKIN → CORE | \(input.type.rawValue)")

        if let signal = input.signalData {
            print("   bølge: \(signal.waveShape) | farger: \(signal.activeColorHexes.count)")
        }

        if let text = input.manifestationText {
            DispatchQueue.main.asyncAfter(deadline: .now() + 1.2) {
                self.currentSnapshot = CoreSnapshot(
                    timestamp: Date(),
                    state: self.currentSnapshot.state,
                    expression: CoreExpression(
                        textContent: "Mottok: \(text)",
                        isProcessing: false
                    ),
                    resonance: self.currentSnapshot.resonance,
                    connectedNodes: []
                )
            }
        }
    }

    private func simulateCoreThinking() {
        currentSnapshot = CoreSnapshot(
            timestamp: Date(),
            state: CoreState(
                trustLevel: 0.7,
                stressLevel: Double.random(in: 0.0...0.2),
                entropy: 0.3
            ),
            expression: currentSnapshot.expression,
            resonance: currentSnapshot.resonance,
            connectedNodes: []
        )
    }
}
