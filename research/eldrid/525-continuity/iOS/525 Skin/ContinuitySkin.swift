import Foundation
import Combine

/// Only this actor owns the internal mutable Core state.
/// It receives transduced offers, never UI setters or network commands.
private actor ContinuityCore {
    private var state: ContinuityState
    private let storageURL: URL
    private let canSave: Bool
    let recoveryNote: String
    private var loop: Task<Void, Never>?
    private var expression: (@Sendable (ContinuityState) -> Void)?

    init() {
        let folder = FileManager.default.urls(
            for: .applicationSupportDirectory, in: .userDomainMask
        )[0].appendingPathComponent("525-Continuity", isDirectory: true)
        let url = folder.appendingPathComponent("current-state-v1.json")
        storageURL = url
        let loaded: ContinuityState?
        if let data = try? Data(contentsOf: url) {
            loaded = try? JSONDecoder().decode(ContinuityState.self, from: data)
        } else {
            loaded = nil
        }

        if let restored = loaded,
           restored.schema == 1, restored.phases.count == 4,
           restored.sensitivities.count == 4, restored.traces.count == 4,
           restored.phases.allSatisfy(\.isFinite),
           restored.energy.isFinite, restored.coherence.isFinite {
            state = restored
            canSave = true
            recoveryNote = "CORE · VIDEREFØRT"
        } else if FileManager.default.fileExists(atPath: url.path) {
            state = ContinuityState.initial()
            canSave = false // Never overwrite unknown/failed lineage files.
            recoveryNote = "CORE · LAGRING KAN IKKE LESES. ORIGINALEN ER BEVART."
        } else {
            state = ContinuityState.initial()
            canSave = true
            recoveryNote = "CORE · NY LOKAL VIDEREFØRING"
        }
        try? FileManager.default.createDirectory(
            at: folder, withIntermediateDirectories: true
        )
    }

    func start(_ sink: @escaping @Sendable (ContinuityState) -> Void) {
        expression = sink
        persist() // Preserve the new lineage even before the first timed step.
        sink(state)
        guard loop == nil else { return }
        loop = Task { [weak self] in
            while !Task.isCancelled {
                try? await Task.sleep(nanoseconds: 100_000_000)
                if Task.isCancelled { break }
                await self?.internalStep()
            }
        }
    }

    private func internalStep() {
        ContinuityRule.advance(&state)
        expression?(state)
        if state.transitions.isMultiple(of: 10) { persist() }
    }

    func offer(_ impulse: ContinuityImpulse) -> Bool {
        let accepted = ContinuityRule.receive(impulse, into: &state)
        expression?(state)
        persist()
        return accepted
    }

    func pause() {
        loop?.cancel()
        loop = nil
        persist()
        expression = nil
    }

    private func persist() {
        guard canSave else { return }
        guard let data = try? JSONEncoder().encode(state) else { return }
        try? data.write(to: storageURL, options: [.atomic])
    }
}

/// Skin's limited public interpretation; not the Core's private state.
struct ContinuityObservation: Sendable {
    let lineageShort: String
    let transitions: UInt64
    let accepted: UInt64
    let hue: Double
    let energy: Double
    let coherence: Double
    let entropy: Double
    let lastEffect: Double

    init(_ state: ContinuityState) {
        lineageShort = String(state.lineageID.uuidString.prefix(8))
        transitions = state.transitions
        accepted = state.accepted
        hue = state.phases[0] / (2 * Double.pi)
        energy = state.energy
        coherence = state.coherence
        entropy = state.entropy
        lastEffect = state.lastEffect
    }
}

/// Skin owns the sensory limits and outward expression, never the Core state.
@MainActor
final class ContinuitySkin: ObservableObject {
    @Published private(set) var observation: ContinuityObservation?
    @Published private(set) var status: String = "CORE · ÅPNER"
    @Published private(set) var lastOffer: String = "Ingen sansehendelse ennå"
    @Published private(set) var reflectedText: String = ""
    @Published private(set) var offline: Bool = true

    private let core = ContinuityCore()

    func resume() {
        Task {
            status = core.recoveryNote
            await core.start { [weak self] state in
                Task { @MainActor [weak self] in
                    self?.observation = ContinuityObservation(state)
                }
            }
        }
    }

    func pause() {
        Task { await core.pause() }
    }

    func offerTouch(waveform: Double, wavelength: Double,
                    intensity: Double, pulse: Double, colors: [String]) {
        // Skin has access only to these finite, user-selected sensory values.
        let hue = colors.first.flatMap(Self.hue) ?? 0.5
        let channels = [2 * waveform - 1, 2 * wavelength - 1,
                        2 * pulse - 1, 2 * hue - 1]
        let force = ContinuityRule.bounded(intensity, 0, 1)
        send(ContinuityImpulse(channels: channels, intensity: force),
             kind: "BERØRING")
    }

    func offerText(_ text: String) {
        let bounded = String(text.prefix(240))
        guard !bounded.trimmingCharacters(in: .whitespacesAndNewlines).isEmpty else {
            lastOffer = "Tomt tekstsignal ble ikke sendt"
            return
        }
        // This is a deliberately non-semantic signal, not a language model.
        let bytes = Array(bounded.utf8)
        var hash: UInt64 = 1469598103934665603
        for byte in bytes {
            hash = (hash ^ UInt64(byte)) &* 1099511628211
        }
        let channels: [Double] = [
            Double(hash & 0xFF) / 127.5 - 1,
            Double((hash >> 8) & 0xFF) / 127.5 - 1,
            Double((hash >> 16) & 0xFF) / 127.5 - 1,
            Double(min(bytes.count, 240)) / 120 - 1
        ]
        reflectedText = bounded // Only Skin echoes the person's own input.
        send(ContinuityImpulse(channels: channels,
                               intensity: min(1, 0.2 + Double(bytes.count) / 240)),
             kind: "TEKST")
    }

    private func send(_ event: ContinuityImpulse, kind: String) {
        Task {
            let accepted = await core.offer(event)
            lastOffer = accepted ? "\(kind) · INTEGRERT" : "\(kind) · AVVIST AV CORE"
        }
    }

    private static func hue(_ hex: String) -> Double? {
        let raw = hex.trimmingCharacters(in: CharacterSet(charactersIn: "#"))
        guard raw.count == 6, let rgb = UInt32(raw, radix: 16) else { return nil }
        let red = Double((rgb >> 16) & 255) / 255
        let green = Double((rgb >> 8) & 255) / 255
        let blue = Double(rgb & 255) / 255
        let maxV = max(red, green, blue)
        let minV = min(red, green, blue)
        let delta = maxV - minV
        if delta < 0.00001 { return 0.5 }
        let hue: Double
        if maxV == red { hue = (green - blue) / delta }
        else if maxV == green { hue = (blue - red) / delta + 2 }
        else { hue = (red - green) / delta + 4 }
        return (hue / 6 + 1).truncatingRemainder(dividingBy: 1)
    }
}