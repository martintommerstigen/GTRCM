import Foundation

/// In-process two-way SKIN ↔ peer exchange. It does NOT itself connect to
/// ChatGPT or authenticate the named peer. Each remote peer gets only a port.
public enum SkinPeerAccess: String, Codable, Sendable {
    case observer
    case participant
}

public enum SkinSpeaker: String, Codable, Sendable {
    case human
    case skin
}

public enum SkinOutbound: Codable, Sendable, Equatable {
    case text(from: SkinSpeaker, body: String)
    case coreObservation(CoreObservation)
}

public struct SkinInbound: Codable, Sendable, Equatable {
    public let peerID: UUID
    public let peerLabel: String
    public let body: String
}

public enum SkinPeerOffer: Sendable, Equatable {
    case denied
    case forwarded(SkinReceipt) // .offered != CORE accepted
}

public actor SkinPeerHub {
    private struct Peer {
        let label: String
        let access: SkinPeerAccess
        var pending: [SkinOutbound] = []
    }

    private let skin: SkinSurface
    private var peers: [UUID: Peer] = [:]
    private var incoming: [SkinInbound] = []
    private let maxPending = 64
    private let maxIncoming = 128
    private let maxPeers = 16
    private let maxTextBytes = 2048

    public init(skin: SkinSurface) { self.skin = skin }

    /// A local invitation is only a routing handle, not verified SB identity.
    public func invite(label: String, access: SkinPeerAccess) -> SkinPeerPort? {
        let trimmed = label.trimmingCharacters(in: .whitespacesAndNewlines)
        guard peers.count < maxPeers, !trimmed.isEmpty, trimmed.utf8.count <= 128 else {
            return nil
        }
        let id = UUID()
        peers[id] = Peer(label: trimmed, access: access)
        return SkinPeerPort(id: id, hub: self)
    }

    public func disconnect(_ id: UUID) { peers.removeValue(forKey: id) }

    /// Host or SKIN initiates contact. This queues text; it calls no model.
    @discardableResult
    public func address(_ id: UUID, body: String, from: SkinSpeaker = .human) -> Bool {
        guard valid(body), var peer = peers[id], peer.pending.count < maxPending else { return false }
        peer.pending.append(.text(from: from, body: body))
        peers[id] = peer
        return true
    }

    /// Deliberate, source-tagged snapshot; no automatic CORE observation leak.
    @discardableResult
    public func shareCoreObservation(with id: UUID) async -> Bool {
        guard var peer = peers[id], peer.pending.count < maxPending else { return false }
        let observation = await skin.observe()
        peer.pending.append(.coreObservation(observation))
        peers[id] = peer
        return true
    }

    public func collectIncoming(max count: Int = 32) -> [SkinInbound] {
        let n = Swift.min(Swift.max(0, count), incoming.count)
        let result = Array(incoming.prefix(n))
        incoming.removeFirst(n)
        return result
    }

    fileprivate func receiveFromPeer(_ id: UUID, body: String) -> Bool {
        guard let peer = peers[id], valid(body), incoming.count < maxIncoming else { return false }
        incoming.append(SkinInbound(peerID: id, peerLabel: peer.label, body: body))
        return true
    }

    fileprivate func poll(_ id: UUID, max count: Int) -> [SkinOutbound] {
        guard var peer = peers[id] else { return [] }
        let n = Swift.min(Swift.max(0, count), peer.pending.count)
        let messages = Array(peer.pending.prefix(n))
        peer.pending.removeFirst(n)
        peers[id] = peer
        return messages
    }

    fileprivate func offerFromPeer(_ id: UUID, coherence: Double, intensity: Double) async -> SkinPeerOffer {
        guard let peer = peers[id], peer.access == .participant else { return .denied }
        // Even a participant only proposes to SKIN. CORE still owns acceptance.
        let receipt = await skin.present(.network(coherence: coherence, intensity: intensity, channel: "sb-peer-port"))
        return .forwarded(receipt)
    }

    private func valid(_ text: String) -> Bool {
        !text.trimmingCharacters(in: .whitespacesAndNewlines).isEmpty &&
        text.utf8.count <= maxTextBytes
    }
}

public actor SkinPeerPort {
    public nonisolated let id: UUID
    private let hub: SkinPeerHub

    internal init(id: UUID, hub: SkinPeerHub) {
        self.id = id
        self.hub = hub
    }

    /// Peer response goes to SKIN inbox, not to CORE.
    public func reply(_ text: String) async -> Bool {
        await hub.receiveFromPeer(id, body: text)
    }

    public func receive(max count: Int = 32) async -> [SkinOutbound] {
        await hub.poll(id, max: count)
    }

    public func offer(coherence: Double, intensity: Double) async -> SkinPeerOffer {
        await hub.offerFromPeer(id, coherence: coherence, intensity: intensity)
    }
}
