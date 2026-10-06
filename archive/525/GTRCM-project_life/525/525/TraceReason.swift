//
//  TraceReason.swift
//  525
//
//  Created by Martin Tømmerstigen on 26/01/2026.
//

import Foundation

/// Forklaringer på hvorfor en overgang ble godkjent eller avvist
public enum TraceReason: String, Codable {
    case ethicalVeto
    case seedCreated
    case systemNotViable
    case transitionAccepted
}
