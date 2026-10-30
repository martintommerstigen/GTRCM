import Foundation
import XCTest
@testable import ContinuityKernel

final class ContinuityKernelTests: XCTestCase {
    let fixedID = UUID(uuidString: "52552500-0000-4000-8000-525525525525")!

    func testUnforcedCoreContinues() {
        var state = ContinuityState.initial(id: fixedID)
        let start = state
        for _ in 0..<200 { ContinuityRule.advance(&state) }
        XCTAssertEqual(state.transitions, 200)
        XCTAssertNotEqual(start.phases, state.phases)
        XCTAssertGreaterThanOrEqual(state.energy, 0)
        XCTAssertLessThanOrEqual(state.energy, 1)
        XCTAssertEqual(state.lineageID, fixedID)
    }

    func testDeterministicReplay() {
        var left = ContinuityState.initial(id: fixedID)
        var right = left
        for _ in 0..<500 {
            ContinuityRule.advance(&left)
            ContinuityRule.advance(&right)
        }
        XCTAssertEqual(left, right)
    }

    func testRealSenseChangesLaterContinuation() {
        var sensed = ContinuityState.initial(id: fixedID)
        var control = sensed
        let impulse = ContinuityImpulse(channels: [0.8, -0.4, 0.2, 1], intensity: 0.7)
        XCTAssertTrue(ContinuityRule.receive(impulse, into: &sensed))
        for _ in 0..<100 {
            ContinuityRule.advance(&sensed)
            ContinuityRule.advance(&control)
        }
        XCTAssertNotEqual(sensed.phases, control.phases)
        XCTAssertEqual(sensed.accepted, 1)
        XCTAssertEqual(control.accepted, 0)
    }

    func testSenseCannotSetInternalValues() {
        var state = ContinuityState.initial(id: fixedID)
        let initial = state
        let bad = ContinuityImpulse(channels: [0, 5, 0, 0], intensity: 1)
        XCTAssertFalse(ContinuityRule.receive(bad, into: &state))
        XCTAssertEqual(state.phases, initial.phases)
        XCTAssertEqual(state.energy, initial.energy)
        XCTAssertEqual(state.refused, 1)
    }

    func testVetoWithInsufficientResources() {
        var state = ContinuityState.initial(id: fixedID)
        state.energy = 0.03
        XCTAssertFalse(ContinuityRule.receive(
            ContinuityImpulse(channels: [1, 1, 1, 1], intensity: 1),
            into: &state
        ))
        XCTAssertEqual(state.refused, 1)
        XCTAssertEqual(state.energy, 0.03)
    }

    func testCurrentTraceSurvivesSerializationWithoutFabricatedTicks() throws {
        var state = ContinuityState.initial(id: fixedID)
        for _ in 0..<40 { ContinuityRule.advance(&state) }
        XCTAssertTrue(ContinuityRule.receive(
            ContinuityImpulse(channels: [0.2, 0.4, 0.6, -0.1], intensity: 0.4),
            into: &state
        ))
        let data = try JSONEncoder().encode(state)
        let restored = try JSONDecoder().decode(ContinuityState.self, from: data)
        XCTAssertEqual(restored, state)
        XCTAssertEqual(restored.transitions, 40)
        XCTAssertEqual(restored.lineageID, fixedID)
    }

    func testNegativePerturbationWrapsPhaseWithoutInvalidArchive() {
        var state = ContinuityState.initial(id: fixedID)
        state.phases[0] = 0.0001
        XCTAssertTrue(ContinuityRule.receive(
            ContinuityImpulse(channels: [-1, 0, 0, 0], intensity: 1),
            into: &state
        ))
        XCTAssertGreaterThanOrEqual(state.phases[0], 0)
        XCTAssertLessThan(state.phases[0], ContinuityRule.twoPi)
        XCTAssertTrue(ContinuityArchive.isValid(state))
    }

    func testManyStepsStayFinite() {
        var state = ContinuityState.initial(id: fixedID)
        for n in 0..<10000 {
            if n % 53 == 0 {
                _ = ContinuityRule.receive(
                    ContinuityImpulse(channels: [0.2, 0.6, -0.3, 0.5], intensity: 0.9),
                    into: &state
                )
            }
            ContinuityRule.advance(&state)
            XCTAssertTrue(state.phases.allSatisfy(\.isFinite))
            XCTAssertTrue(state.traces.allSatisfy(\.isFinite))
            XCTAssertTrue(state.energy.isFinite)
            XCTAssertTrue(state.coherence.isFinite)
        }
    }
}
