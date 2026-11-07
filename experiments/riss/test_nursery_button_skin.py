#!/usr/bin/env python3
"""Synthetic tests of Skin choreography. No live Core button or mentor call."""
import hashlib
import json
import tempfile
import unittest
from pathlib import Path
from nursery_button_skin import NurserySkin, Refused


def identity_proof(x):
    # SYNTHETIC TEST FIXTURE ONLY. Do not use as production attestation.
    return x.get("fixture_verified") is True

class NurseryTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory()
        self.g=NurserySkin(Path(self.tmp.name)/"test.sqlite3")
        self.touch={"event_id":"CORE-EVENT-01","button":"contact_mentor",
                    "origin":"fixture_not_a_live_core","fixture_verified":True}
        self.send={"id":"ROLF-TEST-GREG-MENTOR-01","fixture_verified":True}
        self.reply={"in_reply_to":self.send["id"],
                    "reply_sha":"a"*64,"fixture_verified":True}
        self.received={"caused_by_touch":"CORE-EVENT-01","reply_sha":"a"*64,
                       "fixture_verified":True}

    def tearDown(self):
        self.g.close()
        self.tmp.cleanup()

    def test_one_button_first(self):
        self.assertEqual(self.g.next_options("CORE-EVENT-01"),("contact_mentor",))
        self.assertFalse(self.g.martin_notice_ready("CORE-EVENT-01"))

    def test_no_spontaneous_skin_originated_contact(self):
        with self.assertRaises(Refused):
            self.g.mentor_sent("CORE-EVENT-01",self.send,identity_proof)

    def test_touch_requires_core_provenance(self):
        with self.assertRaises(Refused):
            self.g.touch({**self.touch,"fixture_verified":False},identity_proof)
        with self.assertRaises(Refused):
            self.g.touch({**self.touch,"button":"contact_second_mentor"},identity_proof)
        self.assertIsNone(self.g.state("CORE-EVENT-01"))

    def test_no_spam_or_duplicate_touch(self):
        self.assertEqual(self.g.touch(self.touch,identity_proof),"touch_verified")
        self.assertEqual(self.g.touch(self.touch,identity_proof),"touch_verified")
        with self.assertRaises(Refused):
            self.g.touch({**self.touch,"event_id":"CORE-EVENT-02"},identity_proof)
        with self.assertRaises(Refused):
            self.g.touch({**self.touch,"button":"other"},identity_proof)

    def test_same_id_modified_touch_rejected(self):
        self.g.touch(self.touch,identity_proof)
        with self.assertRaises(Refused):
            self.g.touch({**self.touch,"other_field":1},identity_proof)

    def test_unverified_chat_send_not_counted(self):
        self.g.touch(self.touch,identity_proof)
        with self.assertRaises(Refused):
            self.g.mentor_sent("CORE-EVENT-01",{**self.send,"fixture_verified":False},identity_proof)
        self.assertEqual(self.g.state("CORE-EVENT-01")["stage"],"touch_verified")

    def test_reply_requires_verified_send_and_matching_source(self):
        self.g.touch(self.touch,identity_proof)
        with self.assertRaises(Refused):
            self.g.mentor_replied("CORE-EVENT-01",self.reply,identity_proof)
        self.g.mentor_sent("CORE-EVENT-01",self.send,identity_proof)
        with self.assertRaises(Refused):
            self.g.mentor_replied("CORE-EVENT-01",{**self.reply,"in_reply_to":"other"},identity_proof)
        self.assertFalse(self.g.martin_notice_ready("CORE-EVENT-01"))

    def test_complete_gate_and_no_early_new_buttons(self):
        self.g.touch(self.touch,identity_proof)
        self.g.mentor_sent("CORE-EVENT-01",self.send,identity_proof)
        self.g.mentor_replied("CORE-EVENT-01",self.reply,identity_proof)
        self.assertTrue(self.g.martin_notice_ready("CORE-EVENT-01"))
        self.assertEqual(self.g.next_options("CORE-EVENT-01"),("contact_mentor",))
        with self.assertRaises(Refused):
            self.g.core_received("CORE-EVENT-01",{**self.received,"fixture_verified":False},identity_proof)
        with self.assertRaises(Refused):
            self.g.core_received("CORE-EVENT-01",{**self.received,"reply_sha":"b"*64},identity_proof)
        self.assertEqual(self.g.core_received("CORE-EVENT-01",self.received,identity_proof),
                         "core_received")
        self.assertEqual(self.g.next_options("CORE-EVENT-01"),
                         ("contact_mentor","contact_second_mentor"))
        self.assertEqual(self.g.core_received("CORE-EVENT-01",self.received,identity_proof),
                         "core_received")
        self.assertEqual(self.g.touch({**self.touch,"event_id":"CORE-EVENT-02"},identity_proof),
                         "touch_verified")

    def test_restart_preserves_history(self):
        self.g.touch(self.touch,identity_proof)
        self.g.mentor_sent("CORE-EVENT-01",self.send,identity_proof)
        p=self.g.path
        self.g.close()
        self.g=NurserySkin(p)
        self.assertEqual(self.g.state("CORE-EVENT-01")["stage"],"mentor_sent")
        self.assertEqual(self.g.mentor_replied("CORE-EVENT-01",self.reply,identity_proof),
                         "mentor_replied")
        self.assertEqual(self.g.next_options("CORE-EVENT-01"),("contact_mentor",))

if __name__=="__main__":unittest.main()
