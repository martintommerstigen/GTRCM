import Foundation
import XCTest
@testable import CoreSkin525

private actor ModelCallCount {
    private var count = 0
    func increment() { count += 1 }
    func get() -> Int { count }
}

private actor FlakyModel {
    private var calls = 0
    func reply(_ messages: [SkinOutbound]) throws -> String {
        calls += 1
        if calls == 1 { throw URLError(.timedOut) }
        return "Mottatt etter retry"
    }
    func get() -> Int { calls }
}

final class SkinModelInvocationTests: XCTestCase {
    func testOnlyHumanOrSkinInvocationCallsModel() async {
        let skin = SkinSurface()
        let hub = SkinPeerHub(skin: skin)
        guard let port = await hub.invite(label: "Peer", access: .observer) else {
            return XCTFail("No port")
        }
        let counter = ModelCallCount()
        let adapter = SkinModelInvocation(port: port) { messages in
            await counter.increment()
            return "Svar på \(messages.count) melding(er)"
        }
        let sent = await hub.address(port.id, body: "Kan du svare meg?")
        XCTAssertTrue(sent)
        let before = await counter.get()
        XCTAssertEqual(before, 0)
        let initial = await skin.observe()
        let firstResult = await adapter.invokeOnce()
        XCTAssertEqual(firstResult, .delivered)
        let called = await counter.get()
        XCTAssertEqual(called, 1)
        let incoming = await hub.collectIncoming()
        XCTAssertEqual(incoming.map(\.body), ["Svar på 1 melding(er)"])
        let after = await skin.observe()
        XCTAssertEqual(initial, after)
        let emptyResult = await adapter.invokeOnce()
        XCTAssertEqual(emptyResult, .noRequest)
        let finalCalls = await counter.get()
        XCTAssertEqual(finalCalls, 1)
    }

    func testOnlyExplicitlySharedCoreObservationReachesResponder() async {
        let skin = SkinSurface()
        let hub = SkinPeerHub(skin: skin)
        guard let port = await hub.invite(label: "Peer", access: .observer) else {
            return XCTFail("No port")
        }
        let observed = ModelCallCount()
        let adapter = SkinModelInvocation(port: port) { messages in
            if messages.contains(where: {
                if case .coreObservation = $0 { return true }
                return false
            }) { await observed.increment() }
            return "ok"
        }
        let sent = await hub.address(port.id, body: "hei")
        XCTAssertTrue(sent)
        let result1 = await adapter.invokeOnce()
        XCTAssertEqual(result1, .delivered)
        let count1 = await observed.get()
        XCTAssertEqual(count1, 0)
        let shared = await hub.shareCoreObservation(with: port.id)
        XCTAssertTrue(shared)
        let result2 = await adapter.invokeOnce()
        XCTAssertEqual(result2, .delivered)
        let count2 = await observed.get()
        XCTAssertEqual(count2, 1)
    }

    func testFailedModelCallRequiresNewInitiationAndRetainsRequest() async {
        let skin = SkinSurface()
        let hub = SkinPeerHub(skin: skin)
        guard let port = await hub.invite(label: "Peer", access: .observer) else {
            return XCTFail("No port")
        }
        let model = FlakyModel()
        let adapter = SkinModelInvocation(port: port) { messages in
            try await model.reply(messages)
        }
        let sent = await hub.address(port.id, body: "første spørsmål")
        XCTAssertTrue(sent)
        let failed = await adapter.invokeOnce()
        XCTAssertEqual(failed, .modelFailed)
        let empty = await hub.collectIncoming()
        XCTAssertTrue(empty.isEmpty)
        let firstCalls = await model.get()
        XCTAssertEqual(firstCalls, 1)
        let delivered = await adapter.invokeOnce()
        XCTAssertEqual(delivered, .delivered)
        let secondCalls = await model.get()
        XCTAssertEqual(secondCalls, 2)
        let incoming = await hub.collectIncoming()
        XCTAssertEqual(incoming.map(\.body), ["Mottatt etter retry"])
    }

    func testModelCannotPretendToSendMoreThanSkinAccepts() async {
        let skin = SkinSurface()
        let hub = SkinPeerHub(skin: skin)
        guard let port = await hub.invite(label: "Peer", access: .observer) else {
            return XCTFail("No port")
        }
        let adapter = SkinModelInvocation(port: port) { _ in String(repeating: "X", count: 2049) }
        let sent = await hub.address(port.id, body: "kort")
        XCTAssertTrue(sent)
        let result = await adapter.invokeOnce()
        XCTAssertEqual(result, .invalidReply)
        let inbox = await hub.collectIncoming()
        XCTAssertTrue(inbox.isEmpty)
    }
}
