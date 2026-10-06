import SwiftUI

// MARK: - COLOR HEX EXTENSION
extension Color {
    init(hex: String) {
        let hex = hex.trimmingCharacters(in: CharacterSet.alphanumerics.inverted)
        var int: UInt64 = 0
        Scanner(string: hex).scanHexInt64(&int)
        let a, r, g, b: UInt64
        switch hex.count {
        case 3: (a, r, g, b) = (255, (int >> 8) * 17, (int >> 4 & 0xF) * 17, (int & 0xF) * 17)
        case 6: (a, r, g, b) = (255, int >> 16, int >> 8 & 0xFF, int & 0xFF)
        default: (a, r, g, b) = (1, 1, 1, 0)
        }
        self.init(.sRGB, red: Double(r) / 255, green: Double(g) / 255, blue: Double(b) / 255, opacity: Double(a) / 255)
    }
}

struct FluidBackground: View {
    let snapshot: CoreSnapshot
    let signalColor: Color
    let intensity: Double
    let pulse: Double
    
    var body: some View {
        let isSleeping = snapshot.expression.isProcessing || snapshot.expression.textContent == "..."
        ZStack {
            Color.black.edgesIgnoringSafeArea(.all)
            if isSleeping {
                RadialGradient(gradient: Gradient(colors: [Color(hex: "#1A0033").opacity(0.3), .clear]), center: .center, startRadius: 10, endRadius: 300)
            } else {
                Color(hex: snapshot.resonance.dominantColorHex).opacity(0.4).edgesIgnoringSafeArea(.all)
                signalColor.opacity(intensity * 0.5).blur(radius: 50)
            }
        }
    }
}
