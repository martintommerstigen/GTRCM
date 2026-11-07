#!/usr/bin/env python3
"""R27 tests on disposable local Core/Skin state, never live messaging."""
from __future__ import annotations

from collections import Counter
import json
import sqlite3
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from r27_core_candidate import (
    CoreCandidate, Refused, confirm_core_action, confirm_core_receipt, SITES
)
from r27_local_bridge import one_cycle, session
from nursery_affordances import AffordanceSkin

LIGHT = "simulated_light_state"
SOUND = "simulated_tone_pulse"


class R27Tests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(prefix="r27_test_")
        self.root = Path(self.tmp.name)
        self.core = self.root / "core.sqlite3"
        self.skin = self.root / "skin.sqlite3"

    def tearDown(self):
        self.tmp.cleanup()

    def test_action_is_core_authored_first(self):
        c = CoreCandidate(self.core)
        try:
            a = c.next_action()
            self.assertTrue(confirm_core_action(self.core, a))
            self.assertEqual(a["motor"], {"x":0.5,"y":0.5})
            self.assertNotIn("button", a)
            self.assertNotIn("simulated_light_state", str(a))
            self.assertFalse(confirm_core_action(self.core, {**a,"sequence":55}))
        finally:
            c.close()

    def test_skin_refuses_unjournalled_candidate(self):
        s = AffordanceSkin(self.skin, enabled=("light","sound"))
        try:
            a = {"event_id":"CORE-R27-FAKE","source":"r27_isolated_core_candidate",
                 "action":"reach","motor":{"x":0.5,"y":0.5},"sequence":1}
            with self.assertRaises(Exception):
                s.touch(a, lambda v: confirm_core_action(self.core,v))
        finally:
            s.close()

    def test_core_refuses_unjournalled_effect(self):
        c = CoreCandidate(self.core)
        try:
            a = c.next_action()
            with self.assertRaises(Refused):
                c.observe(a["event_id"],{"type":LIGHT,"state":1}, self.skin)
        finally:
            c.close()

    def test_local_loop_does_not_contact_anyone(self):
        d = one_cycle(self.core, self.skin)
        self.assertEqual(d["kind"],"local_contact")
        self.assertEqual(d["effect"]["type"],LIGHT)
        self.assertTrue(d["Core_received"])
        self.assertFalse(d["ChatGPT_sent"])
        self.assertFalse(d["device_controlled"])
        c = CoreCandidate(self.core)
        try:
            self.assertFalse(c.pending())
            self.assertEqual(len(c.events()),1)
        finally:
            c.close()

    def test_crash_after_skin_commit_is_idempotently_recovered(self):
        with self.assertRaisesRegex(RuntimeError,"synthetic crash"):
            one_cycle(self.core,self.skin,simulate_crash_before_receipt=True)
        s = AffordanceSkin(self.skin,enabled=("light","sound"))
        try:
            self.assertEqual(s.lamp(),1)
            self.assertIsNone(s.info("CORE-R27-0001")["local_receipt_sha"])
        finally:s.close()
        recovered=one_cycle(self.core,self.skin)
        self.assertTrue(recovered["recovered"])
        self.assertEqual(recovered["effect"]["state"],1)
        s=AffordanceSkin(self.skin,enabled=("light","sound"))
        try:
            self.assertEqual(s.lamp(),1)
            self.assertEqual(s.db.execute("SELECT count(*) FROM touches").fetchone()[0],1)
            self.assertIsNotNone(s.info("CORE-R27-0001")["local_receipt_sha"])
        finally:s.close()

    def test_hard_budget_stops_and_rest_is_not_message(self):
        a=session(self.root/"play",12)
        self.assertEqual(a["Core"]["touch_count"],12)
        self.assertEqual(a["Core"]["status"],"rest")
        self.assertEqual(a["Core"]["samples"],{"0.5":6,"1.5":6})
        later=session(self.root/"play",12)
        self.assertEqual(len(later["cycles"]),1)
        self.assertEqual(later["cycles"][0]["kind"],"rest")
        self.assertFalse(later["chat_armed"])
        self.assertEqual(later["Core"]["touch_count"],12)

    def test_learned_motor_effect_without_skin_labels_in_choice(self):
        session(self.root/"play",12)
        c=CoreCandidate(self.root/"play/candidate_core.sqlite3")
        try:
            self.assertEqual(c.predict(LIGHT)["selected_motor_x"],0.5)
            self.assertEqual(c.predict(SOUND)["selected_motor_x"],1.5)
            self.assertGreater(c.predict(LIGHT)["estimated_p"],0.8)
            self.assertFalse(c.predict(LIGHT)["no_contact_performed"] is False)
        finally:c.close()

    def test_restart_preserves_consequence_dependence(self):
        one_cycle(self.core,self.skin)
        c=CoreCandidate(self.core)
        try:
            self.assertEqual(c.predict(LIGHT)["selected_motor_x"],0.5)
            self.assertEqual(c.inspect()["touch_count"],1)
        finally:c.close()
        one_cycle(self.core,self.skin)
        c=CoreCandidate(self.core)
        try:
            self.assertEqual(c.predict(SOUND)["selected_motor_x"],1.5)
            self.assertEqual(c.inspect()["touch_count"],2)
        finally:c.close()

    def test_reversal_changes_predictions(self):
        original=AffordanceSkin.CONTACT_REGIONS
        for _ in range(4):
            one_cycle(self.core,self.skin)
        c=CoreCandidate(self.core)
        try:
            self.assertEqual(c.predict(LIGHT)["selected_motor_x"],0.5)
        finally:c.close()
        flipped=(("light",1.0,2.0),("sound",0.0,1.0),("chat",2.0,3.0))
        with patch.object(AffordanceSkin,"CONTACT_REGIONS",flipped):
            for _ in range(8):
                one_cycle(self.core,self.skin)
        c=CoreCandidate(self.core)
        try:
            self.assertEqual(c.predict(LIGHT)["selected_motor_x"],1.5)
            self.assertEqual(c.predict(SOUND)["selected_motor_x"],0.5)
        finally:c.close()
        self.assertEqual(AffordanceSkin.CONTACT_REGIONS,original)

    def test_yoked_outcome_control_does_not_identify_contact(self):
        # Matched outcomes but broken coupling: no model-weight trick.
        actions=[0.5]*6+[1.5]*6
        contingent=[LIGHT]*6+[SOUND]*6
        yoked=[LIGHT,SOUND]*3+[LIGHT,SOUND]*3
        self.assertEqual(Counter(contingent),Counter(yoked))
        def select(pairs,target):
            counts={x:Counter() for x in SITES}
            for action,outcome in pairs:counts[action][outcome]+=1
            return max(SITES,key=lambda x:(counts[x][target],-SITES.index(x)))
        a=list(zip(actions,contingent))
        b=list(zip(actions,yoked))
        truth={LIGHT:0.5,SOUND:1.5}
        contingent_correct=sum(select(a,t)==x for t,x in truth.items())
        yoked_correct=sum(select(b,t)==x for t,x in truth.items())
        self.assertEqual(contingent_correct,2)
        self.assertEqual(yoked_correct,1)

    def test_rate_limit_no_background_lifetime(self):
        a=session(self.root/"pilot",4)
        self.assertEqual(a["Core"]["touch_count"],4)
        b=session(self.root/"pilot",8)
        self.assertEqual(b["Core"]["touch_count"],12)
        self.assertEqual(len(list((self.root/"pilot").glob("*.sqlite3"))),2)

    def test_incomplete_contact_cannot_start_second_action(self):
        c=CoreCandidate(self.core)
        try:
            c.next_action()
            with self.assertRaisesRegex(Refused,"awaits"):
                c.next_action()
        finally:c.close()


    def test_play_unavailable_before_learning(self):
        c=CoreCandidate(self.core)
        try:
            self.assertFalse(c.ready_for_play())
            with self.assertRaisesRegex(Refused,"not available"):
                c.next_action(play_target=LIGHT)
        finally:c.close()

    def test_supervised_play_requires_operator_gate(self):
        session(self.root/"play",12)
        with self.assertRaisesRegex(ValueError,"explicitly supervised"):
            session(self.root/"play",1,play_target=LIGHT)
        with self.assertRaisesRegex(ValueError,"one explicitly supervised"):
            session(self.root/"play",2,play_target=LIGHT,human_present=True)
        c=CoreCandidate(self.root/"play/candidate_core.sqlite3")
        try:self.assertEqual(c.inspect()["touch_count"],12)
        finally:c.close()

    def test_supervised_virtual_play_learned_choice_not_premapped(self):
        session(self.root/"play",12)
        lamp=session(self.root/"play",1,play_target=LIGHT,human_present=True)
        one=lamp["cycles"][0]
        self.assertEqual(one["kind"],"local_contact")
        self.assertEqual(one["motor"]["x"],0.5)
        self.assertEqual(one["play_request"],LIGHT)
        self.assertTrue(one["requested_effect_observed"])
        sound=session(self.root/"play",1,play_target=SOUND,human_present=True)
        two=sound["cycles"][0]
        self.assertEqual(two["motor"]["x"],1.5)
        self.assertTrue(two["requested_effect_observed"])
        self.assertFalse(sound["chat_armed"])
        self.assertEqual(sound["Core"]["supervised_play_touches"],2)

    def test_play_budget_limited_even_with_human_flag(self):
        session(self.root/"play",12)
        for target in (LIGHT,SOUND,LIGHT,SOUND):
            r=session(self.root/"play",1,play_target=target,human_present=True)
            self.assertTrue(r["cycles"][0]["requested_effect_observed"])
        c=CoreCandidate(self.root/"play/candidate_core.sqlite3")
        try:
            self.assertEqual(c.inspect()["supervised_play_touches"],4)
            with self.assertRaisesRegex(Refused,"budget exhausted"):
                c.next_action(play_target=LIGHT)
        finally:c.close()
        rest=session(self.root/"play",1)
        self.assertEqual(rest["cycles"][0]["kind"],"rest")

    def test_unfinished_action_cannot_be_laundered_as_play(self):
        session(self.root/"play",12)
        c=CoreCandidate(self.root/"play/candidate_core.sqlite3")
        try:c.next_action(play_target=LIGHT)
        finally:c.close()
        with self.assertRaisesRegex(ValueError,"recover"):
            session(self.root/"play",1,play_target=LIGHT,human_present=True)
        recovery=session(self.root/"play",1)
        self.assertTrue(recovery["cycles"][0]["recovered"])
        self.assertEqual(recovery["Core"]["supervised_play_touches"],1)

    def test_virtual_play_never_allows_chat_button(self):
        session(self.root/"play",12)
        c=CoreCandidate(self.root/"play/candidate_core.sqlite3")
        try:
            with self.assertRaisesRegex(Refused,"bounded safe virtual"):
                c.next_action(play_target="request_existing_mentor")
            self.assertEqual(c.inspect()["touch_count"],12)
        finally:c.close()


    def test_free_play_core_selects_action_not_user_target(self):
        session(self.root/"play",12)
        a=session(self.root/"play",1,play_target="free_play",human_present=True)
        first=a["cycles"][0]
        self.assertEqual(first["motor"]["x"],0.5)
        self.assertEqual(first["play_request"],"free_play")
        self.assertIsNone(first["requested_effect_observed"])
        b=session(self.root/"play",1,play_target="free_play",human_present=True)
        second=b["cycles"][0]
        self.assertEqual(second["motor"]["x"],1.5)
        self.assertNotEqual(first["effect"]["type"],second["effect"]["type"])
        self.assertTrue(first["Core_received"] and second["Core_received"])
        self.assertFalse(b["chat_armed"])

    def test_free_play_disabled_until_observed_differences(self):
        c=CoreCandidate(self.core)
        try:
            with self.assertRaisesRegex(Refused,"not available"):
                c.next_action(play_target="free_play")
        finally:
            c.close()


if __name__ == "__main__":
    unittest.main()
