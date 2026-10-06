//
//  CoreLabView.swift
//  525Backup
//
//  Created by Martin Tømmerstigen on 20/03/2026.
//

import SwiftUI

struct CoreLabView: View {

    @StateObject private var runner: CoreLabRunner

    init() {
        let dynamics = CoreDynamics()
        let wombWorld = WombWorld()                // konkret verden
        let container = WorldContainer(rooms: wombWorld.rooms, entryThreshold: 0.2)// økologisk container

        _runner = StateObject(
            wrappedValue: CoreLabRunner(
                dynamics: dynamics,
                world: container
            )
        )
    }

    var body: some View {

        VStack(spacing: 20) {

            Text("CORE DEVELOPMENT")
                .font(.headline)

            regimeView

            metric("Coherence", runner.observation.coherence)
            metric("Entropy", runner.observation.entropy)
            metric("Integral", runner.observation.integral)
            metric("Reservoir", runner.observation.reservoir)

        }
        .padding()
        .onAppear { runner.start() }
        .onDisappear { runner.stop() }
    }

    private var regimeView: some View {
        Text("Regime: \(regimeLabel(runner.observation.regime))")
            .foregroundColor(colorForRegime(runner.observation.regime))
            .font(.subheadline)
    }

    private func metric(_ title: String, _ value: Double) -> some View {

        VStack(alignment: .leading) {
            Text(title)
                .font(.caption)

            ProgressView(value: value)
        }
    }

    private func colorForRegime(_ regime: CoreRegime) -> Color {

        switch regime {
        case .stable: return .green
        case .metastable: return .orange
        case .unstable: return .red
        case .collapsed: return .gray
        }
    }

    private func regimeLabel(_ regime: CoreRegime) -> String {

        switch regime {
        case .collapsed: return "Collapsed"
        case .unstable: return "Unstable"
        case .metastable: return "Metastable"
        case .stable: return "Stable"
        }
    }
}
