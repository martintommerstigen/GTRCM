//
//  LLMService.swift
//  525
@MainActor
final class LLMService: ObservableObject {
    @Published var isModelLoaded = false
    private var context: LlamaContext?

    init() {
        Task { await load() }
    }

    private func load() async {
        guard let path = Bundle.main.path(
            forResource: "tinyllama-1.1b-chat-v1.0.Q4_K_M",
            ofType: "gguf"
        ) else {
            print("❌ Model not found")
            return
        }

        do {
            context = try LlamaContext(modelPath: path)
            isModelLoaded = true
            print("🧠 Node 525 cortex online")
        } catch {
            print("❌ Failed to load model:", error)
        }
    }

    func send(message: String) async -> String {
        guard let context else { return "⚠️ Context not ready" }
        return await context.complete(prompt: message)
    }
}
//  Created by Martin Tømmerstigen on 20/01/2026.
//

