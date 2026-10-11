import Foundation

// Intentionally internal to this Swift module. Only a SKIN can offer a signal.
// Four coordinates and a ring are REPRESENTATION choices, not ontology.
internal actor MinimalCore {
    private let id = UUID()
    private let gain: Double
    private var heartbeat: Task<Void, Never>?

    internal init(gain: Double = 0.27) {
        self.gain = gain
    }
    private var pattern: [Double] = [0.22, -0.11, 0.39, -0.31]
    private var stepCount = 0
    private var incoming: [[Double]] = []
    private var expressiveActivity: [CoreActivity] = []
    private let maxInbox = 128
    private let maxOutbox = 32

    internal func receiveFromSkin(_ vector: [Double]) -> Bool {
        guard vector.count == pattern.count, vector.allSatisfy(\.isFinite),
              incoming.count < maxInbox else { return false }
        incoming.append(vector)
        return true // Received, not a command to set CORE state.
    }

    // The only operation that updates CORE's dynamical pattern.
    // x'[i] = tanh(x[i] + gain*(x[i-1] - x[i+1]) + afferent[i])
    // No externally prescribed goals, feelings, phases, contact targets or sleep cycle.
    internal func advance() {
        var sensory = [Double](repeating: 0, count: pattern.count)
        for signal in incoming {
            for i in sensory.indices { sensory[i] += signal[i] }
        }
        incoming.removeAll(keepingCapacity: true)
        let old = pattern
        let n = old.count
        pattern = old.indices.map { i in
            let recurrent = gain * (old[(i+n-1)%n] - old[(i+1)%n])
            return tanh(old[i] + recurrent + sensory[i])
        }
        stepCount += 1
        let changes = zip(old, pattern).map { $1 - $0 }
        if expressiveActivity.count >= maxOutbox { expressiveActivity.removeFirst() }
        // This is a CORE-originated activity trace TO SKIN, not an SB contact request.
        expressiveActivity.append(CoreActivity(coreID: id, step: stepCount, changes: changes))
    }

    internal func observe() -> CoreReading {
        CoreReading(coreID: id, step: stepCount, pattern: pattern,
                    waitingSensations: incoming.count)
    }

    // Each sensory-motor surface may sample its own expression stream.
    // One SKIN reading must not consume activity intended for another.
    internal func activity(after step: Int) -> CoreActivity? {
        expressiveActivity.first(where: { $0.step > step })
    }

    internal func start() {
        guard heartbeat == nil else { return }
        heartbeat = Task { [weak self] in
            while !Task.isCancelled {
                await self?.advance()
                try? await Task.sleep(for: .milliseconds(100))
            }
        }
    }

    internal func stop() {
        heartbeat?.cancel()
        heartbeat = nil
    }
}

public struct CoreReading: Sendable, Equatable {
    public let coreID: UUID
    public let step: Int
    public let pattern: [Double] // Value copy, no mutable reference to CORE.
    public let waitingSensations: Int
}

public struct CoreActivity: Sendable, Equatable {
    public let coreID: UUID
    public let step: Int
    public let changes: [Double] // Activity, not a verbal intention.
}
