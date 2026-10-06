//
//  RondellComponents.swift
//  525 Skin
//
//  Created by Martin Tømmerstigen on 30/01/2026.
//
import SwiftUI

// GLOBAL DATAMODELL
struct ColorNode: Identifiable, Equatable {
    let id = UUID()
    var position: CGPoint
    var color: Color
}

// MARK: - 1. Selve Hjulet
struct RondellWheel: View {
    @Binding var level: Int
    @Binding var textInput: String
    @Binding var isMessageSent: Bool
    @Binding var waveShape: Double
    @Binding var wavelength: Double
    @Binding var colorNodes: [ColorNode]
    
    let liveSignalColor: Color
    var onSend: () -> Void
    var onSwipeReset: () -> Void
    
    let heights: [CGFloat] = [130, 280, 600]
    
    var body: some View {
        GeometryReader { geo in
            let currentHeight = heights[level]
            ZStack(alignment: .bottom) {
                // Glass Bakgrunn
                Rectangle()
                    .fill(.ultraThinMaterial)
                    .opacity(level == 0 ? 0.6 : 0.95)
                    .clipShape(RoundedCorner(radius: 35, corners: [.topLeft, .topRight]))
                    .edgesIgnoringSafeArea(.bottom)
                    .frame(height: currentHeight)
                    .shadow(color: Color.black.opacity(0.3), radius: 20, x: 0, y: -5)
                
                VStack(spacing: 0) {
                    // INNHOLD
                    ZStack {
                        if level == 1 {
                            KeyboardPanel(textInput: $textInput, isSent: $isMessageSent, liveColor: liveSignalColor, onSend: onSend, onSwipe: onSwipeReset)
                                .transition(.opacity.animation(.easeInOut(duration: 0.3)))
                        }
                        if level == 2 {
                            FeelingsPanel(waveShape: $waveShape, wavelength: $wavelength, colorNodes: $colorNodes)
                                .transition(.opacity.animation(.easeInOut(duration: 0.3)))
                        }
                    }
                    .frame(maxHeight: .infinity, alignment: .bottom)
                    .padding(.bottom, 10)
                    
                    // MENY
                    RollingMenu(selectedIndex: $level, liveColor: liveSignalColor)
                        .frame(height: 80)
                        .padding(.bottom, 20)
                        .background(LinearGradient(colors: [.black.opacity(0.0), .black.opacity(0.1)], startPoint: .top, endPoint: .bottom))
                }
                .frame(height: currentHeight)
            }
            .frame(maxHeight: .infinity, alignment: .bottom)
            .animation(.spring(response: 0.5, dampingFraction: 0.75), value: level)
        }
    }
}

// MARK: - 2. Paneler og Komponenter

struct RollingMenu: View {
    @Binding var selectedIndex: Int; let liveColor: Color; let items = ["HVILE", "TEKST", "FØLELSER"]
    var body: some View {
        GeometryReader { geo in ZStack { VStack(spacing: 14) {
            Text(items[getPrevIndex()]).font(.caption2).fontWeight(.bold).foregroundColor(liveColor.opacity(0.4)).scaleEffect(0.8).blur(radius: 0.3)
            Text(items[selectedIndex]).font(.headline).fontWeight(.black).tracking(4).foregroundColor(liveColor).scaleEffect(1.1).shadow(color: liveColor.opacity(0.6), radius: 8)
            Text(items[getNextIndex()]).font(.caption2).fontWeight(.bold).foregroundColor(liveColor.opacity(0.4)).scaleEffect(0.8).blur(radius: 0.3)
        }.frame(width: geo.size.width, height: geo.size.height) }.contentShape(Rectangle()).gesture(DragGesture().onEnded { val in if val.translation.height > 20 { spin(dir: -1) } else if val.translation.height < -20 { spin(dir: 1) } }) }
    }
    func spin(dir: Int) { UISelectionFeedbackGenerator().selectionChanged(); var next = selectedIndex + dir; if next > 2 { next = 0 } else if next < 0 { next = 2 }; withAnimation(.spring(response: 0.3, dampingFraction: 0.7)) { selectedIndex = next }; if next != 1 { UIApplication.shared.sendAction(#selector(UIResponder.resignFirstResponder), to: nil, from: nil, for: nil) } }
    func getPrevIndex() -> Int { let i = selectedIndex - 1; return i < 0 ? 2 : i }; func getNextIndex() -> Int { let i = selectedIndex + 1; return i > 2 ? 0 : i }
}

struct KeyboardPanel: View {
    @Binding var textInput: String; @Binding var isSent: Bool; let liveColor: Color; var onSend: () -> Void; var onSwipe: () -> Void
    var body: some View { VStack { Spacer(); ZStack(alignment: .bottomTrailing) { ZStack(alignment: .topLeading) { if textInput.isEmpty && !isSent { Text("Formuler en tanke...").foregroundColor(.white.opacity(0.3)).padding(16) }; if isSent { ScrollView { Text(textInput).font(.system(size: 18, weight: .medium)).foregroundColor(.white.opacity(0.8)).padding(16).textSelection(.enabled) }.frame(height: 140) } else { TextEditor(text: $textInput).font(.system(size: 18, weight: .regular)).foregroundColor(.white).scrollContentBackground(.hidden).padding(8).frame(height: 140) } }; if !isSent { Button(action: onSend) { Image(systemName: "arrow.up.circle.fill").resizable().frame(width: 40, height: 40).foregroundColor(.white).opacity(textInput.isEmpty ? 0.3 : 1.0) }.padding(10).disabled(textInput.isEmpty) }; if isSent { HStack { Image(systemName: "hand.draw.fill"); Text("Swipe for å viske ut") }.font(.caption).foregroundColor(liveColor.opacity(0.8)).padding() } }.background(RoundedRectangle(cornerRadius: 20).fill(isSent ? liveColor.opacity(0.1) : Color.white.opacity(0.05))).overlay(RoundedRectangle(cornerRadius: 20).stroke(isSent ? liveColor : Color.white.opacity(0.1), lineWidth: isSent ? 2 : 1)).padding(.horizontal).gesture(DragGesture().onEnded { if isSent && abs($0.translation.width) > 50 { onSwipe(); UIImpactFeedbackGenerator(style: .medium).impactOccurred() } }) }.padding(.bottom, 10) }
}

struct FeelingsPanel: View {
    @Binding var waveShape: Double
    @Binding var wavelength: Double
    @Binding var colorNodes: [ColorNode]
    var body: some View {
        VStack(spacing: 25) {
            Spacer()
            VStack(alignment: .leading, spacing: 5) {
                Text("RELASJON (Dra inn prikk for å legge til)").font(.caption2).bold().foregroundColor(.gray).padding(.leading, 10)
                MultiColorMap(nodes: $colorNodes).frame(height: 240)
            }
            .padding(.horizontal, 20)
            VStack(spacing: 20) {
                LabelSlider(label: "BØLGEFORM (Myk — Skarp)", value: $waveShape, color: colorNodes.first?.color ?? .white)
                LabelSlider(label: "INTENSITET (Lav — Høy)", value: $wavelength, color: .white.opacity(0.7))
            }
            .padding(.horizontal, 30)
            Text("Signal sender live...").font(.caption).foregroundColor(.white.opacity(0.3)).padding(.bottom, 5)
        }.padding(.bottom, 10)
    }
}

struct MultiColorMap: View {
    @Binding var nodes: [ColorNode]
    @State private var newDotPosition: CGPoint = CGPoint(x: 0, y: 0)
    @State private var isDraggingNewDot: Bool = false
    let dotSize: CGFloat = 40
    
    var body: some View {
        GeometryReader { geo in
            let mapHeight = geo.size.height - 60
            let mapRect = CGRect(x: 0, y: 0, width: geo.size.width, height: mapHeight)
            ZStack {
                ZStack {
                    LinearGradient(gradient: Gradient(colors: [.red, .orange, .yellow, .green, .cyan, .blue, .purple, .pink, .red]), startPoint: .leading, endPoint: .trailing)
                    LinearGradient(gradient: Gradient(stops: [.init(color: .white, location: 0), .init(color: .clear, location: 0.3), .init(color: .clear, location: 0.7), .init(color: .black, location: 1)]), startPoint: .top, endPoint: .bottom)
                }
                .frame(height: mapHeight).cornerRadius(25).overlay(RoundedRectangle(cornerRadius: 25).stroke(Color.white.opacity(0.1), lineWidth: 1))
                .position(x: geo.size.width/2, y: mapHeight/2)
                
                ForEach($nodes) { $node in
                    DraggableNode(node: $node, mapRect: mapRect, onEnd: {
                        if !mapRect.contains(node.position) && nodes.count > 1 {
                            withAnimation { if let idx = nodes.firstIndex(where: { $0.id == node.id }) { nodes.remove(at: idx) } }
                        } else if !mapRect.contains(node.position) {
                            withAnimation { node.position.x = max(0, min(geo.size.width, node.position.x)); node.position.y = max(0, min(mapHeight, node.position.y)) }
                        }
                    }, onChange: { node.color = getColor(at: node.position, in: CGSize(width: geo.size.width, height: mapHeight)) })
                }
                
                let dockCenter = CGPoint(x: geo.size.width / 2, y: geo.size.height - 25)
                Circle().fill(Color.white.opacity(0.2)).frame(width: dotSize, height: dotSize).overlay(Image(systemName: "plus").foregroundColor(.white))
                    .position(isDraggingNewDot ? newDotPosition : dockCenter)
                    .gesture(DragGesture().onChanged { val in isDraggingNewDot = true; newDotPosition = val.location }
                        .onEnded { val in isDraggingNewDot = false
                            if mapRect.contains(val.location) {
                                let color = getColor(at: val.location, in: CGSize(width: geo.size.width, height: mapHeight))
                                withAnimation(.spring()) { nodes.append(ColorNode(position: val.location, color: color)) }
                                UIImpactFeedbackGenerator(style: .medium).impactOccurred()
                            }
                        })
            }
            .onAppear {
                if nodes.isEmpty {
                    let pA = CGPoint(x: 40, y: mapHeight - 40); let pB = CGPoint(x: geo.size.width - 40, y: 40)
                    nodes = [ColorNode(position: pA, color: getColor(at: pA, in: CGSize(width: geo.size.width, height: mapHeight))), ColorNode(position: pB, color: getColor(at: pB, in: CGSize(width: geo.size.width, height: mapHeight)))]
                }
            }
        }
    }
    
    func getColor(at location: CGPoint, in size: CGSize) -> Color {
        let pctX = Double(max(0, min(1, location.x / size.width)))
        let pctY = Double(max(0, min(1, location.y / size.height)))
        var saturation: Double = 1.0; var brightness: Double = 1.0
        if pctY < 0.3 { saturation = pctY / 0.3; brightness = 1.0 } else if pctY > 0.7 { saturation = 1.0; brightness = 1.0 - ((pctY - 0.7) / 0.3) }
        return Color(hue: pctX, saturation: saturation, brightness: brightness)
    }
}

struct DraggableNode: View {
    @Binding var node: ColorNode; let mapRect: CGRect; let onEnd: () -> Void; let onChange: () -> Void
    var body: some View {
        Circle().strokeBorder(Color.white, lineWidth: 2).background(node.color).clipShape(Circle()).frame(width: 35, height: 35).shadow(radius: 4).position(node.position)
            .gesture(DragGesture().onChanged { val in node.position = val.location; onChange() }.onEnded { _ in onEnd() })
    }
}

struct LabelSlider: View { let label: String; @Binding var value: Double; let color: Color
    var body: some View { VStack(alignment: .leading, spacing: 5) { HStack { Text(label).font(.caption).bold().foregroundColor(color); Spacer() }; Slider(value: $value, in: 0...1).accentColor(color) } }
}

struct RoundedCorner: Shape {
    var radius: CGFloat = .infinity; var corners: UIRectCorner = .allCorners
    func path(in rect: CGRect) -> Path { UIBezierPath(roundedRect: rect, byRoundingCorners: corners, cornerRadii: CGSize(width: radius, height: radius)).cgPath.let(Path.init) }
}
extension CGPath { func `let`(_ f: (CGPath) -> Path) -> Path { f(self) } }

