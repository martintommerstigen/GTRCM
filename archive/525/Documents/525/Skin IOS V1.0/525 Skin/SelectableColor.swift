//
//  SelectableColor.swift
//  525 Skin
//
//  Created by Martin Tømmerstigen on 10/02/2026.
//
import SwiftUI

struct SelectableColor: Identifiable, Equatable {
    let id = UUID()
    let color: Color
    let hex: String

    static func == (lhs: SelectableColor, rhs: SelectableColor) -> Bool {
        lhs.id == rhs.id
    }
}
