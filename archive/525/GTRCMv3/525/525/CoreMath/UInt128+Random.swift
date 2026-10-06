//
//  UInt128+Random.swift
//  525
//
//  Created by Martin Tømmerstigen on 19/03/2026.
//
import Foundation

extension UInt128 {
    static func random() -> UInt128 {
        UInt128(uuid: UUID())
    }
}
