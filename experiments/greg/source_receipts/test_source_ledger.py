import unittest,json
from source_ledger import SourceLedger
class Test(unittest.TestCase):
    def test_initial_unknown(self):
        self.assertEqual(SourceLedger(1,'a').frame(0,20).state,'unknown')
    def test_zero_and_held(self):
        q=SourceLedger(1,'a');q.ingest('a',10,12,[0]);f=q.frame(0,20)
        self.assertEqual((f.state,f.context,len(f.receipts)),('fresh',(0.,),1))
        self.assertEqual(q.ingest('a',10,21,[0]),'duplicate')
        self.assertEqual(q.frame(20,40).state,'held')
    def test_delayed_and_no_time_travel(self):
        q=SourceLedger(1,'a');q.ingest('a',5,55,[7])
        self.assertIsNone(q.frame(0,20).context);self.assertIsNone(q.frame(20,40).context)
        f=q.frame(40,60);self.assertEqual(f.state,'delayed');self.assertEqual(len(f.receipts),1);self.assertEqual(len(f.synchronous),0)
    def test_old_and_new_same_numeric_value(self):
        q=SourceLedger(1,'a')
        q.ingest('a',1,2,[3]);q.ingest('a',3,4,[3]);f=q.frame(0,20)
        self.assertEqual(len(f.receipts),2)
    def test_conflict(self):
        q=SourceLedger(1,'a');q.ingest('a',1,2,[3]);self.assertEqual(q.ingest('a',1,3,[4]),'conflict')
        f=q.frame(0,20);self.assertTrue(f.degraded);self.assertFalse(f.receipts)
    def test_regression(self):
        q=SourceLedger(1,'a');q.ingest('a',10,12,[3]);self.assertEqual(q.ingest('a',9,13,[4]),'regression')
        self.assertTrue(q.frame(0,20).degraded)
    def test_epoch(self):
        q=SourceLedger(1,'a');self.assertEqual(q.ingest('b',2,3,[3]),'epoch_unknown')
        self.assertTrue(q.frame(0,20).degraded)
    def test_invalid(self):
        q=SourceLedger(1,'a');self.assertEqual(q.ingest('a',2,3,[float('nan')]),'unknown')
        self.assertEqual(q.frame(0,20).state,'unknown')
    def test_overflow(self):
        q=SourceLedger(1,'a',capacity=2)
        for i in range(1,4):q.ingest('a',i,i+1,[i])
        f=q.frame(0,20);self.assertTrue(f.degraded);self.assertEqual(q.dropped,1);self.assertEqual(len(f.receipts),2)
    def test_same_file_distinct_sources(self):
        cpu=SourceLedger(2,'cpu');gpu=SourceLedger(3,'gpu')
        cpu.ingest('cpu',20,21,[1,2]);gpu.ingest('gpu',5,21,[3,4,5])
        self.assertEqual(cpu.frame(10,30).state,'fresh');self.assertEqual(gpu.frame(10,30).state,'delayed')
        cpu.ingest('cpu',35,36,[1,2]);self.assertEqual(gpu.ingest('gpu',5,36,[3,4,5]),'duplicate')
        self.assertEqual(cpu.frame(30,50).state,'fresh');self.assertEqual(gpu.frame(30,50).state,'held')
    def test_restore(self):
        q=SourceLedger(1,'a');q.ingest('a',10,12,[1]);q.frame(0,20);q.ingest('a',21,42,[4])
        b=SourceLedger.restore(json.loads(json.dumps(q.state())))
        for l,r in ((20,40),(40,60),(60,80)):
            self.assertEqual(q.frame(l,r),b.frame(l,r))
        self.assertEqual(q.state(),b.state())
    def test_gap(self):
        q=SourceLedger(1,'a');q.ingest('a',10,12,[1]);q.frame(0,20);q.ingest('a',21,42,[4])
        b=SourceLedger.restore(q.state());self.assertEqual(b.unknown_gap(),1)
        self.assertEqual(b.ingest('a',21,45,[4]),'duplicate');self.assertEqual(b.frame(40,60).state,'unknown')
    def test_frame_retroactive(self):
        q=SourceLedger(1,'a');q.frame(0,20)
        with self.assertRaises(ValueError):q.ingest('a',5,20,[1])

    def test_conflict_persists_until_fresh(self):
        q=SourceLedger(1,'a');q.ingest('a',1,2,[3]);q.frame(0,20)
        q.ingest('a',1,21,[4])
        self.assertEqual(q.frame(20,40).state,'unknown')
        self.assertEqual(q.frame(40,60).state,'unknown')
        q.ingest('a',61,62,[5]);self.assertEqual(q.frame(60,80).state,'fresh')
    def test_unobserved_frame_gap(self):
        q=SourceLedger(1,'a');q.ingest('a',1,2,[3]);q.frame(0,20)
        q.ingest('a',25,26,[4])
        f=q.frame(40,60);self.assertEqual(f.state,'unknown');self.assertEqual(len(f.receipts),0);self.assertEqual(q.dropped,1)
    def test_fault_order(self):
        q=SourceLedger(1,'a');q.ingest('a',1,2,[3]);q.ingest('a',1,3,[4]);q.ingest('a',4,5,[7])
        self.assertTrue(q.frame(0,20).degraded)
        self.assertEqual(q.frame(20,40).state,'held')

if __name__=='__main__':unittest.main(verbosity=2)
