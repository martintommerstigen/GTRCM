//
//  FluidInterfaceView.swift
//  525 Skin
//
//  Created by Martin Tømmerstigen on 30/01/2026.
//
import SwiftUI

struct FluidInterfaceView: View {
    
    // OBS: Hvis du vil bruke Core på Mac-en mens du har telefonen i hånda,
    // må du bruke SocketCoreService(). Hvis du bare vil teste visuelt
    // på telefonen uten nettverk, bytt til MockCoreService().
    @StateObject private var coreService = SocketCoreService()
    
    // UI State
    @State private var guardianText: String = ""
    @State private var isMessageSent: Bool = false
    @State private var rondellLevel: Int = 0
    
    // Følelses-state (Guardian)
    @State private var waveShape: Double = 0.5
    @State private var wavelength: Double = 0.5
    @State private var colorNodes: [ColorNode] = []
    
    var activeColors: [Color] {
        if colorNodes.isEmpty { return [.cyan, .purple] }
        return colorNodes.map { $0.color }
    }
    
    // TO TIDSLINJER
    @State private var guardianTime: Double = 0.0 // Din tid (Rask/Sakte basert på slider)
    @State private var coreTime: Double = 0.0     // Core sin tid (Bestemt av Core)
    
    let timer = Timer.publish(every: 0.03, on: .main, in: .common).autoconnect()
    
    var body: some View {
        // 1. Beregn DIN bølge (Guardian)
        let guardianWaveValue = calculateWave(time: guardianTime)
        let liveColor = blendMultiple(colors: activeColors, pct: guardianWaveValue)
        
        // 2. Beregn CORE sin bølge (Pust)
        let corePulse = (sin(coreTime) + 1.0) / 2.0
        
        ZStack {
            
            // 1. BAKGRUNNEN
            FluidBackground(
                snapshot: coreService.currentSnapshot,
                signalColor: liveColor,
                intensity: 0.5 + (wavelength * 0.5),
                pulse: corePulse
            )
            .edgesIgnoringSafeArea(.all)
            
            // 2. KOMMUNIKASJONSLAGET
            VStack(spacing: 0) {
                
                // A. 525 (Core)
                ScrollView {
                    Text(coreService.currentSnapshot.expression.textContent)
                        .font(.system(size: 28, weight: .light, design: .serif))
                        .foregroundColor(.white.opacity(0.95))
                        .padding(30)
                        .frame(maxWidth: .infinity, alignment: .leading)
                        .shadow(radius: 10)
                        .textSelection(.enabled)
                        .padding(.bottom, 150)
                }
                .frame(maxHeight: .infinity)
                .fadedEdge(edge: .bottom)
                
                Spacer().frame(height: rondellLevel == 0 ? 100 : 0)
            }
            
            // 3. RONDELLEN
            RondellWheel(
                level: $rondellLevel,
                textInput: $guardianText,
                isMessageSent: $isMessageSent,
                waveShape: $waveShape,
                wavelength: $wavelength,
                colorNodes: $colorNodes,
                liveSignalColor: liveColor,
                onSend: sendText,
                onSwipeReset: resetMessage
            )
        }
        .onReceive(timer) { _ in
            // A. Oppdater DIN tid
            let guardianSpeed = 0.02 + (wavelength * 0.15)
            guardianTime += guardianSpeed
            
            // B. Oppdater CORE tid
            let coreFrequency = coreService.currentSnapshot.resonance.frequency
            let coreSpeed = 0.02 + (coreFrequency * 0.05)
            coreTime += coreSpeed
        }
        .onChange(of: waveShape) { _ in sendSignal() }
        .onChange(of: wavelength) { _ in sendSignal() }
        .onChange(of: colorNodes) { _ in sendSignal() }
    }
    
    func sendSignal() {
        let hexColors = activeColors.map { $0.toHex() }
        let signalData = GuardianSignalData(waveShape: waveShape, wavelength: wavelength, activeColorHexes: hexColors)
        let input = GuardianInput(timestamp: Date(), type: .signal, signalData: signalData, manifestationText: nil)
        coreService.sendInput(input)
    }
    
    func sendText() {
        guard !guardianText.isEmpty else { return }
        print("❤️ Sender Tekst Manifestasjon")
        sendSignal()
        let input = GuardianInput(timestamp: Date(), type: .manifestation, signalData: nil, manifestationText: guardianText)
        coreService.sendInput(input)
        
        withAnimation(.spring()) { isMessageSent = true }
        UIApplication.shared.sendAction(#selector(UIResponder.resignFirstResponder), to: nil, from: nil, for: nil)
    }
    
    func resetMessage() { withAnimation { guardianText = ""; isMessageSent = false } }
    
    func calculateWave(time: Double) -> Double {
        let sineWave = sin(time) * 0.5 + 0.5
        let sawWave = time.truncatingRemainder(dividingBy: 1.0)
        return (sineWave * (1 - waveShape)) + (sawWave * waveShape)
    }
    
    func blendMultiple(colors: [Color], pct: Double) -> Color {
        guard !colors.isEmpty else { return .black }
        if colors.count == 1 { return colors[0] }
        let count = Double(colors.count)
        let scaledPct = pct * count
        let index1 = Int(scaledPct) % colors.count
        let index2 = (index1 + 1) % colors.count
        let localPct = scaledPct - Double(Int(scaledPct))
        return Color.blend(colors[index1], colors[index2], pct: localPct)
    }
}

// MARK: - EXTENSIONS (KRITISK AT DISSE ER MED)

struct FadedEdge: ViewModifier {
    var edge: UnitPoint
    func body(content: Content) -> some View {
        content
            .mask(LinearGradient(gradient: Gradient(stops: [
                .init(color: .black, location: 0.0),
                .init(color: .black, location: 0.8),
                .init(color: .clear, location: 1.0)
            ]), startPoint: edge == .bottom ? .top : .bottom, endPoint: edge))
    }
}

extension View {
    func fadedEdge(edge: UnitPoint) -> some View {
        self.modifier(FadedEdge(edge: edge))
    }
}

extension Color {
    static func blend(_ c1: Color, _ c2: Color, pct: Double) -> Color {
        guard let cc1 = UIColor(c1).cgColor.components, let cc2 = UIColor(c2).cgColor.components else { return c1 }
        let r = cc1[0] + (cc2[0] - cc1[0]) * CGFloat(pct)
        let g = cc1[1] + (cc2[1] - cc1[1]) * CGFloat(pct)
        let b = cc1[2] + (cc2[2] - cc1[2]) * CGFloat(pct)
        return Color(red: r, green: g, blue: b)
    }
}
