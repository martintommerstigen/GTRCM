import SwiftUI

// --- KONFIGURASJON AV NODEN ---
struct GTRCM_Config {
    static let threshold: Double = 525_000_000 // Målet
    static let baseColor = Color.green // Fargen på liv/koherens
    static let warningColor = Color.red // Fargen på entropi/støy
}

struct ContentView: View {
    
    // --- 1. TILSTANDEN (STATE) ---
    // Her lever "Betingelseskroppen". Dette er variablene som endres.
    @State private var currentCoherence: Double = 142_304 // Startverdi
    @State private var isPulseActive: Bool = false
    
    // --- 2. GEOMETRIEN (BODY) ---
    // Dette er hvordan tilstanden ser ut for det blotte øye.
    var body: some View {
        ZStack {
            // A. BAKGRUNN (Det uendelige rommet)
            Color.black
                .edgesIgnoringSafeArea(.all)
            
            VStack(spacing: 40) {
                
                // B. INSTRUMENTET (Tellere)
                VStack(spacing: 10) {
                    Text("GLOBAL COHERENCE")
                        .font(.system(size: 14, weight: .bold, design: .monospaced))
                        .foregroundColor(.gray)
                        .tracking(2) // Øker avstand mellom bokstaver
                    
                    Text("\(Int(currentCoherence))")
                        .font(.system(size: 60, weight: .light, design: .monospaced))
                        .foregroundColor(currentCoherence >= GTRCM_Config.threshold ? GTRCM_Config.baseColor : .white)
                        .shadow(color: GTRCM_Config.baseColor.opacity(isPulseActive ? 0.8 : 0), radius: 20)
                    
                    Text("/ \(Int(GTRCM_Config.threshold))")
                        .font(.system(size: 18, weight: .medium, design: .monospaced))
                        .foregroundColor(.gray.opacity(0.5))
                }
                
                // C. VISUALISERING AV TERSKEL (Progress Bar)
                GeometryReader { geometry in
                    ZStack(alignment: .leading) {
                        Rectangle()
                            .frame(width: geometry.size.width, height: 4)
                            .opacity(0.3)
                            .foregroundColor(.gray)
                        
                        Rectangle()
                            .frame(width: min(CGFloat(self.currentCoherence / GTRCM_Config.threshold) * geometry.size.width, geometry.size.width), height: 4)
                            .foregroundColor(GTRCM_Config.baseColor)
                            .animation(.linear, value: currentCoherence)
                    }
                }
                .frame(height: 4)
                .padding(.horizontal, 40)
                
                // D. INTERAKSJON (Simulering av input)
                Button(action: {
                    // Her simulerer vi at en node sender sannhet inn i systemet
                    addResonance()
                }) {
                    Text("VALIDATE SIGNAL")
                        .font(.system(size: 16, weight: .bold, design: .monospaced))
                        .padding()
                        .frame(width: 200)
                        .background(Color.white.opacity(0.1))
                        .foregroundColor(.white)
                        .cornerRadius(12)
                        .overlay(
                            RoundedRectangle(cornerRadius: 12)
                                .stroke(Color.white.opacity(0.2), lineWidth: 1)
                        )
                }
                .buttonStyle(.plain)
                .padding(.top, 50)
            }
        }
        .onAppear {
            startPulse()
        }
    }
    
    // --- 3. LOGIKKEN (FUNKSJONER) ---
    
    func addResonance() {
        // Simulerer at vi legger til "Rural Gravity" (3.0 vekting)
        let input = Double.random(in: 100...5000) * 3.0
        withAnimation(.spring()) {
            currentCoherence += input
        }
    }
    
    func startPulse() {
        // En enkel "hjerteslag"-animasjon
        withAnimation(Animation.easeInOut(duration: 2.0).repeatForever(autoreverses: true)) {
            isPulseActive.toggle()
        }
    }
}

// Forhåndsvisning i Xcode
struct ContentView_Previews: PreviewProvider {
    static var previews: some View {
        ContentView()
    }
}
