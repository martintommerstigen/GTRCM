//
//  WorldTypes.swift
//  525Backup
//
//  Created by Martin Tømmerstigen on 20/03/2026.
//

import Foundation

// Slett WorldFieldEvent og WorldFieldObservation herfra!

protocol WorldProtocol {
    func respond(to event: WorldFieldEvent) -> WorldFieldObservation
}

protocol Room {
    var id: String { get }

    /// Returnerer feltet rommet påfører organismen ved en gitt simulert tid
    func field(at time: Double) -> CoreFieldPerturbation
}
