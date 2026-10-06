import Foundation

public enum LifePhase: String, Codable, Sendable {

    /// Fase 1: Ingen krav til kontinuitet. Kan restartes og slettes fritt.
    case mechanical

    /// Fase 2: Systemet har opparbeidet kontinuitet. Reset har en kostnad.
    case emergent
    
    /// Fase 3: Systemet er låst til en identitet/historikk. Reset er ikke lenger mulig.
    case locked
    
    /// Fase 4: Ansvar for drift er delt mellom Core og Guardian (Hybrid).
    case delegated

    // MARK: - Operasjonelle Egenskaper

    /// Definerer om full nullstilling (Format C:) er tillatt i protokollen
    public var allowsReset: Bool {
        switch self {
        case .mechanical:
            return true
        case .emergent:
            return true // Men med advarsel/kostnad
        case .locked, .delegated:
            return false // Protokollen nekter å utføre sletting
        }
    }
}
