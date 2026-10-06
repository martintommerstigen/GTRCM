//
//  GenomeStore.swift
//  525Backup
//
//  Created by Martin Tømmerstigen on 20/03/2026.
//

import Foundation

final class GenomeStore {

    static let shared = GenomeStore()
    private let key = "core_genome_v1"

    func save(_ genome: CoreGenome) {
        if let data = try? JSONEncoder().encode(genome) {
            UserDefaults.standard.set(data, forKey: key)
        }
    }

    func load() -> CoreGenome {
        if let data = UserDefaults.standard.data(forKey: key),
           let genome = try? JSONDecoder().decode(CoreGenome.self, from: data) {
            return genome
        }
        return CoreGenome()
    }
}
