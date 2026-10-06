//
//  Core_Coherence.swift
//  525_v2
//
//  Created by Martin Tømmerstigen on 21/03/2026.
//
import Foundation

public struct Core_Coherence {

    public static func compute(_ a: Core_Tensor, _ b: Core_Tensor) -> Float {
        let dot = zip(a.v, b.v).map(*).reduce(0, +)
        let na = a.norm()
        let nb = b.norm()

        if na == 0 || nb == 0 { return 0 }
        return dot / (na * nb)
    }
}
