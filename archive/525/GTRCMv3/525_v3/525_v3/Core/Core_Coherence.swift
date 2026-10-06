//
//  Core_Coherence.swift
//  525_v3
//
//  Created by Martin Tømmerstigen on 23/03/2026.
//

struct Core_Coherence {

    static func pair(_ a: Core_Tensor, _ b: Core_Tensor) -> Float {
        let na = a.norm()
        let nb = b.norm()

        if na == 0 || nb == 0 { return 0 }

        return a.dot(b) / (na * nb)
    }
}
