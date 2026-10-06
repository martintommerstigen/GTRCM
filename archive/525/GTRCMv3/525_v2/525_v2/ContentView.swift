//
//  ContentView.swift
//  525_v2
//
//  Created by Martin Tømmerstigen on 21/03/2026.
//

//
//  ContentView.swift
//  525_v2
//
import SwiftUI

struct ContentView: View {

    @StateObject private var holder = AppHolder()

    var body: some View {
        ZStack {
            Color.black.ignoresSafeArea()

            VStack(spacing: 20) {

                Text("525")
                    .font(.largeTitle)
                    .foregroundColor(.white)

                VStack(spacing: 8) {
                    Text("Nodes: \(holder.context.field.nodes.count)")
                    Text("Clusters: \(holder.context.detector.detect(field: holder.context.field, threshold: holder.config.clusterThreshold).count)")
                }
                .foregroundColor(.white)

                Divider()
                    .background(Color.white.opacity(0.2))

                HStack(spacing: 20) {

                    Button("Inject Pulse") {
                        injectPulse()
                    }

                    Button("Emit Field") {
                        emit()
                    }
                }
                .buttonStyle(.borderedProminent)
            }
            .padding()
        }
        .onAppear {
            holder.start()
        }
    }

    // -------------------------------------
    // ACTIONS
    // -------------------------------------

    private func injectPulse() {
        guard !holder.context.field.nodes.isEmpty else { return }

        let tensor = Core_Tensor([1,0,0,0,0,0])
        holder.context.skinInterface.inject(nodeIndex: 0, tensor: tensor)
    }

    private func emit() {
        holder.context.skinOutput.publish(field: holder.context.field)
    }
}
