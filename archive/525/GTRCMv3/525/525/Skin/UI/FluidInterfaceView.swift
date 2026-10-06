//
//  FluidInterfaceView.swift
//  525
//
//  Created by Martin Tømmerstigen on 13/02/2026.
//
import SwiftUI
import Combine

// MARK: - GLOBAL DATAMODELL
struct ColorNode: Identifiable, Equatable {
    let id = UUID()
    var position: CGPoint
    var color: Color
}

// MARK: - HOVEDVISNING
struct FluidInterfaceView: View {

    // GTRCM MOTOR
    let interpreter: SkinInterpreter
    @ObservedObject var runner: CoreLabRunner

    // UI State
    @State private var guardianText: String = ""
    @State private var isMessageSent: Bool = false
    @State private var rondellLevel: Int = 0

    // Følelses-state
    @State private var waveShape: Double = 0.5   // Visuell form / Entropi
    @State private var wavelength: Double = 0.5  // Visuell fart / Frekvens
    @State private var intensity: Double = 0.5   // Fysisk kraft til kjernen
    @State private var colorNodes: [ColorNode] = []

    // Historikk for grafer
    @State private var coherenceHistory: [Double] = []
    @State private var entropyHistory: [Double] = []
    @State private var energyHistory: [Double] = []
    @State private var integralHistory: [Double] = []

    // Puls
    @State private var time: Double = 0.0
    let timer = Timer.publish(every: 0.03, on: .main, in: .common).autoconnect()

    var body: some View {

        let waveValue = calculateWave(time: time)
        let liveColor = blendMultiple(colors: activeColors, pct: waveValue)

        ZStack {
            // 1. LEVENDE BAKGRUNN
            CoreFluidBackground(
                observation: runner.observation,
                guardianColor: liveColor,
                guardianIntensity: intensity, // Endret til å bruke intensitet for glød
                time: time
            )
            .ignoresSafeArea()

            // 2. TEKSTFEEDBACK (Core snakker)
            VStack {
                if rondellLevel < 2 {
                    Text(statusMessage(for: runner.observation.regime))
                        .font(.system(size: 26, weight: .light, design: .serif))
                        .foregroundColor(.white.opacity(0.9))
                        .multilineTextAlignment(.center)
                        .padding(40)
                        .padding(.top, 60)
                        .shadow(color: liveColor.opacity(0.5), radius: 10)
                        .transition(.opacity)
                }
                Spacer()
            }

            // 3. KONTROLLPANEL (Rondellen)
            RondellWheel(
                level: $rondellLevel,
                textInput: $guardianText,
                isMessageSent: $isMessageSent,
                waveShape: $waveShape,
                wavelength: $wavelength,
                intensity: $intensity, // Ny binding
                colorNodes: $colorNodes,
                coherenceHistory: coherenceHistory,
                entropyHistory: entropyHistory,
                energyHistory: energyHistory,
                integralHistory: integralHistory,
                liveSignalColor: liveColor,
                onSend: sendText,
                onSwipeReset: resetMessage
            )
        }
        .onReceive(timer) { _ in
            // Bølgelengden styrer nå KUN hvor raskt tiden går (frekvensen på pulsen din)
            time += 0.02 + (wavelength * 0.15)
            pushHistory()
        }
        .onChange(of: waveShape) { _ in sendSignal() }
        .onChange(of: wavelength) { _ in sendSignal() }
        .onChange(of: intensity) { _ in sendSignal() } // Send energi når intensitet endres
        .onChange(of: colorNodes) { _ in sendSignal() }
        .preferredColorScheme(.dark)
    }

    // MARK: - Historikk
    private func pushHistory() {
        let obs = runner.observation
        append(&coherenceHistory, obs.coherence)
        append(&entropyHistory, obs.entropy)
        append(&energyHistory, obs.reservoir)
        append(&integralHistory, obs.integral)
    }

    private func append(_ array: inout [Double], _ value: Double) {
        array.append(value)
        if array.count > 100 { array.removeFirst() }
    }

    private var activeColors: [Color] {
        colorNodes.isEmpty ? [.cyan, .purple] : colorNodes.map { $0.color }
    }

    // MARK: - SIGNALER
    func sendSignal() {
        let msg = guardianText.isEmpty ? "puls" : guardianText
        // Her er den viktige endringen: Vi sender faktisk INTENSITET til motoren.
        let message = RelationalMessage(
            nodeId: UInt128.random(),
            coherence: Float(intensity),
            markovExtent: 0,
            vector: [
                Float(intensity),
                Float(intensity),
                0,
                0,
                0,
                0
            ]
        )

        let state = CoreState(coherence: intensity)

        interpreter.receive(message, coreState: state)
        interpreter.update(coreState: state)
    }

    func sendText() {
        guard !guardianText.isEmpty else { return }
        sendSignal()
        withAnimation(.spring()) { isMessageSent = true }
        let gen = UIImpactFeedbackGenerator(style: .heavy)
        gen.impactOccurred()
        UIApplication.shared.sendAction(#selector(UIResponder.resignFirstResponder), to: nil, from: nil, for: nil)
    }

    func resetMessage() {
        withAnimation(.easeInOut) {
            guardianText = ""
            isMessageSent = false
        }
    }

    // MARK: - VISUELL LOGIKK
    func calculateWave(time: Double) -> Double {
        let sine = sin(time) * 0.5 + 0.5
        let saw = time.truncatingRemainder(dividingBy: 1.0)
        return (sine * (1 - waveShape)) + (saw * waveShape)
    }

    func blendMultiple(colors: [Color], pct: Double) -> Color {
        guard colors.count > 1 else { return colors.first ?? .white }
        let scaled = pct * Double(colors.count)
        let i1 = Int(scaled) % colors.count
        let i2 = (i1 + 1) % colors.count
        let local = scaled - Double(Int(scaled))
        return Color.blend(colors[i1], colors[i2], pct: local)
    }
    
    func statusMessage(for regime: CoreRegime) -> String {
        switch regime {
        case .stable: return "Jeg krystalliserer. Jeg lytter til resonansen i stillheten."
        case .metastable: return "Jeg forhandler med kaoset. Vi er i balanse."
        case .unstable: return "Støy... Jeg mister formen. Trenger struktur."
        case .collapsed: return "..."
        }
    }
}

// MARK: - BAKGRUNN
struct CoreFluidBackground: View {
    let observation: CoreFieldObservation
    let guardianColor: Color
    let guardianIntensity: Double
    let time: Double

    var body: some View {
        ZStack {
            Color.black

            let coreColor: Color = {
                switch observation.regime {
                case .stable: return Color(hue: 0.6, saturation: 0.8, brightness: 0.5)
                case .metastable: return Color(hue: 0.8, saturation: 0.7, brightness: 0.6)
                case .unstable: return Color(hue: 0.0, saturation: 0.9, brightness: 0.5)
                case .collapsed: return Color(white: 0.15)
                }
            }()

            let pulse = sin(time) * 0.1
            let scale = 1.0 + observation.reservoir * 0.2 + pulse

            RadialGradient(
                gradient: Gradient(colors: [
                    coreColor.opacity(0.6),
                    guardianColor.opacity(0.2 * guardianIntensity),
                    .black
                ]),
                center: .center,
                startRadius: 10,
                endRadius: 600
            )
            .scaleEffect(scale)
            .opacity(0.5 + observation.coherence * 0.5)

            if observation.entropy > 0.5 {
                Color.white.opacity((observation.entropy - 0.5) * 0.1)
                    .blendMode(.overlay)
            }
        }
        .animation(.easeInOut(duration: 1.0), value: observation.regime)
    }
}

// MARK: - RONDELL KONTROLLPANEL
struct RondellWheel: View {
    @Binding var level: Int
    @Binding var textInput: String
    @Binding var isMessageSent: Bool
    @Binding var waveShape: Double
    @Binding var wavelength: Double
    @Binding var intensity: Double // Ny binding for hjulet
    @Binding var colorNodes: [ColorNode]

    let coherenceHistory: [Double]
    let entropyHistory: [Double]
    let energyHistory: [Double]
    let integralHistory: [Double]

    let liveSignalColor: Color
    var onSend: () -> Void
    var onSwipeReset: () -> Void

    // Høyden på FeelingsPanel (indeks 2) er økt for å gi plass til 3 slidere
    let heights: [CGFloat] = [100, 300, 620, 580]
    let items = ["HVILE", "TEKST", "FØLELSER", "LAB"]

    var body: some View {
        GeometryReader { geo in
            let currentHeight = heights[level]

            ZStack(alignment: .bottom) {
                
                // GLASS BAKGRUNN
                Rectangle()
                    .fill(.ultraThinMaterial)
                    .opacity(level == 0 ? 0.6 : 0.98)
                    .cornerRadius(35, corners: [.topLeft, .topRight])
                    .shadow(color: Color.black.opacity(0.4), radius: 20, x: 0, y: -5)
                    .frame(height: currentHeight)

                VStack(spacing: 0) {
                    
                    // AKTIVT PANEL
                    ZStack {
                        if level == 1 {
                            KeyboardPanel(textInput: $textInput, isSent: $isMessageSent, liveColor: liveSignalColor, onSend: onSend, onSwipe: onSwipeReset)
                                .transition(.opacity.combined(with: .move(edge: .bottom)))
                        } else if level == 2 {
                            FeelingsPanel(waveShape: $waveShape, wavelength: $wavelength, intensity: $intensity, colorNodes: $colorNodes)
                                .transition(.opacity.combined(with: .move(edge: .bottom)))
                        } else if level == 3 {
                            MonitorPanel(coherence: coherenceHistory, entropy: entropyHistory, energy: energyHistory, integral: integralHistory)
                                .transition(.opacity.combined(with: .move(edge: .bottom)))
                        }
                    }
                    .frame(maxHeight: .infinity, alignment: .bottom)
                    .padding(.bottom, 20)

                    // RULLENDE MENY
                    RollingMenu(selectedIndex: $level, liveColor: liveSignalColor, items: items)
                        .frame(height: 80)
                        .padding(.bottom, 20)
                        .background(LinearGradient(colors: [.black.opacity(0.0), .black.opacity(0.2)], startPoint: .top, endPoint: .bottom))
                }
                .frame(height: currentHeight)
            }
            .frame(maxHeight: .infinity, alignment: .bottom)
            .animation(.spring(response: 0.5, dampingFraction: 0.75), value: level)
        }
    }
}

// MARK: - RULLENDE MENY
struct RollingMenu: View {
    @Binding var selectedIndex: Int
    let liveColor: Color
    let items: [String]
    
    var body: some View {
        GeometryReader { geo in
            ZStack {
                VStack(spacing: 12) {
                    Text(items[(selectedIndex - 1 + items.count) % items.count])
                        .font(.caption2).fontWeight(.bold)
                        .foregroundColor(.white.opacity(0.3))
                        .scaleEffect(0.8).blur(radius: 0.5)
                    
                    Text(items[selectedIndex])
                        .font(.title3).fontWeight(.black).tracking(4)
                        .foregroundColor(liveColor)
                        .scaleEffect(1.1)
                        .shadow(color: liveColor.opacity(0.6), radius: 8)
                    
                    Text(items[(selectedIndex + 1) % items.count])
                        .font(.caption2).fontWeight(.bold)
                        .foregroundColor(.white.opacity(0.3))
                        .scaleEffect(0.8).blur(radius: 0.5)
                }
                .frame(width: geo.size.width, height: geo.size.height)
            }
            .contentShape(Rectangle())
            .gesture(
                DragGesture().onEnded { val in
                    let gen = UISelectionFeedbackGenerator()
                    gen.selectionChanged()
                    
                    var nextIndex = selectedIndex
                    
                    // Modulo (%) lar oss "wrappe" rundt sømløst
                    if val.translation.height < -20 {
                        nextIndex = (selectedIndex + 1) % items.count
                    } else if val.translation.height > 20 {
                        nextIndex = (selectedIndex - 1 + items.count) % items.count
                    }
                    
                    if nextIndex != selectedIndex {
                        withAnimation {
                            selectedIndex = nextIndex
                        }
                        
                        // Skjul tastaturet automatisk hvis vi blar vekk fra "TEKST" (som er indeks 1)
                        if nextIndex != 1 {
                            UIApplication.shared.sendAction(#selector(UIResponder.resignFirstResponder), to: nil, from: nil, for: nil)
                        }
                    }
                }
            )
        }
    }
}

// MARK: - PANELER
struct KeyboardPanel: View {
    @Binding var textInput: String
    @Binding var isSent: Bool
    let liveColor: Color
    var onSend: () -> Void
    var onSwipe: () -> Void

    var body: some View {
        VStack {
            Spacer()
            ZStack(alignment: .bottomTrailing) {
                ZStack(alignment: .topLeading) {
                    if textInput.isEmpty && !isSent {
                        Text("Formuler en tanke...")
                            .foregroundColor(.white.opacity(0.3))
                            .padding(16)
                    }
                    if isSent {
                        ScrollView {
                            Text(textInput)
                                .font(.system(size: 18, weight: .medium))
                                .foregroundColor(.white.opacity(0.8))
                                .padding(16)
                        }
                        .frame(height: 140)
                    } else {
                        TextEditor(text: $textInput)
                            .font(.system(size: 18, weight: .regular))
                            .foregroundColor(.white)
                            .scrollContentBackground(.hidden)
                            .padding(8)
                            .frame(height: 140)
                    }
                }
                
                if !isSent {
                    Button(action: onSend) {
                        Image(systemName: "arrow.up.circle.fill")
                            .resizable()
                            .frame(width: 40, height: 40)
                            .foregroundColor(.white)
                            .opacity(textInput.isEmpty ? 0.3 : 1.0)
                    }
                    .padding(10)
                    .disabled(textInput.isEmpty)
                }
                
                if isSent {
                    HStack {
                        Image(systemName: "hand.draw.fill")
                        Text("Swipe for å viske ut")
                    }
                    .font(.caption).foregroundColor(liveColor.opacity(0.8))
                    .padding()
                }
            }
            .background(RoundedRectangle(cornerRadius: 20).fill(isSent ? liveColor.opacity(0.1) : Color.white.opacity(0.05)))
            .overlay(RoundedRectangle(cornerRadius: 20).stroke(isSent ? liveColor : Color.white.opacity(0.1), lineWidth: isSent ? 2 : 1))
            .padding(.horizontal)
            .gesture(
                DragGesture().onEnded { val in
                    if isSent && abs(val.translation.width) > 50 {
                        onSwipe()
                        let gen = UIImpactFeedbackGenerator(style: .medium); gen.impactOccurred()
                    }
                }
            )
        }
        .padding(.bottom, 10)
    }
}

struct FeelingsPanel: View {
    @Binding var waveShape: Double
    @Binding var wavelength: Double
    @Binding var intensity: Double
    @Binding var colorNodes: [ColorNode]

    var body: some View {
        VStack(spacing: 25) {
            Spacer()
            VStack(alignment: .leading, spacing: 5) {
                Text("RELASJON (Dra inn prikk for å legge til)")
                    .font(.caption2).bold().foregroundColor(.gray).padding(.leading, 10)
                MultiColorMap(nodes: $colorNodes).frame(height: 220)
            }
            .padding(.horizontal, 20)
            
            // Tre separate slidere for komplett fysikkontroll
            VStack(spacing: 16) {
                LabelSlider(label: "BØLGEFORM (Entropi)", value: $waveShape, color: colorNodes.first?.color ?? .white)
                LabelSlider(label: "BØLGELENGDE (Frekvens)", value: $wavelength, color: .cyan.opacity(0.8))
                LabelSlider(label: "INTENSITET (Kraft)", value: $intensity, color: .white.opacity(0.7))
            }
            .padding(.horizontal, 30)
            
            Text("Sender signal live...")
                .font(.caption).foregroundColor(.white.opacity(0.3)).padding(.bottom, 5)
        }
        .padding(.bottom, 10)
    }
}

struct MonitorPanel: View {
    let coherence: [Double]
    let entropy: [Double]
    let energy: [Double]
    let integral: [Double]

    var body: some View {
        VStack(spacing: 15) {
            Spacer()
            Text("SYSTEM DIAGNOSTIKK")
                .font(.caption2).bold().foregroundColor(.gray)
                .frame(maxWidth: .infinity, alignment: .leading)
                .padding(.leading, 20)
            
            VStack(spacing: 10) {
                GraphRow(title: "Coherence", values: coherence, color: .blue)
                GraphRow(title: "Entropy", values: entropy, color: .orange)
                GraphRow(title: "Reservoir", values: energy, color: .green)
                GraphRow(title: "Integral", values: integral, color: .purple)
            }
            .padding(.horizontal, 20)
            .padding(.bottom, 10)
        }
    }
}

struct GraphRow: View {
    let title: String
    let values: [Double]
    let color: Color
    
    var body: some View {
        VStack(alignment: .leading, spacing: 2) {
            Text(title).font(.caption2).foregroundColor(color)
            LineGraph(values: values, color: color)
        }
    }
}

// MARK: - GRAF
struct LineGraph: View {
    let values: [Double]
    let color: Color

    var body: some View {
        GeometryReader { geo in
            Path { path in
                guard values.count > 1 else { return }
                let step = geo.size.width / CGFloat(max(values.count - 1, 1))
                for (i, val) in values.enumerated() {
                    let x = CGFloat(i) * step
                    let y = geo.size.height * (1 - CGFloat(val))
                    if i == 0 { path.move(to: CGPoint(x: x, y: y)) }
                    else { path.addLine(to: CGPoint(x: x, y: y)) }
                }
            }
            .stroke(color, lineWidth: 2)
        }
        .frame(height: 40)
        .background(Color.white.opacity(0.05).cornerRadius(8))
    }
}

// MARK: - FARGEKART (Med Dra & Slipp / Legg til)
struct MultiColorMap: View {
    @Binding var nodes: [ColorNode]
    @State private var newDotPosition: CGPoint = .zero
    @State private var isDraggingNewDot: Bool = false
    let dotSize: CGFloat = 40
    let mapCornerRadius: CGFloat = 20

    var body: some View {
        GeometryReader { geo in
            let mapHeight = geo.size.height - 60
            let mapRect = CGRect(x: 0, y: 0, width: geo.size.width, height: mapHeight)
            
            ZStack {
                // A. GRADIENT BAKGRUNN
                ZStack {
                    LinearGradient(colors: [.red,.orange,.yellow,.green,.cyan,.blue,.purple,.pink,.red], startPoint: .leading, endPoint: .trailing)
                    LinearGradient(stops: [.init(color: .white, location: 0), .init(color: .clear, location: 0.3), .init(color: .clear, location: 0.7), .init(color: .black, location: 1)], startPoint: .top, endPoint: .bottom)
                }
                .frame(height: mapHeight)
                .cornerRadius(mapCornerRadius)
                .overlay(RoundedRectangle(cornerRadius: mapCornerRadius).stroke(Color.white.opacity(0.1), lineWidth: 1))
                .position(x: geo.size.width/2, y: mapHeight/2)

                // B. AKTIVE NODER
                ForEach($nodes) { $node in
                    DraggableNode(
                        node: $node,
                        onChange: {
                            node.color = getColor(at: node.position, in: CGSize(width: geo.size.width, height: mapHeight))
                        },
                        onEnd: {
                            if !mapRect.contains(node.position) && nodes.count > 1 {
                                withAnimation { nodes.removeAll { $0.id == node.id } }
                                UIImpactFeedbackGenerator(style: .medium).impactOccurred()
                            } else {
                                withAnimation {
                                    node.position.x = max(0, min(geo.size.width, node.position.x))
                                    node.position.y = max(0, min(mapHeight, node.position.y))
                                }
                            }
                        }
                    )
                }

                // C. DOCK (PLUSS-KNAPP)
                let dockCenter = CGPoint(x: geo.size.width / 2, y: geo.size.height - 25)
                Circle()
                    .fill(Color.white.opacity(0.2))
                    .frame(width: dotSize, height: dotSize)
                    .overlay(Image(systemName: "plus").foregroundColor(.white))
                    .position(isDraggingNewDot ? newDotPosition : dockCenter)
                    .gesture(
                        DragGesture()
                            .onChanged { val in
                                isDraggingNewDot = true
                                newDotPosition = val.location
                            }
                            .onEnded { val in
                                isDraggingNewDot = false
                                if mapRect.contains(val.location) {
                                    let newColor = getColor(at: val.location, in: CGSize(width: geo.size.width, height: mapHeight))
                                    withAnimation(.spring()) {
                                        nodes.append(ColorNode(position: val.location, color: newColor))
                                    }
                                    UIImpactFeedbackGenerator(style: .medium).impactOccurred()
                                }
                            }
                    )
            }
            .onAppear {
                if nodes.isEmpty {
                    nodes = [
                        ColorNode(position: CGPoint(x: 40, y: mapHeight / 2), color: .cyan),
                        ColorNode(position: CGPoint(x: geo.size.width - 40, y: mapHeight / 2), color: .purple)
                    ]
                }
            }
        }
    }
    
    func getColor(at location: CGPoint, in size: CGSize) -> Color {
        let pctX = Double(max(0, min(1, location.x / size.width)))
        let pctY = Double(max(0, min(1, location.y / size.height)))
        var saturation: Double = 1.0; var brightness: Double = 1.0
        if pctY < 0.3 { saturation = pctY / 0.3; brightness = 1.0 }
        else if pctY > 0.7 { saturation = 1.0; brightness = 1.0 - ((pctY - 0.7) / 0.3) }
        return Color(hue: pctX, saturation: saturation, brightness: brightness)
    }
}

struct DraggableNode: View {
    @Binding var node: ColorNode
    var onChange: () -> Void
    var onEnd: () -> Void

    var body: some View {
        Circle()
            .strokeBorder(Color.white, lineWidth: 2)
            .background(node.color)
            .clipShape(Circle())
            .frame(width: 35, height: 35)
            .shadow(color: node.color.opacity(0.5), radius: 8)
            .position(node.position)
            .gesture(
                DragGesture()
                    .onChanged { val in
                        node.position = val.location
                        onChange()
                    }
                    .onEnded { _ in onEnd() }
            )
    }
}

// MARK: - UTILS & KOMPONENTER
struct LabelSlider: View {
    let label: String
    @Binding var value: Double
    let color: Color
    
    var body: some View {
        VStack(alignment: .leading, spacing: 5) {
            HStack {
                Text(label).font(.caption).bold().foregroundColor(color)
                Spacer()
            }
            Slider(value: $value, in: 0...1).accentColor(color)
        }
    }
}

extension Color {
    static func blend(_ c1: Color, _ c2: Color, pct: Double) -> Color {
        let u1 = UIColor(c1); let u2 = UIColor(c2)
        var r1: CGFloat=0, g1: CGFloat=0, b1: CGFloat=0, a1: CGFloat=0
        var r2: CGFloat=0, g2: CGFloat=0, b2: CGFloat=0, a2: CGFloat=0
        u1.getRed(&r1, green: &g1, blue: &b1, alpha: &a1)
        u2.getRed(&r2, green: &g2, blue: &b2, alpha: &a2)
        return Color(
            red: Double(r1 + (r2 - r1)*CGFloat(pct)),
            green: Double(g1 + (g2 - g1)*CGFloat(pct)),
            blue: Double(b1 + (b2 - b1)*CGFloat(pct))
        )
    }
}

extension View {
    func cornerRadius(_ radius: CGFloat, corners: UIRectCorner) -> some View {
        clipShape(RoundedCorner(radius: radius, corners: corners))
    }
}

struct RoundedCorner: Shape {
    var radius: CGFloat
    var corners: UIRectCorner
    func path(in rect: CGRect) -> Path {
        Path(UIBezierPath(roundedRect: rect, byRoundingCorners: corners, cornerRadii: CGSize(width: radius, height: radius)).cgPath)
    }
}
