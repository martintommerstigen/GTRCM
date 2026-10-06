import SwiftUI

struct ContentView: View {

    // MARK: - Lokal UI-tilstand
    @State  var userInput: String = ""
    @State  var responses: [String] = ["NODE 525 ONLINE."]
    @State  var isThinking: Bool = false
    @State  var hasBooted: Bool = false

    // MARK: - Kobling til cortex
    @EnvironmentObject var llmService: LLMService

    var body: some View {
        VStack(spacing: 0) {

            // MARK: - Identitet (IKKE status)
            Text("525")
                .font(.system(size: 48, weight: .bold, design: .monospaced))
                .padding(.top, 24)
                .padding(.bottom, 12)

            Divider()

            // MARK: - Samtalerom
            ScrollView {
                VStack(alignment: .leading, spacing: 10) {
                    ForEach(Array(responses.enumerated()), id: \.offset) { _, response in
                        Text(response)
                            .padding(10)
                            .background(Color.gray.opacity(0.12))
                            .cornerRadius(8)
                    }
                }
                .padding()
            }

            Divider()

            // MARK: - Input
            HStack {
                TextField("Skriv til 525 …", text: $userInput)
                    .textFieldStyle(RoundedBorderTextFieldStyle())
                    .autocorrectionDisabled(true)
                    .textInputAutocapitalization(.never)
                    .disabled(isThinking || !llmService.isModelLoaded)

                Button(action: sendMessage) {
                    if isThinking {
                        ProgressView()
                    } else {
                        Image(systemName: "paperplane.fill")
                    }
                }
                .disabled(
                    userInput.isEmpty ||
                    isThinking ||
                    !llmService.isModelLoaded
                )
            }
            .padding()
        }
        // MARK: - Kritisk: UI først, hjerne etterpå
        .task {
            guard !hasBooted else { return }
            hasBooted = true

            // La iOS fullføre:
            // - view mounting
            // - keyboard
            // - gesture gates
            try? await Task.sleep(nanoseconds: 800_000_000)

            await llmService.initializeBrain()
        }
    }

    // MARK: - Impuls
    func sendMessage() {
        let text = userInput
        userInput = ""
        isThinking = true
        responses.append("Du: \(text)")

        Task {
            let reply = await llmService.send(message: text)
            await MainActor.run {
                responses.append("525: \(reply)")
                isThinking = false
            }
        }
    }
}

