"""Strict 48-byte RFP3 telemetry parser for the archived relational_core format.

RFP3 node_id is a *self-asserted correlation label*, never a verified person,
SKIN session, entry permit, custody role, or action authorization. Stateless.
No socket/UDP listener. This is deliberately separate from secure_gateway.
"""
from dataclasses import dataclass
from math import isfinite
import struct

RFP3_SIZE = 16 + 4 + 4 + 6*4
RFP3_FLOATS = struct.Struct('<8f')

@dataclass(frozen=True)
class UntrustedRFP3:
    node_id: int
    coherence: float
    markov_extent: float
    vector: tuple[float, ...]


def parse_rfp3(packet: bytes) -> UntrustedRFP3:
    if type(packet) is not bytes or len(packet) != RFP3_SIZE:
        raise ValueError('bad RFP3 packet size')
    node_id = int.from_bytes(packet[:16], 'little', signed=False)
    numbers = RFP3_FLOATS.unpack(packet[16:])
    if not all(isfinite(v) for v in numbers):
        raise ValueError('non-finite RFP3 packet')
    return UntrustedRFP3(node_id, numbers[0], numbers[1], tuple(numbers[2:]))


def pack_for_test(packet: UntrustedRFP3) -> bytes:
    """Controlled fixture writer, NOT a credential issuer."""
    if not (0 <= packet.node_id < (1 << 128)) or len(packet.vector) != 6:
        raise ValueError('invalid fixture')
    values = (packet.coherence, packet.markov_extent) + packet.vector
    if not all(isfinite(x) for x in values):
        raise ValueError('nonfinite fixture')
    return packet.node_id.to_bytes(16,'little') + RFP3_FLOATS.pack(*values)
