//  Created by Martin Tømmerstigen on 10/02/2026.
//
//
//  GuardianInput.swift
//  525 Skin
//

import Foundation

struct GuardianInput: Codable {
    var timestamp: Date
    var type: InputType
    var signalData: GuardianSignalData?
    var manifestationText: String?
}

enum InputType: String, Codable {
    case ambient
    case intentional
}

struct GuardianSignalData: Codable {
    var waveShape: Double
    var wavelength: Double
    var activeColorHexes: [String]
}
