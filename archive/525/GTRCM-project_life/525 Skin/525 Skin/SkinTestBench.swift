//
//  SkinTestBench.swift
//  525 Skin
//
//  Created by Martin Tømmerstigen on 30/01/2026.
//

import SwiftUI

struct SkinTestBench: View {

    @State private var trust = 0.5
    @State private var stress = 0.1
    @State private var entropy = 0.2
    @State private var text = "Test"
    @State private var color: Color = .blue

    var body: some View {
        VStack(spacing: 12) {
            Slider(value: $trust)
            Slider(value: $stress)
            Slider(value: $entropy)
            ColorPicker("Resonans", selection: $color)
        }
        .padding()
    }

    func generateSnapshot() -> CoreSnapshot {
        CoreSnapshot(
            id: UUID(),
            timestamp: Date(),
            state: CoreState(
                trustLevel: trust,
                stressLevel: stress,
                entropy: entropy
            ),
            expression: CoreExpression(
                textContent: text,
                isProcessing: false
            ),
            resonance: ResonanceData(
                dominantColorHex: color.toHex(),
                frequency: entropy
            ),
            connectedNodes: []
        )
    }
}
