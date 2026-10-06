//
//  SkinTestBench.swift
//  525 Skin
//
//  Created by Martin Tømmerstigen on 30/01/2026.
//
import SwiftUI

struct SkinTestBench: View {
    
    // MARK: - Manuelle Kontroller (Lab-variabler)
    @State private var trust: Double = 0.5
    @State private var stress: Double = 0.1
    @State private var entropy: Double = 0.2
    
    // Simulerte tilstander
    @State private var textContent: String = "Test-melding fra Lab"
    @State private var dominantColor: Color = .blue
    
    var body: some View {
        ZStack {
            // 1. DET VI TESTER (Bakgrunnen)
            FluidBackground(
                snapshot: generateSnapshot(),
                signalColor: dominantColor,
                intensity: 0.8,
                pulse: 0.5
            )
            .edgesIgnoringSafeArea(.all)
            
            // 2. KONTROLLPANEL (Lab-instrumenter)
            VStack {
                Spacer()
                
                VStack(spacing: 20) {
                    
                    // Header
                    Text("SKIN CALIBRATION LAB (GTRCM v2)")
                        .font(.caption)
                        .bold()
                        .foregroundColor(.gray)
                    
                    // Sliders
                    ControlRow(label: "TRUST (Clarity)", value: $trust, color: .green)
                    ControlRow(label: "STRESS (Jitter)", value: $stress, color: .red)
                    ControlRow(label: "ENTROPY (Pulse)", value: $entropy, color: .purple)
                    
                    // Fargevelger for test
                    ColorPicker("Dominant Resonance", selection: $dominantColor)
                        .font(.caption)
                        .foregroundColor(.white)
                    
                    // Scenarios (Hurtigknapper)
                    ScrollView(.horizontal, showsIndicators: false) {
                        HStack(spacing: 15) {
                            ScenarioButton("Zen", t: 1.0, s: 0.0, e: 0.1)
                            ScenarioButton("Panic", t: 0.2, s: 0.9, e: 0.8)
                            ScenarioButton("Learning", t: 0.8, s: 0.2, e: 0.5)
                        }
                    }
                    .padding(.vertical)
                }
                .padding()
                .background(Color.black.opacity(0.85))
                .cornerRadius(20)
                .padding()
            }
        }
    }
    
    // MARK: - Snapshot Generator (Synthesizer)
    
    func generateSnapshot() -> CoreSnapshot {
        return CoreSnapshot(
            timestamp: Date(),
            state: CoreState(trustLevel: trust, stressLevel: stress, entropy: entropy),
            expression: CoreExpression(textContent: textContent, isProcessing: false),
            resonance: ResonanceData(dominantColorHex: dominantColor.toHex(), frequency: entropy),
            connectedNodes: [] // <-- FIKSET HER
        )
    }
    
    // MARK: - Hjelpefunksjoner
    
    func ScenarioButton(_ title: String, t: Double, s: Double, e: Double) -> some View {
        Button(action: {
            withAnimation {
                self.trust = t
                self.stress = s
                self.entropy = e
            }
        }) {
            Text(title)
                .font(.caption)
                .bold()
                .padding(.horizontal, 12)
                .padding(.vertical, 8)
                .background(Color.white.opacity(0.2))
                .cornerRadius(8)
                .foregroundColor(.white)
        }
    }
}

struct ControlRow: View {
    let label: String
    @Binding var value: Double
    let color: Color
    
    var body: some View {
        VStack(alignment: .leading, spacing: 5) {
            HStack {
                Text(label).font(.caption2).foregroundColor(color)
                Spacer()
                Text(String(format: "%.2f", value)).font(.caption2).foregroundColor(.gray)
            }
            Slider(value: $value, in: 0...1)
                .accentColor(color)
        }
    }
}
