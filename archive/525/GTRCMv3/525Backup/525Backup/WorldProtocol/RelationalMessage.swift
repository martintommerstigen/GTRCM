//
//  RelationalMessage.swift
//  525Backup
//
//  Created by Martin Tømmerstigen on 20/03/2026.
//

import Foundation

struct RelationalMessage {
    var nodeId: UInt128
    var coherence: Float
    var markovExtent: Float  // 4 bytes for å matche Rust-layouten
    var vector: [Float]      // 6 x 4 = 24 bytes

    func encode() -> Data {
        precondition(vector.count == 6)

        var data = Data(capacity: 48)

        // 🔥 Riktig u128 → little endian (LSB først)
        var low = nodeId.low.littleEndian
        var high = nodeId.high.littleEndian

        withUnsafeBytes(of: &low) { data.append(contentsOf: $0) }
        withUnsafeBytes(of: &high) { data.append(contentsOf: $0) }

        // f32 → IEEE754 little endian
        var coh = coherence
        withUnsafeBytes(of: &coh) {
            data.append(contentsOf: $0)
        }

        var extent = markovExtent
        withUnsafeBytes(of: &extent) {
            data.append(contentsOf: $0)
        }

        for v in vector {
            var val = v
            withUnsafeBytes(of: &val) {
                data.append(contentsOf: $0)
            }
        }

        return data
    }
}
