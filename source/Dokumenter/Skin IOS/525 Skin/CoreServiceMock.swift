//
//  CoreServiceMock.swift
//  525 Skin
//
//  Created by Martin Tømmerstigen on 30/01/2026.
//
import SwiftUI
import Combine

// Definerer hva Skin trenger av Core
protocol CoreServiceProtocol {
    var currentSnapshot: CoreSnapshot { get }
    func sendInput(_ input: GuardianInput)
}

// En "Falsk" Core som kjører lokalt i Skin-appen for testing
class MockCoreService: ObservableObject, CoreServiceProtocol {
    
    @Published var currentSnapshot: CoreSnapshot
    
    private var timer: AnyCancellable?
    
    init() {
        // Start-tilstand
        self.currentSnapshot = CoreSnapshot(
            timestamp: Date(),
            state: CoreState(trustLevel: 0.5, stressLevel: 0.1, entropy: 0.2),
            expression: CoreExpression(textContent: "Venter på signal...", isProcessing: false),
            resonance: ResonanceData(dominantColorHex: "#0000FF", frequency: 0.5),
            connectedNodes: [] // <-- FIKSET
        )
        
        // Simulerer at Core "lever" og sender snapshots hvert 3. sekund
        timer = Timer.publish(every: 3.0, on: .main, in: .common).autoconnect().sink { _ in
            self.simulateCoreThinking()
        }
    }
    
    func sendInput(_ input: GuardianInput) {
        print("📤 SKIN -> CORE: Sender pakke av type \(input.type.rawValue)")
        
        if let signal = input.signalData {
            print("   Wave: \(signal.waveShape) | Colors: \(signal.activeColorHexes.count)")
        }
        if let text = input.manifestationText {
            print("   Text: '\(text)'")
            
            // Simuler at Core svarer på teksten din etter litt tid
            DispatchQueue.main.asyncAfter(deadline: .now() + 1.5) {
                self.updateSnapshotText("Jeg mottok: \"\(text)\". Resonansen endres.")
            }
        }
    }
    
    private func simulateCoreThinking() {
        // Her kan vi legge inn logikk som endrer snapshotet litt tilfeldig
        let randomStress = Double.random(in: 0.0...0.2)
        
        self.currentSnapshot = CoreSnapshot(
            timestamp: Date(),
            state: CoreState(trustLevel: 0.8, stressLevel: randomStress, entropy: 0.3),
            expression: self.currentSnapshot.expression, // Behold tekst
            resonance: self.currentSnapshot.resonance,   // Behold farge
            connectedNodes: [] // <-- FIKSET
        )
    }
    
    private func updateSnapshotText(_ text: String) {
        let newSnapshot = CoreSnapshot(
            timestamp: Date(),
            state: self.currentSnapshot.state,
            expression: CoreExpression(textContent: text, isProcessing: false),
            resonance: self.currentSnapshot.resonance,
            connectedNodes: [] // <-- FIKSET
        )
        withAnimation {
            self.currentSnapshot = newSnapshot
        }
    }
}
