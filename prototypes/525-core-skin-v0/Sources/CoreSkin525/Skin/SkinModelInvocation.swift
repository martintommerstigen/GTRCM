import Foundation

/// Queuing a SKIN message does NOT wake a model. The host/user must call
/// invokeOnce explicitly, supplying its own authenticated model transport.
public enum SkinInvocationOutcome: Sendable, Equatable {
    case noRequest
    case delivered
    case modelFailed
    case invalidReply
    case disconnected
}

public actor SkinModelInvocation {
    public typealias ModelResponder = @Sendable ([SkinOutbound]) async throws -> String

    private let port: SkinPeerPort
    private let responder: ModelResponder
    private var retryBatch: [SkinOutbound] = []

    /// The responder may call an API, a local model, or a fake in unit tests.
    /// It is NOT an implicit session with this ChatGPT conversation.
    public init(port: SkinPeerPort, responder: @escaping ModelResponder) {
        self.port = port
        self.responder = responder
    }

    /// This is the only method that calls the model. No timer or background
    /// polling is started. Failed calls retain the prompt for explicit retry.
    public func invokeOnce() async -> SkinInvocationOutcome {
        if retryBatch.isEmpty { retryBatch = await port.receive(max: 8) }
        guard !retryBatch.isEmpty else { return .noRequest }
        let reply: String
        do {
            reply = try await responder(retryBatch)
        } catch {
            return .modelFailed
        }
        guard !reply.trimmingCharacters(in: .whitespacesAndNewlines).isEmpty,
              reply.utf8.count <= 2048 else {
            return .invalidReply
        }
        guard await port.reply(reply) else {
            retryBatch.removeAll()
            return .disconnected
        }
        retryBatch.removeAll()
        return .delivered
    }
}
