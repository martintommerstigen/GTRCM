# Read-only original adapter excerpt — 2026-11-25

**Source:** local Greg `/home/olliver/.local/share/baton-peer-mcp-20261116/waker.py` at inspection. Original file SHA-256 `365389aa56c2cf819a4cd8f4fb1cb69d293da65365ac2410b6896257b395aa93`, 53,284 bytes, 911 physical lines. Below is an **unmodified excerpt** from original lines 517–609, not a runnable module and not a production change. No live DB, credentials, private conversation content, session cookies or token material are included.

## Finding for independent review

1. In `deliver_one()`, line 558 writes `attempted` **before** the atomic draft composition (line 568), before the staged draft inspection (lines 571–576), and before any click (line 592).
2. A draft mismatch at line 576 explicitly says `no click`, yet the broad `except` at line 605–607 transitions this whole interval to `uncertain`. The old Vende claim's description exactly matches this error, but the text alone cannot establish a trustworthy absence of any separate/late effect producer.
3. `_active_pause_for_claim()` also turns an `attempted` state into permanent `uncertain` even when the stage is known to be pre-click, rather than recording a distinct pre-dispatch staging state. Historical claiming semantics are conservative, but the scope creates operational deadlocks.
4. A safe update cannot simply mark all pre-click failures as `cancelled`: Fyrs isolated external-interleaving witness shows that an untracked browser effect may occur while the DB-side proof is still fresh. The adapter and *all* effect producers need a genuinely shared, fenced execution boundary; otherwise hold.
5. This excerpt **is not authority** to clear a live claim, bypass an existing gate or resend Lysning's original message. A future fix needs an isolated adapter-level test that distinguishes draft-only, dispatch begun, external unknown, crash and concurrent writers.

## Verbatim local excerpt (original source lines 517–609)

```python
def _active_pause_for_claim(f, marker, generation, dst, stage):
 """Stop an already-claimed send without lying about write-ahead uncertainty.

 Before a durable attempt a cancellation is safe. After marking attempted,
 the effect result is conservatively UNKNOWN, so the recipient stays fenced.
 This does not grant any delivery permission or clear the global hold.
 """
 if not PAUSE.exists():return None
 if stage=='claimed':
  f.advance(marker,generation,dst,'cancelled','Global hold activated before write-ahead attempt; no UI effect')
  return {'status':'blocked_global_pause_before_attempt_no_effect','target':dst.chat,'no_retry':True}
 if stage=='attempted':
  f.advance(marker,generation,dst,'uncertain','Global hold activated after write-ahead attempt; keep recipient fenced; no retry')
  return {'status':'blocked_global_pause_after_attempt_uncertain','target':dst.chat,'no_retry':True}
 raise ValueError('invalid pause-check stage')


async def deliver_one(target_lane,link):
 # Global research safety hold overrides every local delivery authorization.
 if PAUSE.exists():
  return {'status':'blocked_global_pause_no_effect','target':target_lane,'no_retry':True}
 src,dst,kind,marker,text=load_authored(link,target_lane)
 p=find_page(dst)
 f=Floor(DB)
 async with websockets.connect(p['webSocketDebuggerUrl'],max_size=50_000_000) as ws:
  before=await snapshot(ws,1)
  verdict=inspect_idle(dst,before,p['url'])
  if verdict!='available':return {'status':'blocked_no_effect','reason':verdict,'target':dst.chat}
  if any(marker in m['text'] for m in before['messages']):
   return {'status':'blocked_already_visible','target':dst.chat,'no_replay':True}
  result=f.claim(marker,src,dst,kind,before,p['url'])
  if result['status']!='claimed':return result
  g=result['generation']
  # Validate again before marking durable attempt; any intervening activity
  # denies the effect without changing what the recipient is doing.
  s=await snapshot(ws,3)
  if s['messages'][-1].get('key')!=before['messages'][-1].get('key'):
   f.advance(marker,g,dst,'cancelled','Pre-click recipient changed; no UI effect')
   return {'status':'blocked_target_changed_no_effect','message_id':marker}
  paused=_active_pause_for_claim(f,marker,g,dst,'claimed')
  if paused:return paused
  try:f.advance(marker,g,dst,'attempted','Write-ahead attempt before chat composer touch',s,p['url'])
  except ValueError as e:
   f.advance(marker,g,dst,'cancelled','Pre-click source-bound validation denied; no UI effect')
   return {'status':'blocked_preclick_no_effect','reason':str(e),'message_id':marker}
  # All subsequent failures are UNKNOWN, never retried automatically.
  paused=_active_pause_for_claim(f,marker,g,dst,'attempted')
  if paused:return paused
  try:
   # Synchronous bound destination+editor check and insert are one CDP
   # evaluation, not a separate Input.insertText command after preflight.
   atomic=await eval_js(ws,6,atomic_compose_js(dst.url,dst.chat,before['messages'][-1]['key'],text))
   if not atomic.get('ok'):
    raise RuntimeError('atomic destination-bound draft denied: '+str(atomic))
   staged=await snapshot(ws,8)
   if (staged['url']!=dst.url or staged.get('busy') or not staged.get('source_bound')
       or staged.get('visible_chat_composers')!=1 or
       ' '.join(staged['draft'].split())!=' '.join(text.split()) or
       staged['messages'][-1].get('key')!=before['messages'][-1].get('key')):
    raise RuntimeError('source-bound draft or last message changed; no click')
   paused=_active_pause_for_claim(f,marker,g,dst,'attempted')
   if paused:return paused
   JS_CLICK="""(()=>{const EXPECTED=%s;const TARGET=%s;const CID=%s;const LAST=%s;
   const vis=e=>e.getBoundingClientRect().width>0&&e.getBoundingClientRect().height>0;
   const ids=[...new Set([...document.querySelectorAll('[data-chatgpt-selection-conversation-id]')].map(x=>x.getAttribute('data-chatgpt-selection-conversation-id')).filter(Boolean))];
   const edits=[...document.querySelectorAll('[contenteditable=true][data-composer-markdown]')].filter(vis);
   const stopped=[...document.querySelectorAll('button')].some(b=>b.getAttribute('data-testid')==='stop-button'||['Stopp','Stop','Stop generating'].includes(b.getAttribute('aria-label')));
   const content=[...document.querySelectorAll('[data-chatgpt-search-unit-key]')].filter(e=>/:(user|assistant)$/.test(e.getAttribute('data-chatgpt-search-unit-key')||'')&&e.innerText.trim());
   const last=content.at(-1);const lastKey=(last?.getAttribute('data-chatgpt-search-message-ids')||'').trim().split(/\\s+/)[0]||last?.getAttribute('data-chatgpt-search-unit-key');
   if(stopped||!last||!last.getAttribute('data-chatgpt-search-unit-key').endsWith(':assistant')||lastKey!==LAST)return{ok:false,reason:'recipient-generation-or-last-message-changed'};
   if(location.href!==TARGET||ids.length!==1||ids[0]!==CID||edits.length!==1||edits[0].innerText.replace(/\\s+/g,' ').trim()!==EXPECTED.replace(/\\s+/g,' ').trim())return{ok:false,reason:'identity-or-text-changed'};
   const form=edits[0].closest('form');if(!form||!form.hasAttribute('data-chatgpt-composer'))return{ok:false,reason:'form'};
   const buttons=[...form.querySelectorAll('button')].filter(x=>vis(x)&&!x.disabled&&x.getAttribute('aria-disabled')!=='true'&&(/^(Send|Send message|Send melding)$/.test(x.getAttribute('aria-label')||'')||/^(send-button|composer-send-button)$/.test(x.getAttribute('data-testid')||'')||x.id==='composer-submit-button'));
   if(buttons.length!==1)return{ok:false,reason:'not-one-send-button'};
   buttons[0].click();return{ok:true,reason:'one-click-only'};})()"""%(json.dumps(text,ensure_ascii=False),json.dumps(dst.url),json.dumps(dst.chat),json.dumps(before['messages'][-1]['key']))
   clicked=await eval_js(ws,10,JS_CLICK)
   if not clicked.get('ok'):raise RuntimeError('no confirmed click: '+str(clicked)[:110])
   for i in range(24):
    await asyncio.sleep(.9)
    check=await snapshot(ws,20+i*2)
    if check['url']!=dst.url or not check.get('source_bound'):
     raise RuntimeError('target changed during receipt check')
    found=[m for m in check['messages'] if m['role']=='user' and marker in m['text']]
    if found:
     f.advance(marker,g,dst,'visible','Visible user message ID '+found[-1]['key'])
     return {'status':'visible','message_id':marker,'user_message_key':found[-1]['key'],
             'target':dst.chat,'project':dst.scope,'source_author_claim':src.chat}
   raise RuntimeError('message not independently visible after one click')
  except Exception as error:
   f.advance(marker,g,dst,'uncertain',('Unknown delivery; no retry: '+type(error).__name__+' '+str(error))[:900])
   return {'status':'uncertain_no_retry','message_id':marker,'reason':str(error)[:220]}
```
