import Foundation
import Minimal525

@main
struct SensorimotorDemo {
    static func main() async throws {
        let skin = Skin(limits: SkinLimits(accessibleChannels: [.touch, .sound],
                                          motorGain: 8, maximumMotorAmplitude: 0.5))
        let secondSkin = await skin.additionalSkin(limits: SkinLimits(
            accessibleChannels: [.peer], motorGain: 8, maximumMotorAmplitude: 0.001))
        let before = await skin.observe()
        print("CORE started at step \(before.step), pattern \(before.pattern)")
        print("Touch → SKIN: \(await skin.sense(SenseEvent(.touch, rawValue: 0.8)))")
        await skin.powerOn()
        try await Task.sleep(for: .milliseconds(370))
        await skin.powerOff()
        let after = await skin.observe()
        print("CORE progressed to step \(after.step), pattern \(after.pattern)")
        let viaSecond = await secondSkin.observe()
        print("Same CORE through two SKINs: \(after.coreID == viaSecond.coreID)")
        if let wide = await skin.express(), let narrow = await secondSkin.express() {
            print("Motor capacity A: \(wide.amplitudes)")
            print("Motor capacity B: \(narrow.amplitudes)")
        }
        print("No SB was contacted. No model call was made. Motor amplitudes are simulation values.")
    }
}
