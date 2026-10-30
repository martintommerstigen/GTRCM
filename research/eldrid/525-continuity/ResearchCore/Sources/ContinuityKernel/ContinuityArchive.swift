import Foundation

/// Durable CURRENT state, not an event history and not a claim of lived background time.
/// A corrupt/unknown archive is preserved byte-for-byte until explicitly investigated.
struct ContinuityArchive {
    enum Disposition: Equatable {
        case new
        case restored
        case unreadable
    }

    struct Load {
        let state: ContinuityState
        let disposition: Disposition

        var mayWrite: Bool { disposition != .unreadable }
    }

    let url: URL

    func load() -> Load {
        let manager = FileManager.default
        guard manager.fileExists(atPath: url.path) else {
            return Load(state: .initial(), disposition: .new)
        }
        do {
            let saved = try JSONDecoder().decode(
                ContinuityState.self, from: Data(contentsOf: url)
            )
            guard Self.isValid(saved) else {
                return Load(state: .initial(), disposition: .unreadable)
            }
            return Load(state: saved, disposition: .restored)
        } catch {
            return Load(state: .initial(), disposition: .unreadable)
        }
    }

    func save(_ state: ContinuityState, allowed: Bool) throws {
        guard allowed else { throw ArchiveError.readOnly }
        guard Self.isValid(state) else { throw ArchiveError.invalidState }
        try FileManager.default.createDirectory(
            at: url.deletingLastPathComponent(),
            withIntermediateDirectories: true
        )
        let payload = try JSONEncoder().encode(state)
        try payload.write(to: url, options: .atomic)
    }

    static func isValid(_ state: ContinuityState) -> Bool {
        state.schema == 1
        && state.phases.count == 4
        && state.sensitivities.count == 4
        && state.traces.count == 4
        && state.phases.allSatisfy { $0.isFinite && (0..<twoPi).contains($0) }
        && state.sensitivities.allSatisfy { $0.isFinite && (0.45...1.55).contains($0) }
        && state.traces.allSatisfy { $0.isFinite && (-1...1).contains($0) }
        && bounded(state.energy, 0, 1)
        && bounded(state.coherence, 0, 1)
        && bounded(state.entropy, 0, 1)
        && bounded(state.integral, 0, 1)
        && bounded(state.openness, 0.1, 1)
        && bounded(state.debt, 0, 2)
        && bounded(state.lastEffect, 0, 1)
    }

    private static let twoPi = 2 * Double.pi
    private static func bounded(_ value: Double, _ minValue: Double,
                                _ maxValue: Double) -> Bool {
        value.isFinite && (minValue...maxValue).contains(value)
    }

    enum ArchiveError: Error {
        case readOnly
        case invalidState
    }
}
