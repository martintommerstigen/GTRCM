//
//  Core_StepEngine.swift
//  525_v2
//
//  Created by Martin Tømmerstigen on 21/03/2026.
//
import Foundation

public final class Core_StepEngine {

    public var alpha: Float = 0.05
    public var beta: Float = 0.02
    public var gamma: Float = 0.01

    public init() {}

    public func step(field: Core_Field, dt: Float) {
        field.applyStep(
            alpha: alpha,
            beta: beta,
            gamma: gamma,
            dt: dt
        )
    }
}
