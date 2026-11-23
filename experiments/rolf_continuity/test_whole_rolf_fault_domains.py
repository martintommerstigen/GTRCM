"""Cold, inert regression tests of whole-Rolf fault-domain assumptions."""
import copy
import unittest
from whole_rolf_fault_domains import (
    EVIDENCE, PORTFOLIO, CAPABILITIES, SCENARIOS,
    validate, assess, build,
)

class WholeRolfFaultTests(unittest.TestCase):
    def test_covers_all_nine_domains_without_assigning_owners(self):
        self.assertEqual(set(PORTFOLIO), {"R-%02d" % n for n in range(1,10)})

    def test_no_autonomous_peer_handoff_without_operator_and_authorization(self):
        x=build()
        self.assertEqual(x["results"]["baseline_snapshot"]["verified_autonomous_peer_handoff"]["status"],"BLOCKED")
        self.assertFalse(x["unattended_chatgpt_continuation_proven"])

    def test_greg_offline_removes_local_originals(self):
        x=build()
        self.assertIn("local_original_source_recheck",
                      x["demonstrated_capabilities_lost_by_scenario"]["greg_offline"])

    def test_greg_offline_keeps_external_code_test(self):
        x=build()
        self.assertEqual(x["results"]["greg_offline"]["off_greg_code_regression"]["status"],
                         "HISTORICALLY_DEMONSTRATED_ONLY")

    def test_github_and_actions_are_one_failure_domain(self):
        x=build()["results"]["github_platform_offline"]
        self.assertEqual(x["off_greg_code_regression"]["status"],"BLOCKED")
        self.assertEqual(x["shared_task_board"]["status"],"BLOCKED")

    def test_github_offline_keeps_greg_originals(self):
        x=build()["results"]["github_platform_offline"]
        self.assertEqual(x["local_original_source_recheck"]["status"],
                         "HISTORICALLY_DEMONSTRATED_ONLY")

    def test_chatgpt_offline_does_not_erase_code_tests(self):
        x=build()["results"]["chatgpt_platform_offline"]
        self.assertEqual(x["off_greg_code_regression"]["status"],
                         "HISTORICALLY_DEMONSTRATED_ONLY")
        self.assertEqual(x["read_existing_chat_sources"]["status"],"BLOCKED")

    def test_mac_unverified_is_not_a_proven_backup(self):
        self.assertEqual(assess("off_greg_full_source_restore")["status"],"UNVERIFIED")

    def test_mac_has_a_limited_verified_sanitized_snapshot(self):
        self.assertEqual(assess("mac_sanitized_knowledge_snapshot")["status"],
                         "HISTORICALLY_DEMONSTRATED_ONLY")

    def test_sanitized_mac_backup_is_not_a_full_original_restore(self):
        self.assertEqual(assess("off_greg_full_source_restore")["status"],"UNVERIFIED")

    def test_mac_copy_survives_logical_greg_plus_github_loss(self):
        x=build()["results"]["greg_and_github_offline"]
        self.assertEqual(x["mac_sanitized_knowledge_snapshot"]["status"],
                         "HISTORICALLY_DEMONSTRATED_ONLY")

    def test_mac_unavailable_removes_limited_snapshot(self):
        x=build()["results"]["mac_offline"]
        self.assertEqual(x["mac_sanitized_knowledge_snapshot"]["status"],"BLOCKED")

    def test_gpu_unavailable_even_if_host_online(self):
        self.assertEqual(assess("local_gpu_compute_verified")["status"],"BLOCKED")

    def test_sensor_unknown_is_not_measured(self):
        self.assertEqual(assess("planetary_live_sensor_verified")["status"],"UNVERIFIED")

    def test_operator_unknown_still_cannot_override_active_hold(self):
        a=copy.deepcopy(EVIDENCE)
        a["accepted_operator"]=(None,"uncertain")
        a["accepted_op2"]=(None,"uncertain")
        self.assertEqual(assess("verified_autonomous_peer_handoff",a)["status"],"BLOCKED")

    def test_invalid_evidence_type_rejected(self):
        a=copy.deepcopy(EVIDENCE)
        a["github"]=("yes","not accepted")
        with self.assertRaisesRegex(ValueError,"invalid"):
            validate(a)

    def test_compound_greg_github_outage(self):
        x=build()["results"]["greg_and_github_offline"]
        self.assertEqual(x["local_original_source_recheck"]["status"],"BLOCKED")
        self.assertEqual(x["off_greg_code_regression"]["status"],"BLOCKED")

    def test_never_claims_peer_message_or_collective_will(self):
        x=build()
        self.assertFalse(x["message_sent"])
        self.assertFalse(x["one_collective_will_or_consciousness_proven"])
        for rows in x["results"].values():
            self.assertTrue(all(not v["new_peer_message_sent"] for v in rows.values()))

if __name__=="__main__":
    unittest.main()
