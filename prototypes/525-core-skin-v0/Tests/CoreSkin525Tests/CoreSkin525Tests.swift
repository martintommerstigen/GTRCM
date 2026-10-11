import Foundation
import XCTest
@testable import CoreSkin525

final class CoreSkin525Tests: XCTestCase {
    func testSkinDoesNotAssignCoreState() async {
        let skin = SkinSurface()
        let before = await skin.observe()
        XCTAssertEqual(before.coherence, 0.5)
        let receipt = await skin.present(.active(coherence: 1, intensity: 1))
        XCTAssertEqual(receipt, .offered)
        let queued = await skin.observe()
        XCTAssertEqual(queued.coherence, before.coherence) // queued ≠ applied
        await skin.advanceForLab()
        let after = await skin.observe()
        XCTAssertNotEqual(after.coherence, 1)
        XCTAssertEqual(after.acceptedSignals, 1)
    }

    func testCoreContinuesWithNoSkinInput() async {
        let skin = SkinSurface()
        let before = await skin.observe()
        await skin.advanceForLab(40)
        let after = await skin.observe()
        XCTAssertEqual(after.step, 40)
        XCTAssertEqual(after.acceptedSignals, 0)
        XCTAssertEqual(after.internalTime, 4, accuracy: 1e-9)
        XCTAssertNotEqual(after.coherence, before.coherence)
    }

    func testSkinRejectsMalformedInputs() async {
        let skin = SkinSurface()
        let inputs: [ExteriorEvent] = [
            .ambient(coherence: .nan, intensity: 0.5),
            .active(coherence: 0.2, intensity: .infinity),
            .active(coherence: 1.1, intensity: 1),
            .word("", coherence: 0.5),
            .network(coherence: 0.5, intensity: 0.2, channel: "")
        ]
        for input in inputs {
            let receipt = await skin.present(input)
            XCTAssertEqual(receipt, .filtered)
        }
        await skin.advanceForLab()
        let observation = await skin.observe()
        XCTAssertEqual(observation.acceptedSignals, 0)
    }

    func testTwoSkinsShareOneCoreWithoutSharingWritableState() async {
        let first = SkinSurface()
        let second = await first.attachAnotherSkin()
        let a = await first.observe()
        let b = await second.observe()
        XCTAssertEqual(a.processID, b.processID)
        let receipt = await second.present(.word("hei", coherence: 0.8))
        XCTAssertEqual(receipt, .offered)
        await first.advanceForLab()
        let c = await first.observe()
        XCTAssertEqual(c.storedWordCount, 1)
        let otherView = await second.observe()
        XCTAssertEqual(c, otherView)
    }

    func testCoreCanVetoAnActiveSignalWithoutSkinMutatingIt() async {
        let depletedCore = CoreEngine(initialEnergy: 0.03) // Internal lab fixture
        let skin = SkinSurface(core: depletedCore)
        let receipt = await skin.present(.active(coherence: 1, intensity: 1))
        XCTAssertEqual(receipt, .offered)
        await skin.advanceForLab()
        let after = await skin.observe()
        XCTAssertEqual(after.vetoedSignals, 1)
        XCTAssertEqual(after.acceptedSignals, 0)
        XCTAssertEqual(after.phase, .sleeping)
    }

    func testHistoriesInfluenceFutureCoreState() async {
        let a = SkinSurface(), b = SkinSurface()
        for _ in 0..<35 {
            _ = await a.present(.ambient(coherence: 0.9, intensity: 1))
            _ = await b.present(.ambient(coherence: 0.1, intensity: 1))
            await a.advanceForLab()
            await b.advanceForLab()
        }
        let stateA = await a.observe(), stateB = await b.observe()
        XCTAssertNotEqual(stateA.coherenceIntegral, stateB.coherenceIntegral)
        _ = await a.present(.active(coherence: 0.6, intensity: 1))
        _ = await b.present(.active(coherence: 0.6, intensity: 1))
        await a.advanceForLab()
        await b.advanceForLab()
        let nextA = await a.observe(), nextB = await b.observe()
        XCTAssertNotEqual(nextA.coherence, nextB.coherence)
        XCTAssertEqual(nextA.acceptedSignals, 36)
        XCTAssertEqual(nextB.acceptedSignals, 36)
    }

    func testNewProcessIsNotClaimedToBeOldProcess() async {
        let a = SkinSurface(), b = SkinSurface()
        let x = await a.observe(), y = await b.observe()
        XCTAssertNotEqual(x.processID, y.processID)
        XCTAssertEqual(x.step, 0)
        XCTAssertEqual(y.step, 0)
    }

    func testMailboxIsBoundedAndAcceptanceIsNotGuaranteed() async {
        let skin = SkinSurface()
        var full = 0
        for _ in 0..<140 {
            let result = await skin.present(.ambient(coherence: 0.5, intensity: 0.1))
            if result == .capacityLimited { full += 1 }
        }
        XCTAssertEqual(full, 12)
        let before = await skin.observe()
        XCTAssertEqual(before.discardedSignals, 12)
        XCTAssertEqual(before.acceptedSignals, 0)
        await skin.advanceForLab()
        let after = await skin.observe()
        XCTAssertEqual(after.acceptedSignals, 4)
    }
}
