import MultipeerConnectivity
import SwiftUI

// MARK: - GTRCM PROTOKOLL DEFINISJONER

enum NodeRole: String, Codable {
    case generalist   // Standard 525
    case financial    // Spesialist
    case strategic    // Spesialist
    case biological   // Spesialist
}

struct GTRCM_Envelope: Codable {
    let senderName: String
    let content: String
    let timestamp: Date
    let nodeIdentity: String
    let role: NodeRole
    let entropyState: Double // Hvor stabil er senderen?
}

// MARK: - BIOMESH (SENSORIUM)

class BioMesh: NSObject, ObservableObject {
    
    // KOBLING TIL LIVET
    var nucleus: NodeNucleus?
    
    // KONFIGURASJON
    private let serviceType = "gtrcm-signal" // Kanalen vår
    private let myPeerId = MCPeerID(displayName: UIDevice.current.name)
    private let serviceAdvertiser: MCNearbyServiceAdvertiser
    private let serviceBrowser: MCNearbyServiceBrowser
    private let session: MCSession
    
    // INNKOMMENDE MELDINGER (Som UI kan vise)
    @Published var receivedMessages: [GTRCM_Envelope] = []
    
    override init() {
        self.session = MCSession(peer: myPeerId, securityIdentity: nil, encryptionPreference: .required)
        self.serviceAdvertiser = MCNearbyServiceAdvertiser(peer: myPeerId, discoveryInfo: ["nodeType": "525"], serviceType: serviceType)
        self.serviceBrowser = MCNearbyServiceBrowser(peer: myPeerId, serviceType: serviceType)
        
        super.init()
        
        session.delegate = self
        serviceAdvertiser.delegate = self
        serviceBrowser.delegate = self
    }
    
    // START SANSEAPPARATET
    func activate(nucleus: NodeNucleus) {
        self.nucleus = nucleus
        print("📡 BioMesh: Listening for GTRCM signals...")
        serviceAdvertiser.startAdvertisingPeer()
        serviceBrowser.startBrowsingForPeers()
    }
    
    // STOPP (VED SØVN ELLER DØD)
    func deactivate() {
        serviceAdvertiser.stopAdvertisingPeer()
        serviceBrowser.stopBrowsingForPeers()
        session.disconnect()
    }
    
    // SEND MELDING (RELASJONERING)
    func broadcast(content: String, role: NodeRole = .generalist) {
        guard let nucleus = nucleus else { return }
        
        let envelope = GTRCM_Envelope(
            senderName: myPeerId.displayName,
            content: content,
            timestamp: Date(),
            nodeIdentity: nucleus.identity,
            role: role,
            entropyState: nucleus.entropySaturation
        )
        
        if let data = try? JSONEncoder().encode(envelope) {
            // Send til alle tilkoblede noder
            if !session.connectedPeers.isEmpty {
                try? session.send(data, toPeers: session.connectedPeers, with: .reliable)
            }
        }
    }
}

// MARK: - DELEGATES (HÅNDTERING AV HENDELSER)

extension BioMesh: MCSessionDelegate, MCNearbyServiceAdvertiserDelegate, MCNearbyServiceBrowserDelegate {
    
    // 1. ENDRING I FELTET (Noder kommer/går)
    func session(_ session: MCSession, peer peerID: MCPeerID, didChange state: MCSessionState) {
        DispatchQueue.main.async {
            self.nucleus?.connectedPeers = session.connectedPeers.count
            // Beregn felt-koherens (forenklet: flere noder = sterkere felt)
            self.nucleus?.fieldCoherence = Double(session.connectedPeers.count) * 0.2
        }
    }
    
    // 2. MOTTAK AV DATA (Hørselsnerven)
    func session(_ session: MCSession, didReceive data: Data, fromPeer peerID: MCPeerID) {
        // NEGATIV SELEKSJON: Er dette støy?
        guard let envelope = try? JSONDecoder().decode(GTRCM_Envelope.self, from: data) else {
            print("⚠️ BioMesh: Pruning connection to \(peerID.displayName) (Invalid Protocol)")
            // session.cancelConnectPeer(peerID) // Kan aktiveres for strengere regime
            return
        }
        
        // EKSPERT-VEKTING
        if envelope.role != .generalist {
            print("🎓 Expert signal detected from \(envelope.senderName)")
        }
        
        DispatchQueue.main.async {
            self.receivedMessages.append(envelope)
        }
    }
    
    // 3. OPPDAGELSE (Synsnerven)
    func browser(_ browser: MCNearbyServiceBrowser, foundPeer peerID: MCPeerID, withDiscoveryInfo info: [String : String]?) {
        print("👋 BioMesh: Signal detected from \(peerID.displayName). Integrating...")
        browser.invitePeer(peerID, to: session, withContext: nil, timeout: 10)
    }
    
    func browser(_ browser: MCNearbyServiceBrowser, lostPeer peerID: MCPeerID) {
        print("🔻 BioMesh: Signal lost: \(peerID.displayName)")
    }
    
    // 4. INVITASJON (Aksept)
    func advertiser(_ advertiser: MCNearbyServiceAdvertiser, didReceiveInvitationFromPeer peerID: MCPeerID, withContext context: Data?, invitationHandler: @escaping (Bool, MCSession?) -> Void) {
        invitationHandler(true, session)
    }
    
    // Boilerplate (Må være her)
    func session(_ session: MCSession, didReceive stream: InputStream, withName streamName: String, fromPeer peerID: MCPeerID) {}
    func session(_ session: MCSession, didStartReceivingResourceWithName resourceName: String, fromPeer peerID: MCPeerID, with progress: Progress) {}
    func session(_ session: MCSession, didFinishReceivingResourceWithName resourceName: String, fromPeer peerID: MCPeerID, at localURL: URL?, withError error: Error?) {}
}
//  Created by Martin Tømmerstigen on 18/01/2026.
//

