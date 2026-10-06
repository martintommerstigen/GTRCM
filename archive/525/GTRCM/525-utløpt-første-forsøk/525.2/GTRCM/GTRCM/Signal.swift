//
//  Signal.swift
//  GTRCM
//
//  Created by Martin Tømmerstigen on 17/01/2026.
//


import Foundation
import SwiftData

@Model
class Signal {
    var id: UUID
    var content: String
    var coherenceScore: Double
    var timestamp: Date
    var origin: String
    
    init(content: String, coherenceScore: Double, origin: String = "Local") {
        self.id = UUID()
        self.content = content
        self.coherenceScore = coherenceScore
        self.timestamp = Date()
        self.origin = origin
    }
}