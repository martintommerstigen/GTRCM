import Foundation

/// Public contact surface of the 525 package. Clients cannot instantiate or
/// mutate a CoreEngine: it is internal to this module and its state is private.
public actor SkinSurface {
    private let core: CoreEngine

    public init() { self.core = CoreEngine() }
    internal init(core: CoreEngine) { self.core = core }

    /// A second SKIN can use the same CORE without copying or resetting it.
    public func attachAnotherSkin() -> SkinSurface { SkinSurface(core: core) }

    /// Accept an exterior encounter, NOT a desired CORE state.
    public func present(_ event: ExteriorEvent) async -> SkinReceipt {
        let proposal: CoreImpulse
        switch event {
        case .ambient(let coherence, let intensity):
            guard valid(coherence, intensity) else { return .filtered }
            proposal = CoreImpulse(kind: .ambient, coherence: coherence, intensity: intensity, word: nil)
        case .active(let coherence, let intensity):
            guard valid(coherence, intensity) else { return .filtered }
            proposal = CoreImpulse(kind: .active, coherence: coherence, intensity: intensity, word: nil)
        case .network(let coherence, let intensity, let channel):
            guard valid(coherence, intensity), !channel.isEmpty, channel.utf8.count <= 128 else { return .filtered }
            proposal = CoreImpulse(kind: .network, coherence: coherence, intensity: intensity, word: nil)
        case .word(let word, let coherence):
            let trimmed = word.trimmingCharacters(in: .whitespacesAndNewlines)
            guard coherence.isFinite, (0...1).contains(coherence),
                  !trimmed.isEmpty, trimmed.utf8.count <= 128 else { return .filtered }
            proposal = CoreImpulse(kind: .word, coherence: coherence, intensity: 0.5, word: trimmed)
        }
        return await core.offer(proposal)
    }

    /// Snapshot-only observation; no writable reference crosses this API.
    public func observe() async -> CoreObservation { await core.observation() }
    public func start() async { await core.start() }
    public func stop() async { await core.stop() }

    /// Lab-only deterministic stepping. INTERNAL, absent from public API.
    internal func advanceForLab(_ steps: Int = 1) async {
        for _ in 0..<max(0, steps) { await core.advance() }
    }

    private func valid(_ coherence: Double, _ intensity: Double) -> Bool {
        coherence.isFinite && intensity.isFinite &&
        (0...1).contains(coherence) && (0...1).contains(intensity)
    }
}
