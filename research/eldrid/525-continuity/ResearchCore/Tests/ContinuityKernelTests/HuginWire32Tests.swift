import Foundation
import XCTest
@testable import ContinuityKernel

final class HuginWire32Tests: XCTestCase {
    private func decoded(_ bytes: Data) -> [Float] {
        let values = Array(bytes)
        return (0..<8).map { offset in
            let i = offset * 4
            let bits = UInt32(values[i]) | UInt32(values[i + 1]) << 8 |
                       UInt32(values[i + 2]) << 16 | UInt32(values[i + 3]) << 24
            return Float(bitPattern: bits)
        }
    }

    func testFrameIsExactlyEightLittleEndianFloats() {
        let s = ContinuityState.initial(
            id: UUID(uuidString: "52552500-0000-4000-8000-525525525525")!
        )
        let observation = ContinuityObservation(s, warning: nil)
        let frame = HuginWire32.encode(observation)
        XCTAssertEqual(frame.count, 32)
        let fields = decoded(frame)
        let theta = observation.hue * 2 * Double.pi
        XCTAssertEqual(fields[0], Float(cos(theta)), accuracy: 0.000001)
        XCTAssertEqual(fields[1], Float(sin(theta)), accuracy: 0.000001)
        XCTAssertEqual(fields[2], Float(observation.lastEffect), accuracy: 0.000001)
        XCTAssertEqual(fields[3], Float(-sin(theta)), accuracy: 0.000001)
        XCTAssertEqual(fields[4], Float(cos(theta)), accuracy: 0.000001)
        XCTAssertEqual(fields[5], Float(observation.entropy), accuracy: 0.000001)
        XCTAssertEqual(fields[6], Float(observation.energy), accuracy: 0.000001)
        XCTAssertEqual(fields[7], Float(observation.coherence), accuracy: 0.000001)
    }

    func testWireFrameContainsOnlyLimitedObservation() {
        var state = ContinuityState.initial()
        let first = HuginWire32.encode(ContinuityObservation(state, warning: nil))
        // Changing internal memory without changing the exported observables
        // must not magically expose those memory bytes to the receiver.
        state.traces[2] = 0.8
        let second = HuginWire32.encode(ContinuityObservation(state, warning: nil))
        XCTAssertEqual(first, second)
        XCTAssertEqual(first.count, 32)
    }
}
