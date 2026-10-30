import Foundation
import Combine

/// Only this actor owns the internal mutable Core state.
/// It receives transduced offers, never UI setters or network commands.
private actor ContinuityCore {
    private var state: ContinuityState
    private let archive: ContinuityArchive
    private let canSave: Bool
    let recoveryNote: String
    private var persistenceWarning: String?
    private var loop: Task<Void, Never>?
    private var expression: (@Sendable (ContinuityObservation) -> Void)?
    private var newestLifecycleRevision: UInt64 = 0
    private var isActive: Bool = false

    init() {
        let folder = FileManager.default.urls(
            for: .applicationSupportDirectory, in: .userDomainMask
        )[0].appendingPathComponent("525-Continuity", isDirectory: true)
        archive = ContinuityArchive(
            url: folder.appendingPathComponent("current-state-v1.json")
        )
        let loaded = archive.load()
        state = loaded.state
        canSave = loaded.mayWrite
        switch loaded.disposition {
        case .new:
            recoveryNote = "CORE · NY LOKAL VIDEREFØRING"
        case .restored:
            recoveryNote = "CORE · VIDEREFØRT"
        case .unreadable:
            recoveryNote = "CORE · UKJENT SPOR BEVART · LAGRING LÅST"
            persistenceWarning = "Original tilstand kan ikke leses"
        }
    }

    /// iOS can schedule overlapping lifecycle events; an older call
    /// must never undo a newer foreground/background decision.
    func setRunning(_ running: Bool,
                    revision: UInt64,
                    sink: (@Sendable (ContinuityObservation) -> Void)? = nil) {
        guard revision >= newestLifecycleRevision else { return }
        newestLifecycleRevision = revision
        isActive = running
        if running {
            guard let sink else { return }
            expression = sink
            persist()
            emit()
            guard loop == nil else { return }
            loop = Task { [weak self] in
                while !Task.isCancelled {
                    do {
                        try await Task.sleep(nanoseconds: 100_000_000)
                    } catch {
                        break
                    }
                    if Task.isCancelled { break }
                    await self?.internalStep()
                }
            }
        } else {
            loop?.cancel()
            loop = nil
            persist()
            expression = nil
        }
    }

    private func internalStep() {
        guard isActive else { return }
        ContinuityRule.advance(&state)
        if state.transitions.isMultiple(of: 10) { persist() }
        // Core works at 10 Hz, while Skin samples at 0.5 Hz.
        if state.transitions.isMultiple(of: 20) { emit() }
    }

    func offer(_ impulse: ContinuityImpulse) -> Bool {
        guard isActive else { return false }
        let accepted = ContinuityRule.receive(impulse, into: &state)
        persist()
        emit()
        return accepted
    }

    private func emit() {
        expression?(ContinuityObservation(state, warning: persistenceWarning))
    }

    private func persist() {
        do {
            try archive.save(state, allowed: canSave)
            persistenceWarning = nil
        } catch {
            persistenceWarning = "Lagring mislyktes: \(error.localizedDescription)"
        }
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
    @Published private(set) var networkStatus: String =
        "UDP TEST · INGEN PAKKE SENDT"
    @Published private(set) var huginLive: Bool = false
    @Published private(set) var huginLiveStatus: String = "LIVE · AV"

    private let core = ContinuityCore()
    private var lifecycleRevision: UInt64 = 0
    private var wantsActive: Bool = false
    private var liveSession: ContinuityHuginSession?
    private var liveTask: Task<Void, Never>?

    // Only in a simulator Debug build. Never part of the iPhone
    // production interface and never triggered without an explicit
    // test-process launch argument.
    #if DEBUG && targetEnvironment(simulator)
    private var simulatorProbeSent = false
    private static var simulatorLiveStarted = false
    #endif

    func resume() {
        guard !wantsActive else { return }
        wantsActive = true
        lifecycleRevision &+= 1
        let revision = lifecycleRevision
        Task {
            guard wantsActive, lifecycleRevision == revision else { return }
            status = core.recoveryNote
            await core.setRunning(true, revision: revision) { [weak self] observation in
                Task { @MainActor [weak self] in
                    guard let self,
                          self.wantsActive,
                          self.lifecycleRevision == revision else { return }
                    self.observation = observation
                    #if DEBUG && targetEnvironment(simulator)
                    if !self.simulatorProbeSent &&
                       ProcessInfo.processInfo.arguments.contains("--525-simulator-hugin-smoke") {
                        self.simulatorProbeSent = true
                        self.sendHuginProbe(ipv4: "192.168.68.58")
                    }
                    if !ContinuitySkin.simulatorLiveStarted &&
                        ProcessInfo.processInfo.arguments.contains("--525-simulator-hugin-live") {
                        ContinuitySkin.simulatorLiveStarted = true
                        self.startHuginLive(ipv4: "192.168.68.58")
                    }
                    #endif
                    if observation.storageWarning != nil {
                        self.status = "CORE · LAGRING TRENGER TILSYN"
                    }
                }
            }
        }
    }

    func pause() {
        stopHuginLive()
        guard wantsActive else { return }
        wantsActive = false
        lifecycleRevision &+= 1
        let revision = lifecycleRevision
        Task { await core.setRunning(false, revision: revision) }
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

    /// Explicitly bounded: <=40 frames, <=20s, one sender socket.
    /// This is outward observation of Core, never a Core mutation.
    func startHuginLive(ipv4: String) {
        guard wantsActive, !huginLive, observation != nil else {
            huginLiveStatus = "LIVE · KREVER AKTIV CORE"
            return
        }
        guard let session = ContinuityHuginSession(
            ipv4: ipv4,
            report: { [weak self] message in
                Task { @MainActor [weak self] in
                    guard let self, self.huginLive else { return }
                    self.huginLiveStatus = message
                }
            }
        ) else {
            huginLiveStatus = "LIVE · UGYLDIG IPv4-ADRESSE"
            return
        }
        liveSession = session
        huginLive = true
        huginLiveStatus = "LIVE · STARTER (MAKS 20 S)"
        session.start()
        liveTask = Task { @MainActor [weak self] in
            guard let self else { return }
            for _ in 0..<40 {
                guard !Task.isCancelled, self.wantsActive,
                      self.liveSession === session,
                      let current = self.observation else { break }
                session.send(current)
                do {
                    try await Task.sleep(nanoseconds: 500_000_000)
                } catch { break }
            }
            if self.liveSession === session {
                self.stopHuginLive()
            }
        }
    }

    func stopHuginLive() {
        liveTask?.cancel()
        liveTask = nil
        liveSession?.stop()
        liveSession = nil
        huginLive = false
        huginLiveStatus = "LIVE · AV"
    }

    /// An opt-in, one-way *Skin* projection. A UDP send has no
    /// authority to modify Core and no delivery acknowledgement.
    func sendHuginProbe(ipv4: String) {
        guard wantsActive, let observation else {
            networkStatus = "UDP TEST · INGEN AKTIV CORE-OBSERVASJON"
            return
        }
        networkStatus = "UDP TEST · FORSØKER Å SENDE"
        ContinuityHuginOutput.transmit(observation, ipv4: ipv4) { [weak self] result in
            Task { @MainActor [weak self] in
                guard let self else { return }
                switch result {
                case .success:
                    self.networkStatus = "UDP 32 BYTE SENDT · MOTTAK IKKE KVITTERT"
                case .failure(let error):
                    self.networkStatus = "UDP FEIL · " + error.localizedDescription
                }
            }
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
