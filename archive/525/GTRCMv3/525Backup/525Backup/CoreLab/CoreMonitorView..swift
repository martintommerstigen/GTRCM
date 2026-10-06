//
//  CoreMonitorView..swift
//  525Backup
//
//  Created by Martin Tømmerstigen on 20/03/2026.
//



import SwiftUI

struct CoreMonitorView: View {

    @ObservedObject var runner: CoreLabRunner

    var body: some View {

        VStack(spacing: 14) {

            Text("CORE STATUS")
                .font(.headline)

            metric("Energy", runner.observation.reservoir)
            metric("Coherence", runner.observation.coherence)
            metric("Entropy", runner.observation.entropy)
            metric("Integral", runner.observation.integral)
            metric("Entropy", runner.observation.entropy)
            regimeView
        }
        .padding()
    }

    private func metric(_ title: String, _ value: Double) -> some View {
        VStack(alignment: .leading) {
            Text(title)
                .font(.caption)

            ProgressView(value: value)
        }
    }

    private var regimeView: some View {

        VStack {
            Text("Regime")
                .font(.caption)

            Text(label(for: runner.observation.regime))
                .foregroundColor(color(for: runner.observation.regime))
                .font(.subheadline)
        }
    }

    private func label(for regime: CoreRegime) -> String {
        switch regime {
        case .stable: return "Stable"
        case .metastable: return "Metastable"
        case .unstable: return "Unstable"
        case .collapsed: return "Collapsed"
        }
    }

    private func color(for regime: CoreRegime) -> Color {
        switch regime {
        case .stable: return .green
        case .metastable: return .orange
        case .unstable: return .red
        case .collapsed: return .gray
        }
    }
}
