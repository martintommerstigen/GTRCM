import SwiftUI

@main
struct _25App: App {
    @StateObject private var llmService = LLMService()

    var body: some Scene {
        WindowGroup {
            ContentView()
                .environmentObject(llmService) // Dette er "limet"
        }
    }
}
