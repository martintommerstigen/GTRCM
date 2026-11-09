from pathlib import Path
import hashlib,os
p=Path('browser-test/rolf_mailbox.py')
s=p.read_text()
assert hashlib.sha256(s.encode()).hexdigest()=='14eac8b628c9c827a89ff803fd1d17c543e4c627554eab90ea5343feffcdcb6b','source changed; do not overwrite concurrent work'
needle='    def tick(self):\n'
assert s.count(needle)==1
method='''    def review_pending(self):
        """One bounded, browser-read-only recheck; NEVER author, insert or click.

        Only ambiguous delivery evidence is eligible. The CAS in Store.receipt
        preserves any later close/pause, including concurrent changes.
        """
        eligible = (
            'not present after independent reload; no re-click',
            'uncertain attempt not visible; NEVER automatically re-click',
            'UI contact mismatch or still loading; inspect before re-approval',
            'submission not confirmed after independent reload',
        )
        placeholders = ','.join('?' for _ in eligible)
        row = self.s.db.execute(f"""SELECT j.* FROM jobs j
            WHERE j.status='needs_review' AND j.receipt IS NULL
              AND j.reason IN ({placeholders}) AND j.next_at<=?
              AND (SELECT count(*) FROM events e WHERE e.id=j.id
                   AND e.event='read_only_review_probe') < 3
            ORDER BY j.updated,j.created LIMIT 1""",
            (*eligible, self.s.clock())).fetchone()
        if row is None:
            return {'event': 'review_idle'}
        r = dict(row); mid = r['id']; p = json.loads(r['payload'])
        outcome = 'not_observed'
        try:
            snapshot = self.a.open(p['url'], p['title'])
            if snapshot['url'] != p['url'] or snapshot['title'] != p['title'] or not snapshot.get('schema_ok'):
                raise Review('source context mismatch')
            found = find_message(snapshot, p)
            if found:
                independent = self.a.confirm(p['url'], p['title'])
                if independent['url'] != p['url'] or independent['title'] != p['title'] or not independent.get('schema_ok'):
                    raise Review('independent source context mismatch')
                confirmed = find_message(independent, p)
                if confirmed:
                    self.s.receipt(mid, confirmed[1])
                    outcome = 'recovered_exact_visible'
                    return {'event': outcome, 'id': mid, 'clicked': False}
            return {'event': outcome, 'id': mid, 'clicked': False}
        except (Blocked, Review) as e:
            outcome = 'blocked_or_ambiguous:' + type(e).__name__
            return {'event': outcome, 'id': mid, 'clicked': False}
        except Exception as e:
            outcome = 'adapter_error:' + type(e).__name__
            return {'event': outcome, 'id': mid, 'clicked': False}
        finally:
            # Rechecks cannot change the job status unless exact independent
            # evidence committed through the receipt compare-and-set.
            with self.s.db:
                self.s.event(mid, 'read_only_review_probe', {'outcome': outcome})
                self.s.db.execute("UPDATE jobs SET next_at=? WHERE id=? AND status='needs_review'",
                                  (self.s.clock()+1800, mid))

'''
s=s.replace(needle,method+needle)
needle="    c = sub.add_parser('reconcile'); c.add_argument('id')\n"
assert s.count(needle)==1
s=s.replace(needle,needle+"    sub.add_parser('review-pending')\n")
needle="        elif args.command == 'reconcile':\n"
assert s.count(needle)==1
s=s.replace(needle,"""        elif args.command == 'review-pending':
            with exclusive(s.base / 'worker.lock'):
                with exclusive(s.root / 'browser-test' / 'rolf_chat_shared.lock'):
                    print(encode(Engine(s, Browser()).review_pending()), flush=True)
"""+needle)
tmp=p.with_suffix('.py.kilderetur-tmp');tmp.write_text(s);os.replace(tmp,p)
print('patched',hashlib.sha256(s.encode()).hexdigest())

[executed on device: Greg (59e04d52-5731-4d40-979f-9ab0df034684)]