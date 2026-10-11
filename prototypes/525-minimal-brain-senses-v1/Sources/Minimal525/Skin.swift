import Foundation

public enum SenseChannel: Int, CaseIterable, Hashable, Sendable {
    case touch = 0, sound = 1, environment = 2, peer = 3
}

public struct SenseEvent: Sendable {
    public let channel: SenseChannel
    public let rawValue: Double
    public init(_ channel: SenseChannel, rawValue: Double) {
        self.channel = channel
        self.rawValue = rawValue
    }
}

/// Constraints belong to the sensory/contact apparatus, not CORE's motivations.
public struct SkinLimits: Sendable {
    public var accessibleChannels: Set<SenseChannel>
    public var sensitivity: Double
    public var threshold: Double
    public var maximumAmplitude: Double
    public var outboundEnabled: Bool
    public var motorGain: Double
    public var maximumMotorAmplitude: Double

    public init(accessibleChannels: Set<SenseChannel> = Set(SenseChannel.allCases),
                sensitivity: Double = 1,
                threshold: Double = 0,
                maximumAmplitude: Double = 0.25,
                outboundEnabled: Bool = true,
                motorGain: Double = 1,
                maximumMotorAmplitude: Double = 0.25) {
        self.accessibleChannels = accessibleChannels
        self.sensitivity = min(4, max(0, sensitivity.isFinite ? sensitivity : 0))
        self.threshold = min(1, max(0, threshold.isFinite ? threshold : 1))
        self.maximumAmplitude = min(1, max(0, maximumAmplitude.isFinite ? maximumAmplitude : 0))
        self.outboundEnabled = outboundEnabled
        self.motorGain = min(8, max(0, motorGain.isFinite ? motorGain : 0))
        self.maximumMotorAmplitude = min(1, max(0, maximumMotorAmplitude.isFinite ? maximumMotorAmplitude : 0))
    }
}

/// A motor command projected by SKIN from CORE-originated activity.
/// This is NOT a command to a real motor yet, nor evidence of intention.
public struct MotorFrame: Sendable, Equatable {
    public let coreID: UUID
    public let step: Int
    public let amplitudes: [Double]
}

public enum SkinResult: Sendable, Equatable {
    case filtered
    case offered  // Sensation queued, not a demand for a specific CORE state.
    case busy
}

/// The only public route into or out of the internal CORE.
/// SKIN transduces, filters and limits; it never writes CORE's pattern.
public actor Skin {
    private let core: MinimalCore
    private var limits: SkinLimits
    private var lastExpressedStep = 0

    public init(limits: SkinLimits = SkinLimits()) {
        self.core = MinimalCore()
        self.limits = limits
    }
    internal init(core: MinimalCore, limits: SkinLimits = SkinLimits()) {
        self.core = core
        self.limits = limits
    }

    /// Extra senses may meet the SAME CORE; SKIN policy may differ per surface.
    public func additionalSkin(limits: SkinLimits = SkinLimits()) -> Skin {
        Skin(core: core, limits: limits)
    }

    public func setLimits(_ updated: SkinLimits) {
        limits = updated // Changes only SKIN; CORE's dynamics stay unchanged.
    }

    public func sense(_ event: SenseEvent) async -> SkinResult {
        guard event.rawValue.isFinite, limits.accessibleChannels.contains(event.channel),
              limits.sensitivity > 0, limits.maximumAmplitude > 0 else { return .filtered }
        // SKIN translates arbitrary finite sensor magnitudes into bounded input.
        let transformed = tanh(event.rawValue * limits.sensitivity)
        guard transformed.isFinite, abs(transformed) > limits.threshold else { return .filtered }
        var vector = [Double](repeating: 0, count: 4)
        vector[event.channel.rawValue] = min(limits.maximumAmplitude,
                                            max(-limits.maximumAmplitude, transformed))
        return await core.receiveFromSkin(vector) ? .offered : .busy
    }

    public func observe() async -> CoreReading { await core.observe() }

    /// CORE generates raw activity. SKIN provides the bounded motor apparatus.
    /// One output stream per SKIN; no channel means no physical expression.
    public func express() async -> MotorFrame? {
        guard limits.outboundEnabled, limits.motorGain > 0,
              limits.maximumMotorAmplitude > 0,
              let activity = await core.activity(after: lastExpressedStep) else { return nil }
        lastExpressedStep = activity.step
        let motor = activity.changes.map { change in
            let v = tanh(change * limits.motorGain)
            return min(limits.maximumMotorAmplitude, max(-limits.maximumMotorAmplitude, v))
        }
        return MotorFrame(coreID: activity.coreID, step: activity.step, amplitudes: motor)
    }

    /// Hosting starts a CORE-owned clock, not an external command per thought.
    public func powerOn() async { await core.start() }
    public func powerOff() async { await core.stop() }

    /// Lab-only stepping: absent from public API. A host runtime would schedule
    /// internal ticks, not treat every SKIN event as a command to advance CORE.
    internal func labAdvance(_ count: Int = 1) async {
        for _ in 0..<max(0, count) { await core.advance() }
    }
}
