//
//  Created by Martin Tømmerstigen on 30/01/2026.
//
//
//  FluidInterfaceView.swift
//  525 Skin
//
//  Hovedgrensesnitt for 525 – kropp, puls og World-tilkobling
//
import SwiftUI

struct FluidInterfaceView: View {

    @StateObject private var core = LocalCore()
    @StateObject private var worldSense = WorldSenseService(ip: "10.0.0.235")

    @State private var textInput = ""
    @State private var selectedColors: [SelectableColor] = []

    @State private var uiWaveform: Double = 0.3
    @State private var uiWavelength: Double = 0.5
    @State private var uiIntensity: Double = 0.6
    @State private var uiPulse: Double = 0.5

    @State private var isFolded = false

    var body: some View {
        ZStack {
            Color.black.ignoresSafeArea()

            VStack(spacing: 0) {

                worldHeader
                    .padding(.top, 12)
                    .padding(.bottom, 8)
                    .allowsHitTesting(false)

                Spacer()

                InteractionLayer(
                    text: $textInput,
                    colors: $selectedColors,
                    waveform: $uiWaveform,
                    wavelength: $uiWavelength,
                    intensity: $uiIntensity,
                    pulse: $uiPulse,
                    isFolded: $isFolded
                )
            }
        }
        .onAppear {
            worldSense.connect()
        }
    }

    private var worldHeader: some View {
        Group {
            if let room = worldSense.activeRoom {
                Text("WORLD · \(room.uppercased())")
                    .foregroundColor(.white.opacity(0.65))
            } else {
                Text("WORLD · —")
                    .foregroundColor(.white.opacity(0.25))
            }
        }
        .font(.system(size: 12, weight: .medium, design: .rounded))
        .tracking(1.2)
        .animation(.easeInOut(duration: 0.3), value: worldSense.activeRoom)
    }
}
