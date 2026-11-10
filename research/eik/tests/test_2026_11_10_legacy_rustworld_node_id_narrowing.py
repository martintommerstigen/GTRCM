"""Isolated arithmetic/model audit of archived RustWorld kindergarden World::step.

This does NOT execute Rust, UDP, or current RustWorld Zero. It mirrors only the
u128->u64 narrowing and existing-node lookup observed in the cited source.
"""
import unittest

MASK64 = (1 << 64) - 1


def modeled_step(header_ids):
    nodes = []
    for header_id in header_ids:
        assert 0 <= header_id < (1 << 128)
        node_id = header_id & MASK64  # Rust `as u64` narrowing semantics
        found = next((n for n in nodes if n['id'] == node_id), None)
        if found is not None:
            found['message_header_id'] = header_id  # existing.msg = msg
        else:
            nodes.append({'id': node_id, 'message_header_id': header_id})
    return nodes


class ArchivedRustWorldNarrowing(unittest.TestCase):
    def test_distinct_u128_ids_collide(self):
        low, high = 1, (1 << 64) + 1
        self.assertNotEqual(low, high)
        self.assertEqual(low & MASK64, high & MASK64)
        self.assertEqual(modeled_step([low, high]),
                         [{'id': 1, 'message_header_id': high}])

    def test_reverse_order_also_collides(self):
        low, high = 1, (1 << 64) + 1
        self.assertEqual(modeled_step([high, low]),
                         [{'id': 1, 'message_header_id': low}])

    def test_different_low_bits_remain_distinct(self):
        nodes = modeled_step([1, (1 << 64) + 2])
        self.assertEqual([n['id'] for n in nodes], [1, 2])

    def test_narrowing_is_not_u128_identity(self):
        self.assertEqual(((1 << 128) - 1) & MASK64, MASK64)
        self.assertEqual((1 << 64) & MASK64, 0)


if __name__ == '__main__':
    unittest.main()
