//
//  InteractionLayer.swift
//  525 Skin
//
//  Created by Martin Tømmerstigen on 10/02/2026.
//
import SwiftUI

struct InteractionLayer: View {
    @Binding var text: String
    @Binding var colors: [SelectableColor]

    @Binding var waveform: Double
    @Binding var wavelength: Double
    @Binding var intensity: Double
    @Binding var pulse: Double

    @Binding var isFolded: Bool

    var body: some View {
        RondellComponents(
            waveform: $waveform,
            wavelength: $wavelength,
            intensity: $intensity,
            pulse: $pulse,
            colors: $colors
        )
    }
}
