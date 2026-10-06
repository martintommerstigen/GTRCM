import SwiftUI

struct FluidInterfaceView: View {
    @StateObject private var nerves = SocketCoreService()
    
    @State private var level: Int = 0
    @State private var textInput: String = ""
    @State private var waveShape: Double = 0.5
    @State private var wavelength: Double = 0.5
    @State private var colorNodes: [ColorNode] = []
    
    var body: some View {
        let currentClimateColor = nerves.roomClimate?.color ?? Color(red: 0.1, green: 0, blue: 0)
        let roomType = nerves.roomClimate?.roomType ?? 0
        
        ZStack {
            currentClimateColor.edgesIgnoringSafeArea(.all)
                .overlay(Circle().stroke(Color.white.opacity(0.1), lineWidth: 1)
                    .scaleEffect(CGFloat(1.0 + (nerves.roomClimate?.pressure ?? 0))).opacity(0.3))
            
            VStack {
                Text(nerves.currentSnapshot.expression.textContent)
                    .font(.system(size: 24, weight: .light, design: .serif)).foregroundColor(.white.opacity(0.8))
                    .padding(40).frame(maxWidth: .infinity, alignment: .leading)
                Spacer()
            }
            
            RondellWheel(level: $level, textInput: $textInput, isMessageSent: .constant(false), waveShape: $waveShape, wavelength: $wavelength, colorNodes: $colorNodes, liveSignalColor: currentClimateColor, roomType: roomType, onSend: {}, onSwipeReset: { textInput = "" })
        }.statusBar(hidden: true)
    }
}
