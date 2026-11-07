#!/usr/bin/env python3
"""All fixtures synthetic; do not assert a real mentor answered."""
import hashlib
import json
import sqlite3
import tempfile
import unittest
from pathlib import Path
from mentor_contact_protocol import (
    read_outlet_signal, create_request, prepare_mentor_draft, extract_mentor_notice,
    verified_mentor_answer, create_martin_notice, NOTICE_BEGIN, NOTICE_END
)
from rolf_mailbox import Store, digest, encode

MENTOR="https://chatgpt.com/c/6aee69e6-21ec-83eb-8b0e-ab43497695b0"

class MentorProtocolTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory()
        self.root=Path(self.tmp.name)
        raw=json.dumps({"core_inquiry_active":True,"r72_probe_type":"FIRST",
                        "policy_version":7,"core_inquiry_opened_cycle":1})
        self.signal={"id":"GREG-TEST-001","origin":"RustWorld:test_fixture",
                     "raw":raw,"sha":hashlib.sha256(raw.encode()).hexdigest(),
                     "status":"pending"}
        self.request=create_request(self.signal,mentor_url=MENTOR,mentor_title="Vev")
        self.request["output"]=str(self.root/"browser-test"/"mentor_reply.json")

    def tearDown(self):self.tmp.cleanup()

    def fake_outlet(self, raw=None, sha=None, origin=None):
        path=self.root/"outlet.sqlite3"
        cn=sqlite3.connect(path)
        cn.execute("CREATE TABLE signals(id TEXT,origin TEXT,raw TEXT,sha TEXT,status TEXT,created REAL)")
        cn.execute("INSERT INTO signals VALUES(?,?,?,?,?,?)",
                   (self.signal["id"],origin or self.signal["origin"],
                    raw or self.signal["raw"],sha or self.signal["sha"],"pending",1))
        cn.commit();cn.close()
        return path

    def verified_store(self, answer):
        prepare_mentor_draft(self.request,root=self.root)
        s=Store(self.root)
        receipt={"verified":True,"id":self.request["id"],"url":MENTOR,"ui_message_key":"test-ui-user-1"}
        reply={"text":answer,"sha256":digest(answer),"source_url":MENTOR,"ui_message_key":"test-ui-assistant-2"}
        s.set(self.request["id"],"reply_available",receipt=encode(receipt),reply=encode(reply))
        s.close()

    def test_real_core_payload_format(self):
        o=read_outlet_signal(self.fake_outlet())
        self.assertEqual(o["id"],self.signal["id"])
        self.assertIn("FIRST",o["raw"])

    def test_tampered_raw_rejected(self):
        with self.assertRaisesRegex(ValueError,"hash"):
            read_outlet_signal(self.fake_outlet(raw="{}"))

    def test_not_core_origin_rejected(self):
        with self.assertRaisesRegex(ValueError,"originated"):
            read_outlet_signal(self.fake_outlet(origin="MANUAL:unsupported"),self.signal["id"])

    def test_no_fabricated_core_signal(self):
        with self.assertRaisesRegex(ValueError,"no selected"):
            read_outlet_signal(self.fake_outlet(),signal_id="missing")

    def test_request_marks_skin_as_author_not_core(self):
        self.assertIn("[Avsender: 📬 Greg-Skin",self.request["message"])
        self.assertIn(self.signal["raw"],self.request["message"])
        self.assertIn(self.signal["sha"],self.request["message"])
        self.assertNotIn("Greg har skrevet den norske forklaringen",self.request["message"])

    def test_draft_does_not_send(self):
        self.assertEqual(prepare_mentor_draft(self.request,root=self.root),"draft")
        self.assertEqual(prepare_mentor_draft(self.request,root=self.root),"draft")
        s=Store(self.root)
        self.assertEqual(s.get(self.request["id"])["status"],"draft")
        self.assertIsNone(s.get(self.request["id"])["receipt"])
        s.close()

    def test_no_notice_before_actual_reply(self):
        prepare_mentor_draft(self.request,root=self.root)
        with self.assertRaisesRegex(ValueError,"not verified"):
            verified_mentor_answer(self.request,root=self.root)

    def test_mentor_can_refuse_notice(self):
        for text in ("Jeg forstår ikke dette.",f"{NOTICE_BEGIN}kort{NOTICE_END}",
                     f"{NOTICE_BEGIN}svar{NOTICE_END}{NOTICE_BEGIN}annet{NOTICE_END}"):
            with self.subTest(text=text),self.assertRaises(ValueError):
                extract_mentor_notice(text)

    def test_verified_notice_and_provenance(self):
        answer=f"Slik vil jeg veilede.\n{NOTICE_BEGIN}\nJeg mottok FIRST. Jeg vet ikke ennå hva Core vil videre.\n{NOTICE_END}"
        self.verified_store(answer)
        excerpt,sha=verified_mentor_answer(self.request,root=self.root)
        notice=create_martin_notice(self.request,excerpt,sha)
        self.assertEqual(notice["url"],"https://chatgpt.com/c/6aec4b1c-bfbc-83ed-a965-b577901ec727")
        self.assertIn("🍪 Martin",notice["message"])
        self.assertIn("Vevs egne ord",notice["message"])
        self.assertIn("Jeg mottok FIRST",notice["message"])
        self.assertIn(sha,notice["message"])
        self.assertIn(self.request["id"],notice["message"])

    def test_unverified_receipt_rejected(self):
        self.verified_store(f"{NOTICE_BEGIN}\nDette er en lang nok prøvemelding.\n{NOTICE_END}")
        s=Store(self.root);r=json.loads(s.get(self.request["id"])["receipt"])
        r["verified"]=False
        s.set(self.request["id"],"reply_available",receipt=encode(r))
        s.close()
        with self.assertRaisesRegex(ValueError,"send receipt"):
            verified_mentor_answer(self.request,root=self.root)

    def test_wrong_reply_origin_rejected(self):
        self.verified_store(f"{NOTICE_BEGIN}\nDette er en lang nok prøvemelding.\n{NOTICE_END}")
        s=Store(self.root);r=json.loads(s.get(self.request["id"])["reply"])
        r["source_url"]="https://chatgpt.com/c/not-the-mentor"
        s.set(self.request["id"],"reply_available",reply=encode(r));s.close()
        with self.assertRaisesRegex(ValueError,"source-bound"):
            verified_mentor_answer(self.request,root=self.root)

    def test_unverified_reply_sha_rejected(self):
        self.verified_store(f"{NOTICE_BEGIN}\nDette er en lang nok prøvemelding.\n{NOTICE_END}")
        s=Store(self.root);r=json.loads(s.get(self.request["id"])["reply"])
        r["sha256"]="0"*64
        s.set(self.request["id"],"reply_available",reply=encode(r));s.close()
        with self.assertRaisesRegex(ValueError,"SHA mismatch"):
            verified_mentor_answer(self.request,root=self.root)

if __name__=="__main__":unittest.main()
