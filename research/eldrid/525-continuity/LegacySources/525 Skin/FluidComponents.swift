//
//  FluidComponents.swift
//  525 Skin
//
//  Created by Martin Tømmerstigen on 30/01/2026.
//  Updated for GTRCM Protocol (Canvas Edition).
//

import SwiftUI

struct FluidBackground: View {
    // Vi beholder parameteren slik at FluidInterfaceView ikke klager,
    // men vi setter den til 'Any?' slik at den godtar 'nil'.
    var snapshot: Any? = nil
    
    // De nye direkte inngangene (Nervesystemet)
    var signalColor: Color
    var intensity: Double // Energi + Entropi (0.0 - 1.0)
    var pulse: Double     // Hjerteslag (0.0 - 1.0)
    
    var body: some View {
        TimelineView(.animation) { timeline in
            let time = timeline.date.timeIntervalSince1970
            
            ZStack {
                // 1. BASE (The Void)
                Color.black.edgesIgnoringSafeArea(.all)
                
                // 2. DEN LEVENDE VÆSKEN (Canvas Render)
                Canvas { context, size in
                    let w = size.width
                    let h = size.height
                    let mid = CGPoint(x: w / 2, y: h / 2)
                    
                    // Beregn "pust" basert på pulsen
                    // Lav puls = Langsom, dyp pust
                    // Høy puls = Rask, grunn pust
                    let breathSpeed = 1.0 + (pulse * 2.0)
                    let breathSize = sin(time * breathSpeed) * (10.0 + (pulse * 30.0))
                    
                    // A. HOVED-AURA (Kroppen)
                    var path = Path()
                    let baseSize: CGFloat = 200 + (intensity * 100)
                    
                    let rect = CGRect(
                        x: mid.x - (baseSize / 2) - breathSize,
                        y: mid.y - (baseSize / 2) - breathSize,
                        width: baseSize + (breathSize * 2),
                        height: baseSize + (breathSize * 2)
                    )
                    
                    path.addEllipse(in: rect)
                    
                    // Fargen er svakere i kantene (Fluid look)
                    context.fill(path, with: .color(signalColor.opacity(0.4 + (intensity * 0.2))))
                    
                    // B. KJERNEN (Sjelen) - Lyser sterkere
                    var corePath = Path()
                    let coreSize: CGFloat = 80 + (breathSize * 0.5)
                    
                    corePath.addEllipse(in: CGRect(
                        x: mid.x - (coreSize / 2),
                        y: mid.y - (coreSize / 2),
                        width: coreSize,
                        height: coreSize
                    ))
                    
                    context.fill(corePath, with: .color(signalColor.opacity(0.9)))
                    
                    // C. ENTROPI (Støy/Partikler) - Kun synlig ved høy energi/uro
                    if intensity > 0.4 {
                        let noiseCount = Int(intensity * 5)
                        for i in 0..<noiseCount {
                            let offsetTime = time + Double(i)
                            let orbitRad = 80.0 + (sin(offsetTime * 2.0) * 40.0)
                            let orbitX = cos(offsetTime * 3.0) * orbitRad
                            let orbitY = sin(offsetTime * 3.0) * orbitRad
                            
                            var noiseDot = Path()
                            noiseDot.addEllipse(in: CGRect(
                                x: mid.x + orbitX - 5,
                                y: mid.y + orbitY - 5,
                                width: 10,
                                height: 10
                            ))
                            
                            context.fill(noiseDot, with: .color(.white.opacity(0.6)))
                        }
                    }
                }
                .blur(radius: 50) // Dette skaper den "flytende" effekten
                .opacity(0.8)
                .blendMode(.screen) // Gjør fargene lysende
            }
        }
        .edgesIgnoringSafeArea(.all)
    }
}
