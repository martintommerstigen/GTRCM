import SwiftUI

struct RondellWheel: View {
    @Binding var level: Int; @Binding var textInput: String; @Binding var isMessageSent: Bool
    @Binding var waveShape: Double; @Binding var wavelength: Double; @Binding var colorNodes: [ColorNode]
    let liveSignalColor: Color; let roomType: Int
    var onSend: () -> Void; var onSwipeReset: () -> Void
    let heights: [CGFloat] = [130, 280, 600]

    var body: some View {
        ZStack(alignment: .bottom) {
            Rectangle().fill(.ultraThinMaterial).clipShape(RoundedCorner(radius: 35, corners: [.topLeft, .topRight]))
                .frame(height: heights[level]).shadow(radius: 20)
            VStack(spacing: 0) {
                ZStack {
                    if level == 1 { KeyboardPanel(textInput: $textInput, isSent: $isMessageSent, liveColor: liveSignalColor, roomType: roomType) }
                    if level == 2 { FeelingsPanel(waveShape: $waveShape, wavelength: $wavelength, colorNodes: $colorNodes) }
                }.frame(maxHeight: .infinity, alignment: .bottom)
                RollingMenu(selectedIndex: $level, liveColor: liveSignalColor).frame(height: 80)
            }.frame(height: heights[level])
        }.animation(.spring(), value: level)
    }
}

struct KeyboardPanel: View {
    @Binding var textInput: String; @Binding var isSent: Bool; let liveColor: Color; let roomType: Int
    var body: some View {
        VStack {
            if roomType == 0 { Text("INGEN LUFT").font(.caption2).bold().foregroundColor(liveColor.opacity(0.4)) }
            TextEditor(text: $textInput).font(.body).foregroundColor(.white).scrollContentBackground(.hidden).frame(height: 140)
                .onChange(of: textInput) { _ in if roomType == 0 { UIImpactFeedbackGenerator(style: .soft).impactOccurred() } }
        }.background(Color.white.opacity(0.05)).cornerRadius(20).padding()
    }
}

struct FeelingsPanel: View {
    @Binding var waveShape: Double; @Binding var wavelength: Double; @Binding var colorNodes: [ColorNode]
    var body: some View {
        VStack {
            MultiColorMap(nodes: $colorNodes).frame(height: 240)
            LabelSlider(label: "BØLGEFORM", value: $waveShape, color: .red)
            LabelSlider(label: "TRYKK", value: $wavelength, color: .white)
        }.padding()
    }
}

struct MultiColorMap: View {
    @Binding var nodes: [ColorNode]
    var body: some View {
        GeometryReader { geo in
            let mapHeight = geo.size.height - 60
            ZStack {
                Color.black.opacity(0.2).cornerRadius(20)
                ForEach($nodes) { $node in
                    Circle().fill(node.color).frame(width: 30, height: 30).position(node.position)
                        .gesture(DragGesture().onChanged { node.position = $0.location })
                }
            }
        }
    }
}

struct RollingMenu: View {
    @Binding var selectedIndex: Int; let liveColor: Color
    var body: some View {
        Text(["HVILE", "TEKST", "FØLELSER"][selectedIndex]).font(.headline).foregroundColor(liveColor)
            .gesture(DragGesture().onEnded { val in
                if val.translation.height > 20 { selectedIndex = max(0, selectedIndex - 1) }
                else if val.translation.height < -20 { selectedIndex = min(2, selectedIndex + 1) }
            })
    }
}

struct LabelSlider: View { let label: String; @Binding var value: Double; let color: Color
    var body: some View { VStack(alignment: .leading) { Text(label).font(.caption2).foregroundColor(color); Slider(value: $value) } } }

struct RoundedCorner: Shape {
    var radius: CGFloat; var corners: UIRectCorner
    func path(in rect: CGRect) -> Path { Path(UIBezierPath(roundedRect: rect, byRoundingCorners: corners, cornerRadii: CGSize(width: radius, height: radius)).cgPath) }
}
