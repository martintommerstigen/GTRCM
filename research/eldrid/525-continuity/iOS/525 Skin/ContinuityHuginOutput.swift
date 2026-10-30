import Foundation
import Network

/// Explicit opt-in local probe only. The Core never sees sockets.
/// A successful UDP send completion is NOT proof of receiver delivery.
enum ContinuityHuginOutput {
    static func transmit(_ observation: ContinuityObservation,
                         ipv4: String,
                         port: UInt16 = 52529,
                         complete: @escaping (Result<Void, Error>) -> Void) {
        guard let address = IPv4Address(ipv4),
              let destination = NWEndpoint.Port(rawValue: port) else {
            complete(.failure(OutputError.invalidAddress))
            return
        }
        let frame = HuginWire32.encode(observation)
        guard frame.count == 32 else {
            complete(.failure(OutputError.invalidFrame))
            return
        }
        let connection = NWConnection(
            host: .ipv4(address),
            port: destination,
            using: .udp
        )
        let queue = DispatchQueue(label: "525-Continuity.Skin.HuginWire32")
        connection.stateUpdateHandler = { state in
            switch state {
            case .ready:
                connection.send(content: frame, completion: .contentProcessed { error in
                    connection.cancel()
                    if let error { complete(.failure(error)) }
                    else { complete(.success(())) }
                })
            case .failed(let error):
                connection.cancel()
                complete(.failure(error))
            default:
                break
            }
        }
        connection.start(queue: queue)
    }

    enum OutputError: LocalizedError {
        case invalidAddress
        case invalidFrame

        var errorDescription: String? {
            switch self {
            case .invalidAddress: "Bruk en gyldig IPv4-adresse på lokalnettet"
            case .invalidFrame: "Hugin-testpakken er ikke 32 byte"
            }
        }
    }
}
