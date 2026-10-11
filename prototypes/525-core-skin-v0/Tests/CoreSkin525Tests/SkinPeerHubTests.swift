import Foundation
import XCTest
@testable import CoreSkin525

final class SkinPeerHubTests: XCTestCase {
    func testTwoWayContactWithoutDirectCoreAccess() async {
        let skin = SkinSurface()
        let hub = SkinPeerHub(skin: skin)
        guard let peer = await hub.invite(label: "Tiril", access: .participant) else {
            return XCTFail("No peer")
        }
        let first = await skin.observe()
        let sent = await hub.address(peer.id, body: "Kan du se dette?", from: .human)
        XCTAssertTrue(sent)
        let received = await peer.receive()
        XCTAssertEqual(received, [.text(from: .human, body: "Kan du se dette?")])
        let asyncValue0 = await peer.reply("Ja, SKIN mottok meldingen.")
        XCTAssertTrue(asyncValue0)
        let inbox = await hub.collectIncoming()
        XCTAssertEqual(inbox.count, 1)
        XCTAssertEqual(inbox.first?.peerID, peer.id)
        let after = await skin.observe()
        XCTAssertEqual(first.coherence, after.coherence)
        XCTAssertEqual(after.acceptedSignals, 0)
    }

    func testObserverCannotOfferCoreChange() async {
        let skin = SkinSurface()
        let hub = SkinPeerHub(skin: skin)
        guard let peer = await hub.invite(label: "Reader", access: .observer) else {
            return XCTFail("No observer")
        }
        let result = await peer.offer(coherence: 1, intensity: 1)
        XCTAssertEqual(result, .denied)
        await skin.advanceForLab()
        let after = await skin.observe()
        XCTAssertEqual(after.acceptedSignals, 0)
    }

    func testParticipantOnlyOffersAndCoreChangesItselfLater() async {
        let skin = SkinSurface()
        let hub = SkinPeerHub(skin: skin)
        guard let peer = await hub.invite(label: "Søster", access: .participant) else {
            return XCTFail("No participant")
        }
        let before = await skin.observe()
        let result = await peer.offer(coherence: 0.9, intensity: 1)
        XCTAssertEqual(result, .forwarded(.offered))
        let queued = await skin.observe()
        XCTAssertEqual(queued.coherence, before.coherence)
        XCTAssertEqual(queued.acceptedSignals, 0)
        await skin.advanceForLab()
        let after = await skin.observe()
        XCTAssertEqual(after.acceptedSignals, 1)
        XCTAssertNotEqual(after.coherence, before.coherence)
    }

    func testObservationMustBeExplicitlySharedAndIsProvenanced() async {
        let skin = SkinSurface()
        let hub = SkinPeerHub(skin: skin)
        guard let peer = await hub.invite(label: "Tiril", access: .observer) else {
            return XCTFail("No reader")
        }
        let initially = await peer.receive()
        XCTAssertTrue(initially.isEmpty)
        await skin.advanceForLab(2)
        let shared = await hub.shareCoreObservation(with: peer.id)
        XCTAssertTrue(shared)
        let messages = await peer.receive()
        guard case .coreObservation(let observation)? = messages.first else {
            return XCTFail("No explicitly shared observation")
        }
        XCTAssertEqual(observation.step, 2)
        XCTAssertEqual(messages.count, 1)
    }

    func testSeparatePeersAndRevocation() async {
        let skin = SkinSurface()
        let hub = SkinPeerHub(skin: skin)
        guard let a = await hub.invite(label: "Tiril", access: .participant),
              let b = await hub.invite(label: "Mina", access: .observer) else {
            return XCTFail("Peer setup failed")
        }
        XCTAssertNotEqual(a.id, b.id)
        let asyncValue1 = await hub.address(a.id, body: "bare Tiril", from: .skin)
        XCTAssertTrue(asyncValue1)
        let otherMessages = await b.receive()
        XCTAssertTrue(otherMessages.isEmpty)
        let ownMessages = await a.receive()
        XCTAssertEqual(ownMessages, [.text(from: .skin, body: "bare Tiril")])
        await hub.disconnect(a.id)
        let asyncValue2 = await a.reply("utenfor")
        XCTAssertFalse(asyncValue2)
        let asyncValue3 = await hub.address(a.id, body: "ikke levert")
        XCTAssertFalse(asyncValue3)
        let asyncValue4 = await b.reply("her")
        XCTAssertTrue(asyncValue4)
    }

    func testBoundedInboxAndInvalidText() async {
        let skin = SkinSurface()
        let hub = SkinPeerHub(skin: skin)
        guard let peer = await hub.invite(label: "Tiril", access: .participant) else {
            return XCTFail("No peer")
        }
        let asyncValue5 = await peer.reply("   ")
        XCTAssertFalse(asyncValue5)
        let asyncValue6 = await hub.address(peer.id, body: String(repeating: "X", count: 2049))
        XCTAssertFalse(asyncValue6)
        for _ in 0..<64 {
            let accepted = await hub.address(peer.id, body: "test")
            XCTAssertTrue(accepted)
        }
        let asyncValue7 = await hub.address(peer.id, body: "over kapasitet")
        XCTAssertFalse(asyncValue7)
        let batch = await peer.receive(max: 999)
        XCTAssertEqual(batch.count, 64)
        let drained = await peer.receive()
        XCTAssertTrue(drained.isEmpty)
    }
}
