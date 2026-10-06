//
//  Skin_State.swift
//  525_v3
//
//  Created by Martin Tømmerstigen on 23/03/2026.
//

import simd

struct Skin_State {

    var coherence: Float
    var energy: Float
    var flow: Float
    var direction: SIMD3<Float>

    static let zero = Skin_State(
        coherence: 0,
        energy: 0,
        flow: 0,
        direction: SIMD3<Float>(0, 0, 1)
    )
}
