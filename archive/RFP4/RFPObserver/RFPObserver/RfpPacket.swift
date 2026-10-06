//
//  RfpPacket.swift
//  RFPObserver
//
//  Created by Martin Tømmerstigen on 29/03/2026.
//

import Foundation

struct RfpPacket {
    let frequency: Float
    let phase: Float
    let amplitude: Float
    let coherence: Float
    let vector: [Float]

    static func from(data: Data) -> RfpPacket? {
        if data.count < 40 { return nil }

        func read(_ offset: Int) -> Float {
            return data.withUnsafeBytes {
                $0.load(fromByteOffset: offset, as: Float.self)
            }
        }

        return RfpPacket(
            frequency: read(0),
            phase: read(4),
            amplitude: read(8),
            coherence: read(12),
            vector: [
                read(16), read(20), read(24),
                read(28), read(32), read(36)
            ]
        )
    }
}
