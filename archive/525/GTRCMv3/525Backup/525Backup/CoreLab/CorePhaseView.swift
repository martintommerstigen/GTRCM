//
//  CorePhaseView.swift
//  525Backup
//
//  Created by Martin Tømmerstigen on 20/03/2026.
//

import SwiftUI

struct CorePhaseView: View {

    @ObservedObject var runner: CoreLabRunner

    @State private var coherenceTrace: [Double] = []
    @State private var entropyTrace: [Double] = []
    @State private var energyTrace: [Double] = []

    private let maxPoints = 120

    var body: some View {

        VStack(alignment: .leading, spacing: 16) {

            Text("PHASE DYNAMICS")
                .font(.headline)

            phaseGraph(
                title: "Coherence",
                values: coherenceTrace,
                color: .blue
            )

            phaseGraph(
                title: "Entropy",
                values: entropyTrace,
                color: .orange
            )

            phaseGraph(
                title: "Energy",
                values: energyTrace,
                color: .green
            )
        }
        .onReceive(runner.$observation) { obs in
            append(obs)
        }
    }

    private func append(_ obs: CoreFieldObservation) {

        coherenceTrace.append(obs.coherence)
        entropyTrace.append(obs.entropy)
        energyTrace.append(obs.reservoir)

        trim(&coherenceTrace)
        trim(&entropyTrace)
        trim(&energyTrace)
    }

    private func trim(_ array: inout [Double]) {
        if array.count > maxPoints {
            array.removeFirst()
        }
    }

    private func phaseGraph(
        title: String,
        values: [Double],
        color: Color
    ) -> some View {

        VStack(alignment: .leading) {

            Text(title)
                .font(.caption)

            GeometryReader { geo in
                Path { path in

                    guard values.count > 1 else { return }

                    let stepX = geo.size.width / CGFloat(max(values.count - 1, 1))

                    for (i, v) in values.enumerated() {

                        let x = CGFloat(i) * stepX
                        let y = geo.size.height * (1 - CGFloat(v))

                        if i == 0 {
                            path.move(to: CGPoint(x: x, y: y))
                        } else {
                            path.addLine(to: CGPoint(x: x, y: y))
                        }
                    }
                }
                .stroke(color, lineWidth: 2)
            }
            .frame(height: 60)
        }
    }
}
