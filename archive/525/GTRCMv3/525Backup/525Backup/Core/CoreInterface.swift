//
//  CoreInterface.swift
//  525Backup
//
//  Created by Martin Tømmerstigen on 20/03/2026.
//

import Foundation

protocol CoreInterface {

    /// Skin påvirker Core
    func apply(_ field: CoreFieldPerturbation)

    /// Skin observerer Core (passivt)
    func observe() -> CoreFieldObservation
}
