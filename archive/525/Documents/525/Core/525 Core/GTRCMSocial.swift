//
//  GTRCMSocial.swift
//  525 Core
//
//  Created by Martin Tømmerstigen on 31/01/2026.
//
import Foundation

// MARK: - 1. THE CONTEXT VECTOR
// "Fysiologi, ikke sladder."
// Dette er datapakken noder deler for å gi kontekst til tilstanden sin.

struct ContextVector: Codable, Sendable {
    // A. Indre Trykk (0.0 - 1.0)
    // Hvor mye kjemper systemet med seg selv? (Sykdom, tankekjør, angst)
    let internalPressure: Double
    
    // B. Ytre Last (0.0 - 1.0)
    // Hvor mye press kommer utenfra? (Jobb, støy, tidsfrister)
    let externalLoad: Double
    
    // C. Relasjonelt Fokus (Optional)
    // Hvis denne er satt, handler stresset om mottakeren.
    // Hvis denne er nil, handler det om noe annet.
    let relationalFocusID: UUID?
    
    // D. Energireserve (Kjent fra Core, men viktig for kontekst)
    let energyLevel: Double
}

// MARK: - 2. THE SOCIAL INTERPRETER
// "Optikken som korrigerer feilslutninger."
// Denne logikken oversetter tallene over til begreper vi kan vise i Skin.

struct SocialInterpreter {
    
    static func interpret(vector: ContextVector, myID: UUID) -> String {
        
        // 1. Sjekk om det handler om MEG
        let isAboutMe = (vector.relationalFocusID == myID)
        
        if isAboutMe {
            // Det er personlig.
            // Her må vi være ærlige, men konstruktive.
            if vector.internalPressure > 0.8 { return "FRIKSJON" } // Konflikt
            if vector.energyLevel < 0.2 { return "AVSTAND" }       // Trekker seg unna
            return "KONTAKT" // Normal fokus
            
        } else {
            // DET ER IKKE OM MEG. (Det magiske øyeblikket)
            // Her korrigerer vi "Fundamental Attribution Error".
            
            // Scenario A: Høy ytre last
            if vector.externalLoad > 0.8 {
                return "TUNG" // "Det er ikke deg, det er verden."
            }
            
            // Scenario B: Høy indre kamp
            if vector.internalPressure > 0.8 {
                return "KAMP" // "Han kjemper med seg selv."
            }
            
            // Scenario C: Lav energi
            if vector.energyLevel < 0.15 {
                return "TOM" // "Batteriet er flatt."
            }
            
            return "SØKENDE" // Nøytral, men opptatt
        }
    }
}
