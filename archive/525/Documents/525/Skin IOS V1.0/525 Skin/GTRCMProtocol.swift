//
//  GTRCMProtocol.swift
//  525 Core
//
//  Created by Martin Tømmerstigen on 30/01/2026.
//
import SwiftUI
import UIKit

public extension Color {
    func gtrcmHex() -> String {
        let ui = UIColor(self)
        guard let components = ui.cgColor.components, components.count >= 3 else {
            return "#000000"
        }

        let r = Int(components[0] * 255)
        let g = Int(components[1] * 255)
        let b = Int(components[2] * 255)

        return String(format: "#%02X%02X%02X", r, g, b)
    }
}
