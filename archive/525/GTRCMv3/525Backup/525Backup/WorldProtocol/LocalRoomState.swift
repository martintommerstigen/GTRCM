//
//  LocalRoomState.swift
//  525Backup
//
//  Created by Martin Tømmerstigen on 20/03/2026.
//

import Foundation

struct LocalRoomState {
    var ambientCoherence: Double = 0.5
    var ambientEntropy: Double = 0.4
    var fieldStability: Double = 0.0
    var coherenceMemory: Double = 0.0
    
    // Forrige tilstand for å beregne viskositet (derivert)
    private var lastEntityCoherence: Double = 0.5
    
    // --- Personlighetsparametere (GTRCM Kontrollvariabler) ---
    let memoryThreshold: Double = 0.6  // Økt terskel for ekte fase-lås
    let decayRate: Double = 0.02       // Hvor fort minnet integreres
    let viscosityStrength: Double = 2.0 // Motstand mot raske endringer (vår nye "støtdemper")
    
    mutating func update(with entityCoherence: Double) {
        let dt: Double = 0.05 // Antatt tick-rate
        
        // 1. BEREGN VISKOSITET (Temporal derivert)
        // Straffer hastigheten på endringen i koherens
        let velocity = abs(entityCoherence - lastEntityCoherence) / dt
        let dynamicViscosity = pow(velocity, 2) * viscosityStrength
        
        // 2. FILTRERT RESONANS (Informasjons-portvokter)
        // Raske bevegelser (støy) filtreres bort fra identitets-integratoren
        let instantResonance = 1.0 - abs(entityCoherence - ambientCoherence)
        let dampedResonance = instantResonance / (1.0 + dynamicViscosity)
        
        // 3. AKKUMULER MINNE (Hysterese-leddet)
        coherenceMemory = (coherenceMemory * (1.0 - decayRate)) + (dampedResonance * decayRate)
        
        // 4. FASEOVERGANG OG STABILITET
        // Vi bruker en myk terskel-funksjon for å låse feltet
        if coherenceMemory > memoryThreshold {
            let growth = (coherenceMemory - memoryThreshold) * 0.1
            fieldStability = min(1.0, fieldStability + growth)
        } else {
            fieldStability *= 0.95 // Feltet fordamper hvis resonansen er borte
        }
        
        // 5. DYNAMISK TREGHET (Masse-effekt)
        // Feltet stivner (viskositet) og holder fast (stabilitet)
        let totalResistance = (0.1 + fieldStability) * (1.0 + dynamicViscosity)
        let inertia = 0.01 / totalResistance
        
        // 6. EKTE ATTRACTOR: Feltet trekker 525 mot sin egen historie
        // Hvis stabiliteten er høy, fungerer ambientCoherence som en strikk
        ambientCoherence += (entityCoherence - ambientCoherence) * inertia
        
        // 7. ENTROPI OG ENERGIEFFEKTIVITET
        // Entropien faller med stabilitet, men øker med friksjon (viskositet)
        let structuralEntropy = 0.4 * (1.0 - fieldStability * 0.8)
        ambientEntropy = structuralEntropy + (dynamicViscosity * 0.1)
        
        // Lagre til neste tick
        lastEntityCoherence = entityCoherence
    }
}
