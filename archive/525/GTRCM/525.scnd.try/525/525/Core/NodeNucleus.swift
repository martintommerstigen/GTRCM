import SwiftUI
import SwiftData

// NUCLEUS: The Sovereign State Manager
@Observable class NodeNucleus {
    
    // --- IDENTITET ---
    let identity: String = "525"
    let ontogenesisDate = Date()
    var myRole: String = "generalist"
    
    // --- VITALE TEGN ---
    var entropySaturation: Double = 0.0
    var structuralDebt: Double = 0.0
    var isSleeping: Bool = false
    
    // --- SANSENES STATUS ---
    var connectedPeers: Int = 0
    var fieldCoherence: Double = 0.0
    
    // --- PROSESS-STATUS ---
        var currentAction: String? = nil
    
    // MARK: - METABOLISME
    func registerInput(complexity: Int) {
        let cost = Double(complexity) / 10000.0
        entropySaturation += cost
        if entropySaturation > 1.0 { entropySaturation = 1.0 }
    }
    
    // MARK: - METAMORFISK VEDLIKEHOLD (SØVN)
    func initiateSleep() {
        guard entropySaturation > 0.1 else { return }
        print("🌙 Nucleus: Initiating Metamorphic Maintenance...")
        
        withAnimation { isSleeping = true }
        
        // Betaler prisen for å leve (Aldring)
        let maintenanceCost = 0.005 * entropySaturation
        structuralDebt += maintenanceCost
        
        entropySaturation = 0.0
        evaluateViability()
    }
    
    func wakeUp() {
        print("☀️ Nucleus: Systems active. Entropy reset.")
        withAnimation { isSleeping = false }
    }
    
    // MARK: - APOPTOSIS (KONTROLLERT DØD)
    private func evaluateViability() {
        let viability = 1.0 - structuralDebt
        
        if viability < 0.05 {
            print("💀 CRITICAL: Viability failure. Initiating Terminal Metamorphosis.")
            // I full versjon: exit(0)
        }
    }
}
//  Created by Martin Tømmerstigen on 18/01/2026.
//

