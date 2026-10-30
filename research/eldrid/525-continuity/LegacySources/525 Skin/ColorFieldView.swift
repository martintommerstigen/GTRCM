//
//  ColorFieldView.swift
//  525 Skin
//
//  Created by Martin Tømmerstigen on 10/02/2026.
//
import SwiftUI

struct ColorFieldView: View {

    @Binding var colors: [Color]

    var body: some View {
        GeometryReader { geo in
            ZStack {

                // Hue (X-axis)
                LinearGradient(
                    colors: stride(from: 0.0, through: 1.0, by: 0.05).map {
                        Color(hue: $0, saturation: 1, brightness: 1)
                    },
                    startPoint: .leading,
                    endPoint: .trailing
                )

                // White overlay (top)
                LinearGradient(
                    colors: [Color.white, Color.clear],
                    startPoint: .top,
                    endPoint: .center
                )

                // Black overlay (bottom)
                LinearGradient(
                    colors: [Color.clear, Color.black],
                    startPoint: .center,
                    endPoint: .bottom
                )

                // Active colors
                ForEach(colors.indices, id: \.self) { index in
                    Circle()
                        .fill(colors[index])
                        .frame(width: 24, height: 24)
                        .position(randomPosition(in: geo.size))
                        .gesture(
                            DragGesture()
                                .onEnded { value in
                                    if !geo.frame(in: .local).contains(value.location) {
                                        colors.remove(at: index)
                                    }
                                }
                        )
                }
            }
            .cornerRadius(16)
            .gesture(
                DragGesture(minimumDistance: 0)
                    .onEnded { value in
                        let x = min(max(value.location.x / geo.size.width, 0), 1)
                        let y = min(max(value.location.y / geo.size.height, 0), 1)

                        let brightness = 1 - y
                        let saturation = y < 0.5 ? y * 2 : (1 - y) * 2

                        colors.append(
                            Color(
                                hue: x,
                                saturation: saturation,
                                brightness: brightness
                            )
                        )
                    }
            )
        }
    }

    private func randomPosition(in size: CGSize) -> CGPoint {
        CGPoint(
            x: CGFloat.random(in: 24...(size.width - 24)),
            y: CGFloat.random(in: 24...(size.height - 24))
        )
    }
}
