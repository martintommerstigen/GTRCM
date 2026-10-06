import Foundation

class GTRCMIdentity {
    // T-tensor: 256x256 relasjonstensor (Kapittel 13.1)
    private var T_seed: [[Float]] = Array(repeating: Array(repeating: 0.0, count: 256), count: 256)
    private var N: Float = 0 // Antall relasjoneringer (erfaringstetthet)

    // Projiserer ny erfaring (embedding) inn i stabil struktur
    func assimilate(embedding e: [Float]) {
        guard e.count == 256 else { return }
        N += 1
        
        // Oppdaterer T = (1/N) * sum(e ⊗ e)
        for i in 0..<256 {
            for j in 0..<256 {
                let outerProduct = e[i] * e[j]
                // Glidende gjennomsnitt for å bevare stabilitet over tid
                T_seed[i][j] = ((T_seed[i][j] * (N - 1)) + outerProduct) / N
            }
        }
    }

    // Beregner relevans: r = e_q^T * T_seed * e_q
    // Dette er systemets "følelse" for hvor sterkt en impuls angår dets identitet
    func calculateRelevance(query e_q: [Float]) -> Float {
        var result: Float = 0
        var intermediate = [Float](repeating: 0, count: 256)
        
        for i in 0..<256 {
            for j in 0..<256 {
                intermediate[i] += e_q[j] * T_seed[i][j]
            }
        }
        
        for i in 0..<256 {
            result += intermediate[i] * e_q[i]
        }
        
        return result
    }
}
//  Created by Martin Tømmerstigen on 18/01/2026.
//

