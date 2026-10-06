//
//  CoreInterface.swift
//  525
//
//  Created by Martin Tømmerstigen on 10/02/2026.
//
import Foundation

protocol CoreInterface {
    func step()
    func currentState() -> CoreState
    func observe() -> CoreFieldObservation
    func apply(_ perturbation: CoreFieldPerturbation)
}
