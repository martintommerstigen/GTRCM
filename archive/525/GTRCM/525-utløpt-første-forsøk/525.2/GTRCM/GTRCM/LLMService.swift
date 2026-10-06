//
//  LLMService.swift
//  GTRCM
//
//  Created by Martin Tømmerstigen on 17/01/2026.
//

import Foundation
import LLM

class LLMService {
    static let shared = LLMService()
    private var bot: LLM?
    
    // System-instruks (Nodens sjel)
    let systemPrompt = "You are Node 525. Answer briefly and logically."

    func ignite() {
        // SJEKK FILNAVNET: Må matche filen i listen til venstre 100%
        if let url = Bundle.main.url(forResource: "Phi-3-mini-4k-instruct-q4", withExtension: "gguf") {
            
            // Start hjernen
            bot = LLM(from: url, template: .chatML(systemPrompt))
            print(">>> 525 BRAIN: Online (Local Logic).")
            
        } else {
            print(">>> 525 ERROR: Fant ikke .gguf filen!")
        }
    }
    
    func query(_ input: String) async -> String {
            if bot == nil { ignite() }
            guard let bot = bot else { return "Brain offline." }
            
            // VI TVINGER INN FORMATET MANUELT
            // Dette er "ChatML"-språket som Phi-3 forstår.
            // Vi pakker inn din tekst i <|user|> tags.
            let formattedPrompt = "<|user|>\n\(input)<|end|>\n<|assistant|>"
            
            // Nå ber vi den fullføre "assistentens" svar
            let response = await bot.getCompletion(from: formattedPrompt)
            
            // Vasker svaret
            let cleanResponse = response
                .replacingOccurrences(of: "<|assistant|>", with: "")
                .replacingOccurrences(of: "<|user|>", with: "")
                .trimmingCharacters(in: .whitespacesAndNewlines)
                
            return cleanResponse
        }
}
