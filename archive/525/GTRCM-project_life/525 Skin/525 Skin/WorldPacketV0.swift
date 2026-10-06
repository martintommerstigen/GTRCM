//
//  WorldPacketV0.swift
//  525 Skin
//
//  Created by Martin Tømmerstigen on 06/02/2026.
//

import Foundation
import SwiftUI

struct WorldPacketV0 {
    let roomType: Int
    let pressure: Float
    let color: Color
    let inertia: Float

    init?(from data: Data) {
        guard data.count >= 26 else { return nil }

        roomType = Int(data[1])
        pressure = data.withUnsafeBytes { $0.load(fromByteOffset: 2, as: Float.self) }

        let r = data.withUnsafeBytes { $0.load(fromByteOffset: 6, as: Float.self) }
        let g = data.withUnsafeBytes { $0.load(fromByteOffset: 10, as: Float.self) }
        let b = data.withUnsafeBytes { $0.load(fromByteOffset: 14, as: Float.self) }

        color = Color(red: Double(r), green: Double(g), blue: Double(b))
        inertia = data.withUnsafeBytes { $0.load(fromByteOffset: 22, as: Float.self) }
    }
}
