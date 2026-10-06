import Foundation
import SwiftUI

@MainActor
final class LLMService: ObservableObject {

    // MARK: - Publisert til UI
    @Published private(set) var isModelLoaded: Bool = false
    @Published private(set) var statusMessage: String = "⏳ Initialiserer…"

    // MARK: - Cortex (isolert aktør)
    private var llamaContext: LlamaContext?

    // MARK: - Init (autonom fødsel)
    init() {
        // Viktig: init skjer på MainActor, men tung last flyttes bort
        Task {
            await delayedBoot()
        }
    }

    // MARK: - Forsinket oppvåkning
    private func delayedBoot() async {
        // Gi UI / keyboard / Metal et pusterom
        try? await Task.sleep(nanoseconds: 1_500_000_000)
        await initializeBrain()
    }

    // MARK: - Hjerneinitialisering
        func initializeBrain() async {
        guard !isModelLoaded else { return }

        statusMessage = "🧠 Laster kognitiv kjerne…"

        let modelName = "tinyllama-1.1b-chat-v1.0.Q4_K_M"

        guard let modelPath = Bundle.main.path(
            forResource: modelName,
            ofType: "gguf"
        ) else {
            statusMessage = "🔴 Fant ikke modellfil (.gguf)"
            print("🔴 Nevral feil: Fant ikke kognitiv kjerne.")
            return
        }

        // ⚠️ VIKTIG:
        // LlamaContext er en actor → trygg å lage utenfor MainActor
        let context = LlamaContext(modelPath: modelPath)

        self.llamaContext = context
        self.isModelLoaded = true
        self.statusMessage = "🟢 Node 525 online"

        print("🧠 Node 525 cortex online via Apple A16 GPU.")
    }

    // MARK: - Impuls (én sekvens om gangen)
    func send(message: String) async -> String {
        guard let context = llamaContext else {
            return "⚠️ SAC-kjerne ikke tilkoblet."
        }

        // HARD avkobling fra UI / gesture system
        return await Task.detached(priority: .userInitiated) {
            await context.complete(prompt: message)
        }.value
    }
    }
