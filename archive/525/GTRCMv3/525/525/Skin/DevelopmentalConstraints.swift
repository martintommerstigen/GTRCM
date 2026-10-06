//
//  DevelopmentalConstraints.swift
//  525
//
//  Created by Martin Tømmerstigen on 19/03/2026.
//

import Foundation

struct DevelopmentalConstraints {

    var allowHighRepetition: Bool = true
    var allowLowVariation: Bool = true

    mutating func update(pressure: Float) {

        if pressure > 0.7 {
            allowHighRepetition = false
            allowLowVariation = false
        } else {
            allowHighRepetition = true
            allowLowVariation = true
        }

        print("""
        [CONSTRAINTS]
        pressure: \(pressure)
        repetition: \(allowHighRepetition)
        variation: \(allowLowVariation)
        """)
    }
}
