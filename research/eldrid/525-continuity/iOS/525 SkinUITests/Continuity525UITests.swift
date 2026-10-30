import XCTest

/// End-to-end checks for the actual SwiftUI membrane on the simulator.
/// These are NOT substitutes for a physical iPhone acceptance test.
final class Continuity525UITests: XCTestCase {
    override func setUpWithError() throws {
        continueAfterFailure = false
    }

    @MainActor
    func testLocalCoreAndRondellMakeARealLoop() throws {
        let app = XCUIApplication()
        app.launch()

        let counter = app.staticTexts["continuity-transition-count"]
        XCTAssertTrue(counter.waitForExistence(timeout: 15))
        let earlier = counter.label
        let changes = XCTNSPredicateExpectation(
            predicate: NSPredicate(format: "label != %@", earlier),
            object: counter
        )
        XCTAssertEqual(XCTWaiter.wait(for: [changes], timeout: 5), .completed,
                       "Core must continue without new Skin input")

        let impulse = app.buttons["continuity-give-impulse"]
        if !impulse.isHittable { app.swipeUp() }
        XCTAssertTrue(impulse.waitForExistence(timeout: 10))
        impulse.tap()

        let result = app.staticTexts["continuity-offer-status"]
        XCTAssertTrue(result.waitForExistence(timeout: 10))
        let accepted = XCTNSPredicateExpectation(
            predicate: NSPredicate(format: "label CONTAINS[c] %@", "INTEGRERT"),
            object: result
        )
        XCTAssertEqual(XCTWaiter.wait(for: [accepted], timeout: 8), .completed,
                       "A physical-like touch must pass through Skin into Core")
    }

    @MainActor
    func testNoFakeNetworkAndLineageSurvivesRelaunch() throws {
        let app = XCUIApplication()
        app.launch()
        XCTAssertTrue(app.staticTexts["LOKAL · FRAKOBLET"].waitForExistence(timeout: 10))

        let counter = app.staticTexts["continuity-transition-count"]
        XCTAssertTrue(counter.waitForExistence(timeout: 12))
        let before = counter.label
        let firstToken = before.components(separatedBy: " ")
        XCTAssertTrue(firstToken.count >= 2)
        let lineage = firstToken[1]

        app.terminate()
        app.launch()
        let after = app.staticTexts["continuity-transition-count"]
        XCTAssertTrue(after.waitForExistence(timeout: 12))
        XCTAssertTrue(after.label.contains("SPOR " + lineage),
                      "Relaunch should restore CURRENT Core state, not create an unrelated Core")
    }
    @MainActor
    func testBackgroundThenForegroundDoesNotLeaveCoreStopped() throws {
        let app = XCUIApplication()
        app.launch()
        let counter = app.staticTexts["continuity-transition-count"]
        XCTAssertTrue(counter.waitForExistence(timeout: 15))

        // Real OS lifecycle notifications, not a direct actor test setter.
        XCUIDevice.shared.press(.home)
        app.activate()
        XCTAssertTrue(counter.waitForExistence(timeout: 15))

        let before = counter.label
        let changed = XCTNSPredicateExpectation(
            predicate: NSPredicate(format: "label != %@", before),
            object: counter
        )
        XCTAssertEqual(XCTWaiter.wait(for: [changed], timeout: 10), .completed,
                       "The Core must be resumed after returning to foreground")
    }

    @MainActor
    func testExplicitHuginWire32ProbeCanBeSent() throws {
        let app = XCUIApplication()
        app.launch()
        let coreCounter = app.staticTexts["continuity-transition-count"]
        XCTAssertTrue(coreCounter.waitForExistence(timeout: 15))
        let action = app.buttons["continuity-send-hugin-probe"]
        for _ in 0..<6 {
            if action.isHittable { break }
            app.swipeUp()
        }
        XCTAssertTrue(action.waitForExistence(timeout: 12))
        XCTAssertTrue(action.isHittable)
        action.tap()

        // On first local-network usage, the user must explicitly permit it.
        let alert = app.alerts.firstMatch
        if alert.waitForExistence(timeout: 6) {
            let allow = alert.buttons["Allow"]
            if allow.exists { allow.tap() }
        }
        let status = app.staticTexts["continuity-udp-status"]
        XCTAssertTrue(status.waitForExistence(timeout: 15))
        let sent = XCTNSPredicateExpectation(
            predicate: NSPredicate(format: "label CONTAINS[c] %@", "SENDT"),
            object: status
        )
        XCTAssertEqual(XCTWaiter.wait(for: [sent], timeout: 20), .completed,
                       "A test UDP send should complete; receiver is verified separately")
    }

}
