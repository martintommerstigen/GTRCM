//
//  UInt128.swift
//  525Backup
//
//  Created by Martin Tømmerstigen on 20/03/2026.
//

import Foundation

struct UInt128 {

    var low: UInt64
    var high: UInt64

    init(uuid: UUID) {

        let bytes = uuid.uuid

        self.low =
            UInt64(bytes.8) |
            UInt64(bytes.9) << 8 |
            UInt64(bytes.10) << 16 |
            UInt64(bytes.11) << 24 |
            UInt64(bytes.12) << 32 |
            UInt64(bytes.13) << 40 |
            UInt64(bytes.14) << 48 |
            UInt64(bytes.15) << 56

        self.high =
            UInt64(bytes.0) |
            UInt64(bytes.1) << 8 |
            UInt64(bytes.2) << 16 |
            UInt64(bytes.3) << 24 |
            UInt64(bytes.4) << 32 |
            UInt64(bytes.5) << 40 |
            UInt64(bytes.6) << 48 |
            UInt64(bytes.7) << 56
    }

    var littleEndian: UInt128 { self }
}
