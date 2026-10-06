//
//  Core_StepEngine.swift
//  525_v3
//
//  Created by Martin Tømmerstigen on 23/03/2026.
//
final class Core_StepEngine {

    private(set) var field: Core_Field

    init(field: Core_Field) {
        self.field = field
    }

    func step() {
        field = Core_Interaction.step(field: field)
    }
}
