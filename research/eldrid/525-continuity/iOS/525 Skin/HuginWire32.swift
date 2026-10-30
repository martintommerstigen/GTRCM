import Foundation

/// Exact 32-byte Hugin 4.5 perturbation frame, NOT an RFP4 header.
/// Positions and directions are explicitly a *projection* of limited
/// Core observables, not real 3D particle positions or hidden Core state.
enum HuginWire32 {
    static func encode(_ observation: ContinuityObservation) -> Data {
        let theta = 2 * Double.pi * observation.hue
        let fields: [Float] = [
            Float(cos(theta)), Float(sin(theta)), Float(observation.lastEffect),
            Float(-sin(theta)), Float(cos(theta)), Float(observation.entropy),
            Float(observation.energy), Float(observation.coherence)
        ]
        var output = Data(capacity: 32)
        for field in fields {
            var little = field.bitPattern.littleEndian
            withUnsafeBytes(of: &little) { bytes in
                output.append(contentsOf: bytes)
            }
        }
        return output
    }
}
