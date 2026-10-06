//
//  GuardianInput.swift
//  525
//
//  Created by Martin Tømmerstigen on 10/02/2026.
//
import Foundation

final class GuardianInput {

    func process(_ text: String) -> String {
        text
            .lowercased()
            .trimmingCharacters(in: .whitespacesAndNewlines)
    }
}
