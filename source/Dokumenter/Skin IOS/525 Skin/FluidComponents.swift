//
//  FluidComponents.swift
//  525 Skin
//
//  Created by Martin Tømmerstigen on 30/01/2026.
//
import SwiftUI

struct FluidBackground: View {
    let snapshot: CoreSnapshot
    let signalColor: Color
    let intensity: Double
    let pulse: Double
    
    var body: some View {
        // SJEKK: Sover den? (Basert på flagget vi satte i Core)
        // I Core satte vi 'isProcessing = true' for sleep phase.
        // Eller vi kan sjekke om teksten er "..." eller "Zzz..."
        let isSleeping = snapshot.expression.isProcessing || snapshot.expression.textContent == "..."
        
        GeometryReader { geo in
            let coreHex = snapshot.resonance.dominantColorHex
            let coreColor = Color(hex: coreHex)
            
            // PUST:
            // Hvis våken: Raskere puls (styrt av Core)
            // Hvis sover: Veldig langsom, dyp pust (6-8 sekunder)
            let time = Date().timeIntervalSince1970
            let sleepBreath = (sin(time * 0.8) + 1.0) * 0.5 // Langsom bølge
            
            // Hvis den sover, bruker vi en egen "Drømme-farge" (Dyp Indigo)
            // i stedet for den svarte #050505 som Core sender.
            // Dette gjør at vi ser "drømmen" inni det svarte.
            let dreamColor = Color(hex: "#1A0033") // Dyp natt-lilla
            
            ZStack {
                // 1. BASE (The Void)
                Color.black.edgesIgnoringSafeArea(.all)
                
                if isSleeping {
                    // --- SLEEP MODE (Drømmen) ---
                    
                    // En svak, sentrert "sjelo-glorie" som puster
                    RadialGradient(
                        gradient: Gradient(colors: [
                            dreamColor.opacity(0.3 * sleepBreath), // Puster inn og ut
                            dreamColor.opacity(0.05),
                            Color.clear
                        ]),
                        center: .center,
                        startRadius: 10,
                        endRadius: geo.size.width * 0.6
                    )
                    .blur(radius: 50)
                    .transition(.opacity) // Myk overgang
                    
                } else {
                    // --- AWAKE MODE (Samspillet) ---
                    
                    // LAYER A: CORE
                    let breath = 1.0 + (pulse * 0.1)
                    ZStack {
                        coreColor
                            .opacity(0.6 + (pulse * 0.2))
                            .animation(.linear(duration: 2.0), value: coreColor)
                        
                        RadialGradient(
                            gradient: Gradient(colors: [
                                coreColor.opacity(0.1),
                                Color.black.opacity(0.95)
                            ]),
                            center: .center,
                            startRadius: 10,
                            endRadius: geo.size.height * 0.9
                        )
                    }
                    
                    // LAYER B: GUARDIAN (Ditt lys)
                    // Vises KUN når den er våken.
                    RadialGradient(
                        gradient: Gradient(colors: [
                            signalColor.opacity(intensity * 0.9),
                            signalColor.opacity(intensity * 0.3),
                            Color.clear
                        ]),
                        center: UnitPoint(x: 0.5, y: 0.85),
                        startRadius: 0,
                        endRadius: geo.size.width * (0.9 * breath)
                    )
                    .blendMode(.screen)
                    .offset(y: geo.size.height * 0.1)
                    .blur(radius: 40)
                }
            }
            .animation(.easeInOut(duration: 3.0), value: isSleeping) // 3 sekunder på å sovne/våkne
        }
    }
}

// (Behold extension Color(hex:) her hvis den ikke ligger et annet sted)
