//
//  WorldContainer.swift
//  525Backup
//
//  Created by Martin Tømmerstigen on 20/03/2026.
//

import Foundation

final class WorldContainer {

    private let rooms: [Room]
    private let entryThreshold: Double

    init(rooms: [Room], entryThreshold: Double) {
        self.rooms = rooms
        self.entryThreshold = entryThreshold
    }

    func bestRoom(for coherence: Double, at time: Double) -> Room? {

        var bestRoom: Room?
        var bestScore: Double = 0

        for room in rooms {

            let field = room.field(at: time)

            // Resonans mellom organismens koherens og rommets felt
            let resonance = 1.0 - abs(field.coherence - coherence)

            if resonance > bestScore {
                bestScore = resonance
                bestRoom = room
            }
        }

        // Økologisk adgang: organismen må resonere nok med rommet
        guard bestScore >= entryThreshold else {
            return nil
        }

        return bestRoom
    }
}

extension WorldContainer: WorldProtocol {

    func respond(to event: WorldFieldEvent) -> WorldFieldObservation {

        // WorldProtocol gir oss ikke tid → bruk nøytral verdi
        let time: Double = 0

        if let room = bestRoom(for: event.coherence, at: time) {

            let field = room.field(at: time)

            return WorldFieldObservation(
                ambientEntropy: field.entropy,
                ambientCoherence: field.coherence,
                temporalDrift: 0
            )
        }

        // Fallback hvis organismen ikke resonnerer med noen rom
        return WorldFieldObservation(
            ambientEntropy: 0,
            ambientCoherence: 0,
            temporalDrift: 0
        )
    }
}
