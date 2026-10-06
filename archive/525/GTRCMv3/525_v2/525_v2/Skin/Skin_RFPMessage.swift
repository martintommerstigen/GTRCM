//
//  Skin_RFPMessage.swift
//  525_v2
//
//  Created by Martin Tømmerstigen on 21/03/2026.
//

import Foundation

public struct Skin_RFPMessage {
    public var nodeIdLow: UInt64
    public var nodeIdHigh: UInt64
    public var coherence: Float
    public var markov: Float
    public var vector: [Float]

    public init(nodeIdLow: UInt64,
                nodeIdHigh: UInt64,
                coherence: Float,
                markov: Float,
                vector: [Float]) {
        self.nodeIdLow = nodeIdLow
        self.nodeIdHigh = nodeIdHigh
        self.coherence = coherence
        self.markov = markov
        self.vector = vector
    }
}
