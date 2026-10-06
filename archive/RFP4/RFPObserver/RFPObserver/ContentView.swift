//
//  ContentView.swift
//  RFPObserver
//
//  Created by Martin Tømmerstigen on 29/03/2026.
//
import SwiftUI

struct ContentView: View {

    @StateObject var listener = UdpListener()

    var body: some View {

        VStack(spacing: 20) {

            Text("RFP4 OBSERVER")
                .font(.title)

            // STATE
            Text("State: \(listener.state, specifier: "%.3f")")
                .font(.system(size: 28, weight: .bold))

            Text("Packets/sec: \(listener.packetsPerSecond)")

            Divider()

            // CONTROLS
            VStack {

                HStack {
                    Text("Frequency")
                    Slider(value: $listener.frequency, in: 0...50)
                    Text("\(listener.frequency, specifier: "%.2f")")
                }

                HStack {
                    Text("Phase")
                    Slider(value: $listener.phase, in: -3.14...3.14)
                    Text("\(listener.phase, specifier: "%.2f")")
                }

                HStack {
                    Text("Threshold")
                    Slider(value: $listener.threshold, in: 0...1)
                    Text("\(listener.threshold, specifier: "%.2f")")
                }
            }
            .padding()

            Spacer()
        }
        .padding()
        .frame(width: 400, height: 300)
        .onAppear {
            listener.start()
        }
    }
}
