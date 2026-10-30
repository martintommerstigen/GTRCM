import SwiftUI

/// The original 525 colour choices with stable positions: repainting
/// on every Core transition must not randomly move a touch target.
struct ColorPlane: View {
    @Binding var colors: [SelectableColor]

    private let palette: [Color] = [
        .red, .orange, .yellow, .green,
        .cyan, .blue, .purple, .pink,
        .white, .gray, .black
    ]

    private let positions: [CGPoint] = [
        CGPoint(x: 0.12, y: 0.26), CGPoint(x: 0.35, y: 0.13),
        CGPoint(x: 0.58, y: 0.35), CGPoint(x: 0.85, y: 0.16),
        CGPoint(x: 0.20, y: 0.73), CGPoint(x: 0.45, y: 0.67),
        CGPoint(x: 0.71, y: 0.77), CGPoint(x: 0.91, y: 0.58),
        CGPoint(x: 0.04, y: 0.57), CGPoint(x: 0.57, y: 0.93),
        CGPoint(x: 0.79, y: 0.43)
    ]

    var body: some View {
        GeometryReader { geo in
            ZStack {
                RoundedRectangle(cornerRadius: 14)
                    .fill(Color.white.opacity(0.035))

                ForEach(palette.indices, id: \.self) { index in
                    let color = palette[index]
                    let selected = colors.contains(where: { $0.hex == color.toHex() })
                    Circle()
                        .fill(color)
                        .frame(width: selected ? 37 : 29, height: selected ? 37 : 29)
                        .overlay(
                            Circle().strokeBorder(
                                selected ? Color.white : Color.white.opacity(0.15),
                                lineWidth: selected ? 3 : 1
                            )
                        )
                        .position(
                            x: 20 + positions[index].x * max(1, geo.size.width - 40),
                            y: 15 + positions[index].y * max(1, geo.size.height - 30)
                        )
                        .onTapGesture { toggle(color) }
                }
            }
        }
    }

    private func toggle(_ color: Color) {
        let hex = color.toHex()
        if let index = colors.firstIndex(where: { $0.hex == hex }) {
            colors.remove(at: index)
        } else {
            colors.append(SelectableColor(color: color, hex: hex))
        }
    }
}
