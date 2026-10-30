import SwiftUI

/// The original rondell and colour-plane remain the local 525 membrane.
/// All values shown above it come from the private Core actor.
struct FluidInterfaceView: View {
    @Environment(\.scenePhase) private var scenePhase
    @StateObject private var skin = ContinuitySkin()
    @State private var selectedColors: [SelectableColor] = []
    @State private var waveform = 0.30
    @State private var wavelength = 0.50
    @State private var intensity = 0.60
    @State private var pulse = 0.50
    @State private var isFolded = false
    @AppStorage("525.gregObserverHost") private var observerHost = "192.168.68.58"

    private var hue: Double { skin.observation?.hue ?? 0.1 }
    private var energy: Double { skin.observation?.energy ?? 0.74 }
    private var coherence: Double { skin.observation?.coherence ?? 0 }
    private var entropy: Double { skin.observation?.entropy ?? 0 }

    var body: some View {
        ZStack {
            Color(red: 0.025, green: 0.034, blue: 0.060).ignoresSafeArea()
            RadialGradient(
                colors: [
                    Color(hue: hue, saturation: 0.85,
                          brightness: 0.67).opacity(0.23 + 0.23 * coherence),
                    .clear, .clear
                ],
                center: .center, startRadius: 12, endRadius: 400
            )
            .ignoresSafeArea()
            .allowsHitTesting(false)

            VStack(spacing: 0) {
                header
                Spacer(minLength: 8)
                expression
                Spacer(minLength: 8)
                VStack(spacing: 8) {
                    HStack {
                        gauge("KOHERENS", coherence)
                        gauge("ENERGI", energy)
                        gauge("ENTROPI", entropy)
                    }
                    Text(skin.lastOffer)
                        .font(.system(size: 11, design: .monospaced))
                        .foregroundStyle(.white.opacity(0.62))
                        .accessibilityIdentifier("continuity-offer-status")
                    if !skin.reflectedText.isEmpty {
                        Text("DU SA: " + skin.reflectedText)
                            .lineLimit(2)
                            .font(.system(size: 10))
                            .foregroundStyle(.white.opacity(0.48))
                    }
                }
                .padding(.horizontal, 22)
                .padding(.bottom, 9)

                ScrollView(.vertical) {
                    InteractionLayer(
                    text: .constant(""),
                    colors: $selectedColors,
                    waveform: $waveform,
                    wavelength: $wavelength,
                    intensity: $intensity,
                    pulse: $pulse,
                    isFolded: $isFolded,
                    onTouch: {
                        skin.offerTouch(
                            waveform: waveform, wavelength: wavelength,
                            intensity: intensity, pulse: pulse,
                            colors: selectedColors.map(\.hex)
                        )
                    },
                    onText: { skin.offerText($0) }
                )
                    .padding(.horizontal, 12)
                    .padding(.bottom, 10)

                    VStack(spacing: 9) {
                        Text("FORSØKSUTGANG · HUGIN 4.5 (32 BYTE)")
                            .font(.system(size: 10, design: .monospaced))
                            .foregroundStyle(.white.opacity(0.55))
                        HStack(spacing: 8) {
                            TextField("Greg sin lokale IPv4-adresse", text: $observerHost)
                                .textInputAutocapitalization(.never)
                                .autocorrectionDisabled()
                                .keyboardType(.numbersAndPunctuation)
                                .font(.system(size: 12, design: .monospaced))
                                .padding(10)
                                .background(Color.white.opacity(0.08))
                                .clipShape(RoundedRectangle(cornerRadius: 10))
                                .accessibilityIdentifier("continuity-greg-host")
                            Button("SEND TEST") {
                                skin.sendHuginProbe(ipv4: observerHost)
                            }
                            .font(.system(size: 12, weight: .medium))
                            .accessibilityIdentifier("continuity-send-hugin-probe")
                        }
                        HStack {
                            Button(skin.huginLive ? "STOPP LIVE" : "VIS I HUGIN · 20 S") {
                                if skin.huginLive {
                                    skin.stopHuginLive()
                                } else {
                                    skin.startHuginLive(ipv4: observerHost)
                                }
                            }
                            .font(.system(size: 11, weight: .medium))
                            .accessibilityIdentifier("continuity-hugin-live")
                            Spacer()
                            Text(skin.huginLiveStatus)
                                .font(.system(size: 9, design: .monospaced))
                                .foregroundStyle(.white.opacity(0.55))
                        }
                        Text(skin.networkStatus)
                            .font(.system(size: 9, design: .monospaced))
                            .foregroundStyle(.white.opacity(0.55))
                            .accessibilityIdentifier("continuity-udp-status")
                        Text("Bare begrenset uttrykk sendes. Ingen kvittering eller Core-styring.")
                            .font(.system(size: 9))
                            .foregroundStyle(.white.opacity(0.35))
                    }
                    .padding(.horizontal, 20)
                    .padding(.bottom, 10)
                }
                .frame(maxHeight: 370)
            }
        }
        .preferredColorScheme(.dark)
        .onAppear { skin.resume() }
        .onDisappear { skin.pause() }
        .onChange(of: scenePhase) { _, next in
            if next == .active { skin.resume() } else { skin.pause() }
        }
    }

    private var header: some View {
        VStack(spacing: 5) {
            HStack {
                Text("525").font(.system(size: 27, weight: .light, design: .rounded))
                Spacer()
                Text("LOKAL · FRAKOBLET")
                    .font(.system(size: 10, weight: .medium, design: .monospaced))
                    .foregroundStyle(.white.opacity(0.50))
            }
            Text(skin.status)
                .font(.system(size: 10, design: .monospaced))
                .foregroundStyle(.white.opacity(0.63))
                .frame(maxWidth: .infinity, alignment: .leading)
            if let s = skin.observation {
                Text("SPOR \(s.lineageShort) · OVERGANGER \(s.transitions) · MOTTATT \(s.accepted)")
                    .font(.system(size: 9, design: .monospaced))
                    .foregroundStyle(.white.opacity(0.38))
                    .frame(maxWidth: .infinity, alignment: .leading)
                    .accessibilityIdentifier("continuity-transition-count")
            }
        }
        .padding(.horizontal, 23)
        .padding(.top, 10)
    }

    private var expression: some View {
        ZStack {
            Circle()
                .fill(
                    RadialGradient(
                        colors: [
                            Color(hue: hue, saturation: 0.70,
                                  brightness: 0.95).opacity(0.48 + coherence * 0.25),
                            Color(hue: (hue + 0.28)
                                  .truncatingRemainder(dividingBy: 1),
                                  saturation: 0.84, brightness: 0.68).opacity(0.35),
                            .clear
                        ],
                        center: .center, startRadius: 6, endRadius: 145
                    )
                )
                .frame(width: 268, height: 268)
                .blur(radius: 8)
            Circle()
                .strokeBorder(.white.opacity(0.10 + 0.26 * coherence),
                              lineWidth: 1.5 + 2 * skinEffect)
                .frame(width: 180 + CGFloat(35 * energy), height: 180 + CGFloat(35 * energy))
            Circle()
                .strokeBorder(.white.opacity(0.12), lineWidth: 0.8)
                .frame(width: 120 + CGFloat(90 * coherence), height: 120 + CGFloat(90 * coherence))
            Text("ER")
                .font(.system(size: 18, weight: .ultraLight, design: .rounded))
                .tracking(7)
                .foregroundStyle(.white.opacity(0.56))
        }
        .frame(height: 210)
        .allowsHitTesting(false)
        .accessibilityIdentifier("continuity-core-expression")
    }

    private var skinEffect: Double {
        min(1, skin.observation?.lastEffect ?? 0)
    }

    private func gauge(_ title: String, _ number: Double) -> some View {
        VStack(spacing: 3) {
            Text(title)
                .font(.system(size: 9, design: .monospaced))
                .foregroundStyle(.white.opacity(0.50))
            Text(number.formatted(.number.precision(.fractionLength(3))))
                .font(.system(size: 15, weight: .light, design: .monospaced))
                .foregroundStyle(.white.opacity(0.85))
        }
        .frame(maxWidth: .infinity)
    }
}
