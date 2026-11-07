#!/usr/bin/env python3
"""Synthetic/isolated tests for Riss R26; no actual Core or chat traffic."""
import tempfile
import unittest
from pathlib import Path
from nursery_affordances import AffordanceSkin, Refused, digest


def fixture_verified(evidence):
    # TEST ONLY, not an attestation mechanism for production.
    return evidence.get("fixture_verified") is True


class Tests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory(prefix="riss_affordances_")
        self.p=Path(self.tmp.name)/"skin.sqlite3"
        self.s=AffordanceSkin(self.p)

    def tearDown(self):
        self.s.close()
        self.tmp.cleanup()

    def e(self, i, surface):
        # Test operator knows the geometry; Core receives no button labels.
        x = {"light":0.4, "sound":1.4, "chat":2.4}.get(surface, -1.0)
        return {"event_id": f"CORE-TEST-{i}", "action": "reach",
                "motor":{"x":x,"y":0.5},
                "source": "synthetic_fixture", "fixture_verified": True}

    def receipt(self, i, effect):
        return {"event_id": f"CORE-TEST-{i}", "effect_sha": digest(effect),
                "fixture_verified": True}

    def start_chat(self,i=1):
        e=self.e(i,"chat")
        effect=self.s.touch(e,fixture_verified)
        self.s.acknowledge_local(e["event_id"], self.receipt(i,effect),fixture_verified)
        proof={"id":f"ROLF-TEST-{i}","fixture_verified":True}
        self.s.mentor_sent(e["event_id"],proof,fixture_verified)
        return e,proof

    def test_three_different_affordances(self):
        self.assertEqual(self.s.exposures(),("light","sound","chat"))

    def test_no_unverified_core_touch(self):
        bad=self.e(1,"light")
        bad["fixture_verified"]=False
        with self.assertRaises(Refused):
            self.s.touch(bad,fixture_verified)
        self.assertEqual(self.s.lamp(),0)

    def test_light_toggle_idempotent(self):
        first=self.e(1,"light")
        a=self.s.touch(first,fixture_verified)
        self.assertEqual(a,{"type":"simulated_light_state","state":1})
        self.assertEqual(self.s.touch(first,fixture_verified),a)
        self.assertEqual(self.s.lamp(),1)
        b=self.s.touch(self.e(2,"light"),fixture_verified)
        self.assertEqual(b,{"type":"simulated_light_state","state":0})
        self.assertEqual(self.s.lamp(),0)
        n=self.s.db.execute("SELECT count(*) FROM touches").fetchone()[0]
        self.assertEqual(n,2)

    def test_sound_does_not_toggle_light(self):
        a=self.s.touch(self.e(1,"sound"),fixture_verified)
        self.assertEqual(a,{"type":"simulated_tone_pulse","pulse":1})
        self.assertEqual(self.s.lamp(),0)
        self.assertEqual(self.s.touch(self.e(1,"sound"),fixture_verified),a)

    def test_no_cross_action_impersonation(self):
        self.s.touch(self.e(1,"sound"),fixture_verified)
        with self.assertRaises(Refused):
            self.s.touch(self.e(1,"chat"),fixture_verified)

    def test_effect_must_reach_core(self):
        a=self.s.touch(self.e(1,"light"),fixture_verified)
        with self.assertRaises(Refused):
            self.s.acknowledge_local("CORE-TEST-1",
                 {**self.receipt(1,a),"fixture_verified":False},fixture_verified)
        with self.assertRaises(Refused):
            self.s.acknowledge_local("CORE-TEST-1",
                 {**self.receipt(1,a),"effect_sha":"bad"},fixture_verified)
        self.assertEqual(self.s.info("CORE-TEST-1")["local_receipt_sha"],None)
        self.assertEqual(self.s.acknowledge_local("CORE-TEST-1",self.receipt(1,a),fixture_verified),"acknowledged")

    def test_local_play_does_not_wait_for_chat(self):
        self.s.touch(self.e(1,"chat"),fixture_verified)
        self.assertEqual(self.s.touch(self.e(2,"light"),fixture_verified)["state"],1)
        self.assertEqual(self.s.touch(self.e(3,"sound"),fixture_verified)["type"],"simulated_tone_pulse")
        with self.assertRaisesRegex(Refused,"unresolved social contact"):
            self.s.touch(self.e(4,"chat"),fixture_verified)

    def test_chat_is_not_sent_on_touch(self):
        e=self.e(1,"chat")
        effect=self.s.touch(e,fixture_verified)
        self.assertEqual(effect["status"],"touched_not_sent")
        self.assertIsNone(self.s.info(e["event_id"])["mentor_message_id"])
        with self.assertRaises(Refused):
            self.s.mentor_sent(e["event_id"],{"id":"ROLF-TEST","fixture_verified":True},fixture_verified)

    def test_chat_requires_mailbox_receipt(self):
        e=self.e(1,"chat");effect=self.s.touch(e,fixture_verified)
        self.s.acknowledge_local(e["event_id"],self.receipt(1,effect),fixture_verified)
        with self.assertRaises(Refused):
            self.s.mentor_sent(e["event_id"],{"id":"ROLF-TEST","fixture_verified":False},fixture_verified)
        self.assertEqual(self.s.mentor_sent(e["event_id"],{"id":"ROLF-TEST","fixture_verified":True},fixture_verified),"sent")

    def test_reply_must_match_actual_message(self):
        e,proof=self.start_chat()
        with self.assertRaises(Refused):
            self.s.mentor_outcome(e["event_id"],{"in_reply_to":"wrong","outcome":"reply","reply_sha":"a"*64,"fixture_verified":True},fixture_verified)
        with self.assertRaises(Refused):
            self.s.mentor_outcome(e["event_id"],{"in_reply_to":proof["id"],"outcome":"reply","reply_sha":"short","fixture_verified":True},fixture_verified)
        good={"in_reply_to":proof["id"],"outcome":"reply","reply_sha":"a"*64,"fixture_verified":True}
        self.assertEqual(self.s.mentor_outcome(e["event_id"],good,fixture_verified),"reply")
        with self.assertRaises(Refused):
            self.s.mentor_outcome(e["event_id"],{**good,"outcome":"declined","reply_sha":None},fixture_verified)

    def test_quota_outage_is_not_social_rejection(self):
        e,proof=self.start_chat()
        out={"in_reply_to":proof["id"],"outcome":"unavailable","fixture_verified":True}
        with self.assertRaises(Refused):
            self.s.mentor_outcome(e["event_id"],out,fixture_verified)
        out["transport_evidence"]="Work quota (synthetic)"
        self.assertEqual(self.s.mentor_outcome(e["event_id"],out,fixture_verified),"unavailable")
        self.assertEqual(self.s.info(e["event_id"])["mentor_outcome"],"unavailable")

    def test_social_result_requires_distinct_core_receipt(self):
        e,proof=self.start_chat()
        out={"in_reply_to":proof["id"],"outcome":"reply","reply_sha":"a"*64,"fixture_verified":True}
        self.s.mentor_outcome(e["event_id"],out,fixture_verified)
        sha=self.s.info(e["event_id"])["mentor_reply_sha"]
        received={"event_id":e["event_id"],"outcome_sha":sha,
                  "core_channel":"skin_social_contact","fixture_verified":True}
        with self.assertRaises(Refused):
            self.s.acknowledge_social(e["event_id"],{**received,"core_channel":"kp_change"},fixture_verified)
        self.assertEqual(self.s.acknowledge_social(e["event_id"],received,fixture_verified),"acknowledged")
        self.assertEqual(self.s.acknowledge_social(e["event_id"],received,fixture_verified),"already_acknowledged")
        self.assertEqual(self.s.touch(self.e(2,"chat"),fixture_verified)["type"],"social_contact_attempt")

    def test_reboot_persists_action_consequences(self):
        a=self.s.touch(self.e(1,"light"),fixture_verified)
        self.s.close()
        self.s=AffordanceSkin(self.p)
        self.assertEqual(self.s.lamp(),1)
        self.assertEqual(self.s.touch(self.e(1,"light"),fixture_verified),a)

    def test_disabled_affordance_rejected(self):
        self.s.close()
        self.s=AffordanceSkin(self.p,enabled=("light","sound"))
        with self.assertRaises(Refused):
            self.s.touch(self.e(1,"chat"),fixture_verified)

    def test_core_does_not_have_to_name_button(self):
        action=self.e(1,"light")
        self.assertNotIn("button",action)
        self.assertNotIn("light",str(action))
        effect=self.s.touch(action,fixture_verified)
        self.assertEqual(effect["state"],1)

    def test_core_cannot_forge_button_label(self):
        forged={**self.e(1,"light"),"button":"chat"}
        with self.assertRaises(Refused):
            self.s.touch(forged,fixture_verified)
        self.assertEqual(self.s.lamp(),0)

    def test_reach_outside_contact_region_does_nothing(self):
        out={**self.e(1,"light"),"motor":{"x":-10,"y":0.5}}
        with self.assertRaises(Refused):
            self.s.touch(out,fixture_verified)
        self.assertEqual(self.s.lamp(),0)
        self.assertEqual(self.s.db.execute("SELECT count(*) FROM touches").fetchone()[0],0)

    def test_nonfinite_coordinates_rejected(self):
        for x in (float("nan"),float("inf"),-float("inf"),True):
            with self.subTest(x=str(x)),self.assertRaises(Refused):
                self.s.touch({**self.e(1,"light"),"motor":{"x":x,"y":0.5}},fixture_verified)

    def test_unknown_action_rejected_no_side_effect(self):
        with self.assertRaises(Refused):
            self.s.touch(self.e(1,"make_new_chat"),fixture_verified)
        self.assertEqual(self.s.db.execute("SELECT count(*) FROM touches").fetchone()[0],0)


if __name__=="__main__":
    unittest.main()
