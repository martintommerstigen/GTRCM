import Foundation
import XCTest
@testable import ContinuityKernel

final class ContinuityArchiveTests: XCTestCase {
    private func scratch() throws -> URL {
        let directory = FileManager.default.temporaryDirectory
            .appendingPathComponent("525-archive-test-" + UUID().uuidString)
        try FileManager.default.createDirectory(at: directory,
                                                 withIntermediateDirectories: true)
        addTeardownBlock { try? FileManager.default.removeItem(at: directory) }
        return directory.appendingPathComponent("current-state-v1.json")
    }

    func testFirstBootHasNoFabricatedStepsAndIsWriteable() throws {
        let archive = ContinuityArchive(url: try scratch())
        let loaded = archive.load()
        XCTAssertEqual(loaded.disposition, .new)
        XCTAssertEqual(loaded.state.transitions, 0)
        XCTAssertTrue(loaded.mayWrite)
        try archive.save(loaded.state, allowed: loaded.mayWrite)
        XCTAssertEqual(archive.load().disposition, .restored)
    }

    func testAtomicRoundTripKeepsLineageAndOnlyCurrentState() throws {
        let archive = ContinuityArchive(url: try scratch())
        var state = archive.load().state
        for _ in 0..<241 { ContinuityRule.advance(&state) }
        _ = ContinuityRule.receive(
            ContinuityImpulse(channels: [0.5, -0.2, 0.8, 0], intensity: 0.6),
            into: &state
        )
        try archive.save(state, allowed: true)
        let loaded = archive.load()
        XCTAssertEqual(loaded.state, state)
        XCTAssertEqual(loaded.state.transitions, 241)
        XCTAssertEqual(loaded.state.lineageID, state.lineageID)
        XCTAssertEqual(loaded.disposition, .restored)
    }

    func testCorruptArchiveCannotBeOverwrittenAccidentally() throws {
        let url = try scratch()
        let original = Data([0x00, 0x01, 0xFF, 0xFE])
        try original.write(to: url, options: .atomic)
        let archive = ContinuityArchive(url: url)
        let loaded = archive.load()
        XCTAssertEqual(loaded.disposition, .unreadable)
        XCTAssertFalse(loaded.mayWrite)
        XCTAssertThrowsError(try archive.save(loaded.state, allowed: loaded.mayWrite))
        XCTAssertEqual(try Data(contentsOf: url), original)
    }

    func testStructurallyInvalidButDecodableArchiveIsPreserved() throws {
        let url = try scratch()
        var state = ContinuityState.initial()
        state.sensitivities = [1, 0, 1, 1] // Codable, not valid physical register.
        let original = try JSONEncoder().encode(state)
        try original.write(to: url, options: .atomic)
        let archive = ContinuityArchive(url: url)
        let loaded = archive.load()
        XCTAssertEqual(loaded.disposition, .unreadable)
        XCTAssertThrowsError(try archive.save(loaded.state, allowed: loaded.mayWrite))
        XCTAssertEqual(try Data(contentsOf: url), original)
    }

    func testInvalidStateIsNeverWritten() throws {
        let url = try scratch()
        let archive = ContinuityArchive(url: url)
        var state = archive.load().state
        state.phases[0] = .infinity
        XCTAssertThrowsError(try archive.save(state, allowed: true))
        XCTAssertFalse(FileManager.default.fileExists(atPath: url.path))
    }
}
