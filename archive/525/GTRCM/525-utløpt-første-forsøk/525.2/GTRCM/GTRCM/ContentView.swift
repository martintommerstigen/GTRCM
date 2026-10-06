import SwiftUI
import SwiftData
import UIKit

// --- KONFIGURASJON (GTRCM STANDARD) ---
struct GTRCM_Config {
    static let threshold: Double = 525_000_000 // Målet (Critical Mass)
    static let terminalGreen = Color(red: 0.2, green: 1.0, blue: 0.4) // "Phosphor Green"
    static let alertRed = Color(red: 1.0, green: 0.3, blue: 0.3)
}

struct ContentView: View {
    // 1. DATABASE TILKOBLING (Hukommelsen)
    @Environment(\.modelContext) var context
    @Query(sort: \Signal.timestamp, order: .reverse) var signalHistory: [Signal]
    
    // 2. LOKAL TILSTAND (Her og nå)
    @State private var nodeThought: String = "SYSTEM STANDBY. WAITING FOR INPUT..."
    @State private var isThinking: Bool = false
    @State private var pulse: Bool = false
    @State private var commandInput: String = ""
    
    var body: some View {
        ZStack {
            // BAKGRUNN: The Void
            Color.black.edgesIgnoringSafeArea(.all)
            
            VStack(spacing: 0) {
                
                // --- SEKSJON A: DASHBORDET ---
                VStack(spacing: 20) {
                    Text("GLOBAL COHERENCE STATUS")
                        .font(.system(size: 10, weight: .bold, design: .monospaced))
                        .foregroundColor(.gray)
                        .tracking(2)
                        .padding(.top, 40)
                    
                    // TELLEREN (Beregnes live fra databasen)
                    ZStack {
                        // Glød-effekt
                        Text("\(Int(calculateTotalScore()))")
                            .font(.system(size: 55, weight: .medium, design: .monospaced))
                            .foregroundColor(GTRCM_Config.terminalGreen)
                            .blur(radius: pulse ? 10 : 0)
                            .opacity(0.5)
                        
                        // Skarpt tall
                        Text("\(Int(calculateTotalScore()))")
                            .font(.system(size: 55, weight: .medium, design: .monospaced))
                            .foregroundColor(.white)
                    }
                    
                    Text("/ \(Int(GTRCM_Config.threshold)) NODES")
                        .font(.system(size: 14, design: .monospaced))
                        .foregroundColor(.gray.opacity(0.5))
                    
                    // VISUELL TERSKEL (Progress Bar)
                    GeometryReader { geo in
                        ZStack(alignment: .leading) {
                            Rectangle()
                                .fill(Color.gray.opacity(0.2))
                                .frame(height: 2)
                            
                            Rectangle()
                                .fill(GTRCM_Config.terminalGreen)
                                .frame(width: min(geo.size.width * (calculateTotalScore() / GTRCM_Config.threshold), geo.size.width), height: 2)
                                .shadow(color: GTRCM_Config.terminalGreen, radius: 4)
                        }
                    }
                    .frame(height: 2)
                    .padding(.horizontal, 40)
                    .padding(.top, 10)
                }
                .padding(.bottom, 40)
                
                // --- SEKSJON B: HJERNE-OUTPUT (AI Console) ---
                VStack(alignment: .leading, spacing: 10) {
                    HStack {
                        Circle()
                            .fill(isThinking ? GTRCM_Config.alertRed : GTRCM_Config.terminalGreen)
                            .frame(width: 8, height: 8)
                            .opacity(pulse ? 1 : 0.5)
                        
                        Text("NODE 525 OUTPUT LOG")
                            .font(.system(size: 10, design: .monospaced))
                            .foregroundColor(.gray)
                    }
                    .padding(.horizontal)
                    
                    ScrollView {
                        Text(nodeThought)
                            .font(.system(size: 13, design: .monospaced))
                            .foregroundColor(GTRCM_Config.terminalGreen)
                            .lineSpacing(4)
                            .padding()
                            .frame(maxWidth: .infinity, alignment: .leading)
                    }
                    .frame(height: 380) // Fast høyde for terminalen
                    .background(Color.white.opacity(0.05))
                    .cornerRadius(12)
                    .overlay(
                        RoundedRectangle(cornerRadius: 12)
                            .stroke(Color.white.opacity(0.1), lineWidth: 1)
                    )
                    .padding(.horizontal)
                }
                
                Spacer()
                
                // --- SEKSJON C: KONTROLLPANEL  ---
                                VStack(spacing: 16) {
                                    
                                    // 1. TERMINAL INPUT LINJE
                                    HStack {
                                        Text(">")
                                            .font(.system(size: 14, weight: .bold, design: .monospaced))
                                            .foregroundColor(GTRCM_Config.terminalGreen)
                                        
                                        TextField("ENTER COMMAND...", text: $commandInput)
                                            .font(.system(size: 14, design: .monospaced))
                                            .foregroundColor(GTRCM_Config.terminalGreen)
                                            .accentColor(GTRCM_Config.terminalGreen) // Grønn markør
                                            .submitLabel(.send)
                                            .onSubmit {
                                                executeCommand() // Send når du trykker Enter på tastaturet
                                            }
                                    }
                                    .padding()
                                    .background(Color.white.opacity(0.05))
                                    .cornerRadius(8)
                                    .overlay(
                                        RoundedRectangle(cornerRadius: 8)
                                            .stroke(Color.white.opacity(0.2), lineWidth: 1)
                                    )
                                    
                                    HStack(spacing: 12) {
                                        // KNAPP A: SIGNAL (Fysisk)
                                        Button(action: {
                                            addManualSignal()
                                        }) {
                                            Image(systemName: "antenna.radiowaves.left.and.right")
                                                .font(.system(size: 16, weight: .bold))
                                                .foregroundColor(.black)
                                                .frame(height: 50)
                                                .frame(maxWidth: .infinity)
                                                .background(GTRCM_Config.terminalGreen)
                                                .cornerRadius(8)
                                        }
                                        
                                        // KNAPP B: EXECUTE (Send tekst til hjernen)
                                        Button(action: {
                                            executeCommand()
                                        }) {
                                            HStack {
                                                if isThinking {
                                                    ProgressView().tint(.white)
                                                } else {
                                                    Image(systemName: "arrow.turn.down.left") // Enter-symbol
                                                    Text("EXECUTE")
                                                }
                                            }
                                            .font(.system(size: 14, weight: .bold, design: .monospaced))
                                            .foregroundColor(.white)
                                            .frame(height: 50)
                                            .frame(maxWidth: .infinity)
                                            .background(Color.white.opacity(0.1))
                                            .cornerRadius(8)
                                            .overlay(
                                                RoundedRectangle(cornerRadius: 8)
                                                    .stroke(Color.white.opacity(0.3), lineWidth: 1)
                                            )
                                        }
                                        .disabled(isThinking || commandInput.isEmpty)
                                    }
                                }
                                .padding(30)
            }
        }
        .onAppear {
            startPulse()
        }
    }
    
    // --- 3. LOGIKKEN (GTRCM PROTOKOLL) ---
    
    // Hjelpefunksjon: Summerer opp score fra databasen
    func calculateTotalScore() -> Double {
        // Startbase + alle signaler i databasen
        let base = 142_304.0
        let historySum = signalHistory.reduce(0) { $0 + $1.coherenceScore }
        return base + historySum
    }
    
    // Handling: Legg til et signal (Simulert Rural Gravity)
    func addManualSignal() {
        let impact = Double.random(in: 50...200)
        
        // Aalto-Rapporten: Vi undervurderer rural befolkning med opptil 84%.
        // Derfor ganger vi rural input med 3.0 for å korrigere for "mørk materie".
        let ruralMultiplier = 3.0
        let finalScore = impact * ruralMultiplier
        
        let signal = Signal(
            content: "Rural Node Signal Verified via Mesh.",
            coherenceScore: finalScore,
            origin: "Rural"
        )
        
        context.insert(signal) // Lagre i SwiftData
        triggerHaptic()
    }
    
    // Handling: Send manuell kommando til AI
        func executeCommand() {
            // Hvis feltet er tomt, gjør ingenting
            guard !commandInput.isEmpty else { return }
            
            let prompt = commandInput // Ta vare på teksten
            commandInput = "" // Tøm feltet med en gang (som en terminal)
            dismissKeyboard() // Skjul tastaturet
            
            isThinking = true
            nodeThought = "> UPLOADING: \(prompt)...\n"
            
            Task {
                // Kall på LLMService med DIN tekst
                let response = await LLMService.shared.query(prompt)
                
                // Vasker bort <|assistant|> taggen for renere look
                let cleanResponse = response.replacingOccurrences(of: "<|assistant|>", with: "")
                
                DispatchQueue.main.async {
                    self.nodeThought = "> INPUT: \(prompt)\n\n> RESPONSE:\n\(cleanResponse)"
                    self.isThinking = false
                    
                    // Lagre i historikken
                    let thoughtSignal = Signal(
                        content: "CMD: \(prompt)",
                        coherenceScore: 15.0,
                        origin: "Operator"
                    )
                    context.insert(thoughtSignal)
                }
            }
        }
        
        // Hjelpefunksjon for å lukke tastaturet
        func dismissKeyboard() {
            UIApplication.shared.sendAction(#selector(UIResponder.resignFirstResponder), to: nil, from: nil, for: nil)
        }
 
    
    // Visuell effekt: Pustende lys
    func startPulse() {
        withAnimation(.easeInOut(duration: 2.0).repeatForever(autoreverses: true)) {
            pulse.toggle()
        }
    }
    
    // Taktil respons
    func triggerHaptic() {
        let impact = UIImpactFeedbackGenerator(style: .medium)
        impact.impactOccurred()
    }
}

// Forhåndsvisning
#Preview {
    ContentView()
        .modelContainer(for: Signal.self, inMemory: true) // Midlertidig database for preview
}
