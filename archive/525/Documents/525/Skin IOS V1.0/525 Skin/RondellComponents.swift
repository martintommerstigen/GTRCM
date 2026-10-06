//
//  RondellComponents.swift
//  525 Skin
//
//  Created by Martin Tømmerstigen on 30/01/2026.
//  Updated: HYBRID EDITION (Sliders + Color Field).
//
//  Updated: HYBRID COMPACT (Sliders + Aura Field)
//
import SwiftUI

struct RondellComponents: View {

    @State private var text: String = ""
    @State private var sheetState: RondellSheetState = .expanded

    @Binding var waveform: Double
    @Binding var wavelength: Double
    @Binding var intensity: Double
    @Binding var pulse: Double

    @Binding var colors: [SelectableColor]

    var body: some View {
        RondellSheet(state: $sheetState) {
            VStack(spacing: 18) {

                if sheetState == .expanded {
                    TextField("Si noe…", text: $text)
                        .padding()
                        .background(
                            RoundedRectangle(cornerRadius: 16)
                                .fill(Color.black.opacity(0.4))
                        )
                        .foregroundColor(.white)
                }

                ColorPlane(colors: $colors)
                    .frame(height: 180)

                SliderRow(title: "Waveform", value: $waveform)
                SliderRow(title: "Wavelength", value: $wavelength)
                SliderRow(title: "Intensity", value: $intensity)
                SliderRow(title: "Pulse", value: $pulse)
            }
            .padding(.horizontal, 16)
            .padding(.bottom, 12)
        }
    }
}
