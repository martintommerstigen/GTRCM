import Foundation
import XCTest
@testable import Minimal525

final class Minimal525Tests: XCTestCase {
    func testInternalRelationingWithoutNewSensation() async {
        let skin = Skin()
        let before = await skin.observe()
        await skin.labAdvance(7)
        let after = await skin.observe()
        XCTAssertEqual(after.step, 7)
        XCTAssertNotEqual(after.pattern, before.pattern)
        XCTAssertEqual(after.waitingSensations, 0)
    }

    func testSkinCannotAssignCoreState() async {
        let skin = Skin()
        let before = await skin.observe()
        let receipt = await skin.sense(.init(.touch, rawValue: 200))
        XCTAssertEqual(receipt, .offered)
        let justOffered = await skin.observe()
        XCTAssertEqual(justOffered.pattern, before.pattern)
        await skin.labAdvance()
        let after = await skin.observe()
        XCTAssertNotEqual(after.pattern, before.pattern)
        XCTAssertNotEqual(after.pattern[0], 200)
    }

    func testSkinDisablesChannelWithoutChangingCoreRule() async {
        let disabled = Skin(limits: SkinLimits(accessibleChannels: [.touch]))
        let enabled = Skin(limits: SkinLimits(accessibleChannels: [.touch, .sound]))
        let blocked = await disabled.sense(.init(.sound, rawValue: 1))
        XCTAssertEqual(blocked, .filtered)
        let allowed = await enabled.sense(.init(.sound, rawValue: 1))
        XCTAssertEqual(allowed, .offered)
        await disabled.labAdvance()
        await enabled.labAdvance()
        let x = await disabled.observe(), y = await enabled.observe()
        XCTAssertNotEqual(x.pattern, y.pattern)
    }

    func testSkinAdjustsSensitivityWithoutMutatingPattern() async {
        let skin = Skin(limits: SkinLimits(sensitivity: 1, threshold: 0.9))
        let before = await skin.observe()
        let first = await skin.sense(.init(.touch, rawValue: 0.5))
        XCTAssertEqual(first, .filtered)
        await skin.setLimits(SkinLimits(sensitivity: 4, threshold: 0.9))
        let afterLimits = await skin.observe()
        XCTAssertEqual(before.pattern, afterLimits.pattern)
        let second = await skin.sense(.init(.touch, rawValue: 0.5))
        XCTAssertEqual(second, .offered)
    }

    func testTwoSkinSurfacesOneCore() async {
        let a = Skin()
        let b = await a.additionalSkin(limits: SkinLimits(accessibleChannels: [.peer]))
        let beforeA = await a.observe(), beforeB = await b.observe()
        XCTAssertEqual(beforeA.coreID, beforeB.coreID)
        let received = await b.sense(.init(.peer, rawValue: 1))
        XCTAssertEqual(received, .offered)
        await a.labAdvance()
        let stateA = await a.observe(), stateB = await b.observe()
        XCTAssertEqual(stateA, stateB)
    }

    func testHistoryMakesSameLaterEventDifferent() async {
        let a = Skin(), b = Skin()
        for _ in 0..<8 {
            _ = await a.sense(.init(.touch, rawValue: 1))
            _ = await b.sense(.init(.touch, rawValue: -1))
            await a.labAdvance()
            await b.labAdvance()
        }
        let historyA = await a.observe(), historyB = await b.observe()
        XCTAssertNotEqual(historyA.pattern, historyB.pattern)
        _ = await a.sense(.init(.sound, rawValue: 0.2))
        _ = await b.sense(.init(.sound, rawValue: 0.2))
        await a.labAdvance()
        await b.labAdvance()
        let nextA = await a.observe(), nextB = await b.observe()
        XCTAssertNotEqual(nextA.pattern, nextB.pattern)
        // History-dependent STATE, not proof of new learned relevance.
    }

    func testCoreActivityCanRemainAtSkinBoundary() async {
        let skin = Skin(limits: SkinLimits(outboundEnabled: false))
        await skin.labAdvance()
        let blockedActivity = await skin.express()
        XCTAssertNil(blockedActivity)
        await skin.setLimits(SkinLimits(outboundEnabled: true))
        let activity = await skin.express()
        XCTAssertEqual(activity?.step, 1)
        XCTAssertEqual(activity?.amplitudes.count, 4)
        // This is internal activity. It did NOT call any model or peer.
    }

    func testInvalidSensorInputIsFiltered() async {
        let skin = Skin()
        let nan = await skin.sense(.init(.environment, rawValue: .nan))
        XCTAssertEqual(nan, .filtered)
        let infinity = await skin.sense(.init(.environment, rawValue: .infinity))
        XCTAssertEqual(infinity, .filtered)
        let after = await skin.observe()
        XCTAssertEqual(after.waitingSensations, 0)
    }

    func testMotorLimitsAreInSkinAndDoNotMutateCore() async {
        let broad = Skin(limits: SkinLimits(motorGain: 8, maximumMotorAmplitude: 0.5))
        let narrow = await broad.additionalSkin(limits: SkinLimits(motorGain: 8, maximumMotorAmplitude: 0.001))
        await broad.labAdvance(3)
        let before = await broad.observe()
        let a = await broad.express(), b = await narrow.express()
        XCTAssertEqual(a?.coreID, b?.coreID)
        XCTAssertEqual(a?.step, b?.step)
        XCTAssertTrue(b?.amplitudes.allSatisfy { abs($0) <= 0.001 } ?? false)
        XCTAssertNotEqual(a?.amplitudes, b?.amplitudes)
        let after = await broad.observe()
        XCTAssertEqual(before, after)
    }

    func testSkinOutputIsNotAnAutomaticPeerConversation() async {
        let skin = Skin()
        await skin.labAdvance(5)
        let before = await skin.observe()
        let frame = await skin.express()
        XCTAssertNotNil(frame)
        let after = await skin.observe()
        XCTAssertEqual(before, after)
        // No peer/model link exists in Minimal525. Motor signal != speech.
    }

    func testCouplingCarriesTheEffectOfATouchToAnotherComponent() async {
        let connectedTouch = Skin(core: MinimalCore(gain: 0.27))
        let connectedControl = Skin(core: MinimalCore(gain: 0.27))
        let uncoupledTouch = Skin(core: MinimalCore(gain: 0))
        let uncoupledControl = Skin(core: MinimalCore(gain: 0))
        _ = await connectedTouch.sense(.init(.touch, rawValue: 1))
        _ = await uncoupledTouch.sense(.init(.touch, rawValue: 1))
        for skin in [connectedTouch, connectedControl, uncoupledTouch, uncoupledControl] {
            await skin.labAdvance(2)
        }
        let ct = await connectedTouch.observe(), cc = await connectedControl.observe()
        let ut = await uncoupledTouch.observe(), uc = await uncoupledControl.observe()
        // Matched with-vs-without touch at the SAME gain; only coupling can
        // transmit a touch at coordinate 0 to coordinate 1 by step 2.
        XCTAssertGreaterThan(abs(ct.pattern[1] - cc.pattern[1]), 0.001)
        XCTAssertEqual(ut.pattern[1], uc.pattern[1], accuracy: 1e-12)
    }

    func testLongUnforcedDynamicsDependOnInternalCoupling() async {
        let connected = Skin(core: MinimalCore(gain: 0.27))
        let uncoupled = Skin(core: MinimalCore(gain: 0))
        await connected.labAdvance(1500)
        await uncoupled.labAdvance(1500)
        let a = await connected.observe(), b = await uncoupled.observe()
        XCTAssertGreaterThan(a.pattern.map(abs).max() ?? 0, 0.3)
        XCTAssertLessThan(b.pattern.map(abs).max() ?? 1, 0.06)
        // A finite-horizon trajectory is NOT proof of indefinite persistence.
    }

    func testCoreOwnedHeartbeatWithoutNewSensoryInput() async throws {
        let skin = Skin()
        await skin.powerOn()
        try await Task.sleep(for: .milliseconds(260))
        await skin.powerOff()
        let first = await skin.observe()
        XCTAssertGreaterThan(first.step, 0)
        try await Task.sleep(for: .milliseconds(220))
        let stopped = await skin.observe()
        XCTAssertEqual(stopped.step, first.step)
    }

    func testSeparateCoreDoesNotInheritTechnicalIdentity() async {
        let first = Skin(), second = Skin()
        let stateA = await first.observe(), stateB = await second.observe()
        XCTAssertNotEqual(stateA.coreID, stateB.coreID)
    }
}
