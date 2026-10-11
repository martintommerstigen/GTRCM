import Foundation
import CoreSkin525

@main
struct Lab525 {
    static func main() async throws {
        let colorSkin = SkinSurface()
        let anotherSkin = await colorSkin.attachAnotherSkin()
        let first = await colorSkin.observe()
        print("525 Lab: Core process \(first.processID), step \(first.step)")

        await colorSkin.start() // CORE begins its own heartbeat.
        print("SKIN A sent: \(await colorSkin.present(.ambient(coherence: 0.8, intensity: 0.4)))")
        print("SKIN B sent: \(await anotherSkin.present(.word("hei", coherence: 0.6)))")
        try await Task.sleep(for: .milliseconds(650))
        let after = await anotherSkin.observe()
        await colorSkin.stop()
        print("CORE step=\(after.step), coherence=\(after.coherence), energy=\(after.energyReserve)")
        print("accepted=\(after.acceptedSignals), vetoed=\(after.vetoedSignals), stored-words=\(after.storedWordCount)")
        print("CORE continues, even when no SKIN message is arriving. No internal state setter exposed.")
    }
}
