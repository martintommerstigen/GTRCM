import Foundation
import Network

/// One transport session for one explicitly initiated experiment.
/// Preserving the UDP source port lets Hugin track successive *expressions*
/// from this Skin channel without pretending to own the Core identity.
final class ContinuityHuginSession {
    enum SessionError: Error {
        case invalidHost
    }

    private let connection: NWConnection
    private let queue = DispatchQueue(label: "525.Skin.HuginLiveSession")
    private let report: (String) -> Void
    private(set) var framesQueued = 0

    init?(ipv4: String, port: UInt16 = 52529,
          report: @escaping (String) -> Void) {
        guard let host = IPv4Address(ipv4),
              let destination = NWEndpoint.Port(rawValue: port) else {
            return nil
        }
        self.report = report
        connection = NWConnection(host: .ipv4(host), port: destination, using: .udp)
        connection.stateUpdateHandler = { [weak self] state in
            switch state {
            case .ready:
                self?.report("ØKT ÅPEN · MOTTAK IKKE BEKREFTET")
            case .failed(let error):
                self?.report("ØKT FEILET · " + error.localizedDescription)
            case .cancelled:
                self?.report("ØKT AVSLUTTET")
            default:
                break
            }
        }
    }

    func start() {
        connection.start(queue: queue)
    }

    func send(_ observation: ContinuityObservation) {
        let bytes = HuginWire32.encode(observation)
        guard bytes.count == 32 else { return }
        framesQueued += 1
        connection.send(content: bytes, completion: .contentProcessed { [weak self] error in
            if let error {
                self?.report("UDP FEIL · " + error.localizedDescription)
            }
        })
    }

    func stop() {
        connection.cancel()
    }
}
