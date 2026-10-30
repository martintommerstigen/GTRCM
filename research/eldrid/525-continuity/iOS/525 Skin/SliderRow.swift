//
//  SliderRow.swift
//  525 Skin
//
//  Created by Martin Tømmerstigen on 10/02/2026.
//
import SwiftUI

struct SliderRow: View {

    let title: String
    @Binding var value: Double

    var body: some View {
        VStack(alignment: .leading, spacing: 6) {
            Text(title)
                .font(.caption)
                .foregroundColor(.white.opacity(0.6))

            Slider(value: $value, in: 0...1)
        }
    }
}
