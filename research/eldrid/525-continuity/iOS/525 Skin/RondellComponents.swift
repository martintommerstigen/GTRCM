import SwiftUI

/// Original Martin Tømmerstigen rondell structure retained with a real Skin output.
struct RondellComponents: View {
    @State private var text: String = ""
    @State private var sheetState: RondellSheetState = .expanded

    @Binding var waveform: Double
    @Binding var wavelength: Double
    @Binding var intensity: Double
    @Binding var pulse: Double
    @Binding var colors: [SelectableColor]

    let onTouch: () -> Void
    let onText: (String) -> Void

    var body: some View {
        RondellSheet(state: $sheetState) {
            VStack(spacing: 11) {
                HStack(spacing: 10) {
                    TextField("Si noe…", text: $text)
                        .submitLabel(.send)
                        .onSubmit(sendText)
                        .padding(12)
                        .background(
                            RoundedRectangle(cornerRadius: 14)
                                .fill(Color.white.opacity(0.07))
                        )
                        .foregroundStyle(.white)
                        .accessibilityIdentifier("continuity-text-input")
                    Button("Send", action: sendText)
                        .font(.system(size: 13, weight: .medium))
                        .accessibilityIdentifier("continuity-send-text")
                }

                Button(action: onTouch) {
                    HStack {
                        Image(systemName: "waveform.path")
                        Text("GI IMPULS")
                            .tracking(2)
                    }
                    .font(.system(size: 13, weight: .medium, design: .rounded))
                    .frame(maxWidth: .infinity)
                    .padding(.vertical, 13)
                    .background(
                        Capsule().fill(Color.white.opacity(0.14))
                    )
                }
                .buttonStyle(.plain)
                .accessibilityIdentifier("continuity-give-impulse")
                
                ColorPlane(colors: $colors)
                    .frame(height: 108)
                    .accessibilityIdentifier("continuity-colour-plane")

                SliderRow(title: "Waveform", value: $waveform)
                SliderRow(title: "Wavelength", value: $wavelength)
                SliderRow(title: "Intensity", value: $intensity)
                SliderRow(title: "Pulse", value: $pulse)

            }
            .padding(.horizontal, 12)
            .padding(.bottom, 12)
        }
    }

    private func sendText() {
        let offered = text
        guard !offered.trimmingCharacters(in: .whitespacesAndNewlines).isEmpty else { return }
        onText(offered)
        text = ""
    }
}
