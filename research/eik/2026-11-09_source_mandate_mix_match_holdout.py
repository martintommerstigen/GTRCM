"""Independent synthetic test. Never sends a message or modifies production transport."""
import hashlib,json,copy,unittest

def digest(x):
    return hashlib.sha256(json.dumps(x,sort_keys=True,ensure_ascii=False,separators=(',',':')).encode()).hexdigest()

SOURCE_A={'chat':'https://chatgpt.com/c/source-a','key':'reply-A','text_sha256':digest('answer-A'),'parent':'ask-A'}
SOURCE_B={'chat':'https://chatgpt.com/c/source-b','key':'reply-B','text_sha256':digest('answer-B'),'parent':'ask-B'}

def source_ref(source):return digest(source)

# Toy trust anchor: an independent ledger entry, not a self-asserted signature.
# In production this requires a verified source-chat act; it is NOT present today.
TRUSTED_MANDATES={'mA':{'source_ref':source_ref(SOURCE_A),'destination':'https://chatgpt.com/c/recipient','relay':'📬 Rolf-transport','expires':2000},
                  'mB':{'source_ref':source_ref(SOURCE_B),'destination':'https://chatgpt.com/c/other','relay':'📬 Rolf-transport','expires':2000}}

def naive(source,mandate_id,now):
    # Two independent checks without checking they refer to the SAME message.
    return source in (SOURCE_A,SOURCE_B) and mandate_id in TRUSTED_MANDATES and now < TRUSTED_MANDATES[mandate_id]['expires']

def bound(source,mandate_id,destination,relay,now,claimed_ref=None):
    m=TRUSTED_MANDATES.get(mandate_id)
    return bool(m and source in (SOURCE_A,SOURCE_B) and now<m['expires'] and m['source_ref']==source_ref(source) and
                m['destination']==destination and m['relay']==relay and (claimed_ref is None or claimed_ref==source_ref(source)))

class Holdout(unittest.TestCase):
 def test_real_delegation_accepted(self):
    self.assertTrue(bound(SOURCE_A,'mA','https://chatgpt.com/c/recipient','📬 Rolf-transport',1500))
 def test_valid_parts_spliced(self):
    self.assertTrue(naive(SOURCE_B,'mA',1500))
    self.assertFalse(bound(SOURCE_B,'mA','https://chatgpt.com/c/recipient','📬 Rolf-transport',1500))
 def test_wrong_recipient_rejected(self):
    self.assertFalse(bound(SOURCE_A,'mA','https://chatgpt.com/c/other','📬 Rolf-transport',1500))
 def test_expired_mandate_rejected(self):
    self.assertFalse(bound(SOURCE_A,'mA','https://chatgpt.com/c/recipient','📬 Rolf-transport',2001))
 def test_source_swap_with_old_anchor_rejected(self):
    self.assertFalse(bound(SOURCE_B,'mB','https://chatgpt.com/c/other','📬 Rolf-transport',1500,source_ref(SOURCE_A)))
 def test_relay_cannot_claim_source_identity(self):
    self.assertFalse(bound(SOURCE_A,'mA','https://chatgpt.com/c/recipient','🪡 Søm',1500))
 def test_hash_not_authentication(self):
    forged={'chat':'https://chatgpt.com/c/forged','key':'reply-A','text_sha256':digest('answer-A'),'parent':'ask-A'}
    self.assertTrue(source_ref(forged)==digest(forged)) # recomputable unkeyed checksum passes
    self.assertNotEqual(source_ref(forged),source_ref(SOURCE_A))
    self.assertFalse(bound(forged,'mA','https://chatgpt.com/c/recipient','📬 Rolf-transport',1500))

if __name__=='__main__':unittest.main(verbosity=2)
