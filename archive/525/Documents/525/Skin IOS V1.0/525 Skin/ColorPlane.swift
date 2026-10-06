//
//  ColorPlane.swift
//  525 Skin
//
//  Created by Martin Tømmerstigen on 10/02/2026.
//
import SwiftUI

struct ColorPlane: View {
    @Binding var colors: [SelectableColor]

    let palette: [Color] = [
        .red, .orange, .yellow, .green,
        .cyan, .blue, .purple, .pink,
        .white, .gray, .black
    ]

    var body: some View {
        GeometryReader { geo in
            ZStack {
                ForEach(palette, id: \.self) { color in
                    Circle()
                        .fill(color)
                        .frame(width: 36, height: 36)
                        .position(randomPosition(in: geo.size))
                        .onTapGesture {
                            toggle(color)
                        }
                }
            }
        }
    }

    private func toggle(_ color: Color) {
        let hex = color.toHex()
        let selectable = SelectableColor(color: color, hex: hex)

        if let index = colors.firstIndex(where: { $0.hex == hex }) {
            colors.remove(at: index)
        } else {
            colors.append(selectable)
        }
    }

    private func randomPosition(in size: CGSize) -> CGPoint {
        CGPoint(
            x: CGFloat.random(in: 20...(size.width - 20)),
            y: CGFloat.random(in: 20...(size.height - 20))
        )
    }
}
