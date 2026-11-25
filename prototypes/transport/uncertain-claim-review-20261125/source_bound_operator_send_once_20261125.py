#!/usr/bin/env python3
# RESEARCH/OPERATOR-ONLY. Not a general autonomous sender or production effect port.
# Sender is the currently authorized operator; peer authorship is NOT authenticated by this script.
"""One human-invoked, source-bound ChatGPT delivery. No automated retry or scheduling.
Only send one exact user-authorized/peer-authorized message from file; no batch mode.
"""
import argparse, asyncio, hashlib, json, os, pathlib, re, sys, urllib.request
from datetime import datetime, timezone
import websockets

ROOT=pathlib.Path('/home/olliver/.local/state/rolf-recovery')
LOGDIR=ROOT/'relay-attempts'
URL_PATTERN=re.compile(r'^https://chatgpt\.com/g/(g-p-[^/]+)/c/([0-9a-f]{8}-(?:[0-9a-f]{4}-){3}[0-9a-f]{12})$')
def now():return datetime.now(timezone.utc).isoformat()
def save(path,d):
    tmp=path.with_suffix('.tmp')
    tmp.write_text(json.dumps(d,ensure_ascii=False,indent=2))
    tmp.replace(path)
async def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--port',type=int,required=True)
    ap.add_argument('--page',required=True)
    ap.add_argument('--target',required=True)
    ap.add_argument('--marker',required=True)
    ap.add_argument('--message-file',required=True)
    ap.add_argument('--require-high',action='store_true')
    args=ap.parse_args()
    target=URL_PATTERN.fullmatch(args.target)
    if not target:raise RuntimeError('TARGET_NOT_CANONICAL')
    cid=target.group(2)
    if args.require_high and 'barnehagen' not in args.target:raise RuntimeError('HIGH_ONLY_BH')
    if not re.fullmatch(r'[A-Z0-9-]{9,110}',args.marker):raise RuntimeError('BAD_MARKER')
    body=pathlib.Path(args.message_file).read_text()
    if args.marker not in body or not body.strip() or '— Vri' not in body:raise RuntimeError('MESSAGE_NOT_ATTESTED')
    sha=hashlib.sha256(body.encode()).hexdigest()
    LOGDIR.mkdir(parents=True,exist_ok=True)
    log=LOGDIR/(args.marker+'.json')
    if log.exists():raise RuntimeError('EXISTING_CLAIM_NO_REPLAY')
    with log.open('x') as f:
        state={'marker':args.marker,'target':args.target,'sha256':sha,'created_utc':now(),'status':'preflight','port':args.port,'page':args.page}
        f.write(json.dumps(state,ensure_ascii=False,indent=2))
    def step(status,**other):
        state.update({'status':status,'updated_utc':now(),**other})
        save(log,state)
        print('STATUS',status,str(other)[:480],flush=True)
    try:
        pages=[p for p in json.load(urllib.request.urlopen(f'http://127.0.0.1:{args.port}/json/list',timeout=4)) if p.get('id')==args.page and p.get('type')=='page']
        if len(pages)!=1:raise RuntimeError('PAGE_ID_NOT_UNIQUE')
        async with websockets.connect(pages[0]['webSocketDebuggerUrl'],open_timeout=5,max_size=3*1024*1024) as w:
            seq=0
            async def call(method,params):
                nonlocal seq
                seq+=1
                await w.send(json.dumps({'id':seq,'method':method,'params':params},ensure_ascii=False))
                while 1:
                    v=json.loads(await asyncio.wait_for(w.recv(),timeout=12))
                    if v.get('id')==seq:
                        if 'error' in v:raise RuntimeError(method+': '+str(v['error']))
                        return v['result']
            async def val(js):
                r=await call('Runtime.evaluate',{'expression':js,'returnByValue':True})
                if 'exceptionDetails' in r:raise RuntimeError('JS_EXCEPTION')
                return r.get('result',{}).get('value')
            pre='''(()=>{const ed=[...document.querySelectorAll('[contenteditable=true][data-composer-markdown]')].filter(x=>x.getBoundingClientRect().width>0);return{url:location.href,ed:ed.length,empty:ed.length===1&&!ed[0].innerText.trim(),busy:!!document.querySelector('button[aria-label=Stop],button[aria-label=Stopp]')}})()'''
            src=await val(pre)
            if not(src and src.get('ed')==1 and src.get('empty') and not src.get('busy') and (src['url'].startswith('https://chatgpt.com/g/g-p-'))):
                raise RuntimeError('SOURCE_BUSY_OR_DRAFT '+str(src)[:250])
            step('navigating',source=src['url'])
            await call('Page.navigate',{'url':args.target})
            status='''(()=>{const ed=[...document.querySelectorAll('[contenteditable=true][data-composer-markdown]')].filter(x=>x.getBoundingClientRect().width>0),ms=[...document.querySelectorAll('[data-chatgpt-search-unit-key]')].filter(x=>/:(user|assistant)$/.test(x.getAttribute('data-chatgpt-search-unit-key')||''));return{url:location.href,ids:[...new Set([...document.querySelectorAll('[data-chatgpt-selection-conversation-id]')].map(x=>x.getAttribute('data-chatgpt-selection-conversation-id')).filter(Boolean))],editor:ed.length,empty:ed.length===1&&!ed[0].innerText.trim(),busy:!!document.querySelector('button[aria-label=Stop],button[aria-label=Stopp]'),role:(ms.at(-1)?.getAttribute('data-chatgpt-search-unit-key')||'').split(':').at(-1),model:[...document.querySelectorAll('button[aria-label="Select ChatGPT model"]')].filter(x=>x.getBoundingClientRect().width>0).map(x=>x.innerText.trim()),markers:ms.filter(x=>x.innerText.includes(%s)).length}})()'''%json.dumps(args.marker)
            statecheck=None
            for attempt in range(36):
                statecheck=await val(status)
                if statecheck and statecheck['url']==args.target and statecheck['ids']==[cid] and statecheck['editor']==1:break
                await asyncio.sleep(.35)
            if not statecheck or statecheck.get('url')!=args.target or statecheck.get('ids')!=[cid]:
                raise RuntimeError('TARGET_SOURCE_BINDING_UNVERIFIED '+str(statecheck)[:450])
            if statecheck['busy'] or not statecheck['empty'] or statecheck['role']!='assistant':
                raise RuntimeError('TARGET_NOT_READY '+str(statecheck)[:390])
            if statecheck['markers']!=0:raise RuntimeError('MARKER_ALREADY_VISIBLE')
            if args.require_high and statecheck['model']!=['High']:
                raise RuntimeError('TARGET_NOT_HIGH '+str(statecheck['model']))
            step('bound',bound_id=cid,model=statecheck['model'])
            focus='''(()=>{const e=[...document.querySelectorAll('[contenteditable=true][data-composer-markdown]')].filter(x=>x.getBoundingClientRect().width>0);if(e.length!==1||e[0].innerText.trim())return false;e[0].focus();return document.activeElement===e[0]})()'''
            if not await val(focus):raise RuntimeError('FOCUS_FAILED')
            await call('Input.insertText',{'text':body})
            draft='''(()=>{const e=[...document.querySelectorAll('[contenteditable=true][data-composer-markdown]')].filter(x=>x.getBoundingClientRect().width>0)[0];const btn=[...e?.closest('form')?.querySelectorAll('button[type=submit][aria-label=Send]')||[]].filter(x=>x.getBoundingClientRect().width>0&&!x.disabled);const r=btn[0]?.getBoundingClientRect();return{url:location.href,ids:[...new Set([...document.querySelectorAll('[data-chatgpt-selection-conversation-id]')].map(x=>x.getAttribute('data-chatgpt-selection-conversation-id')).filter(Boolean))],body:e?.innerText||'',model:[...document.querySelectorAll('button[aria-label="Select ChatGPT model"]')].filter(x=>x.getBoundingClientRect().width>0).map(x=>x.innerText.trim()),n:btn.length,coords:r?{x:r.x+r.width/2,y:r.y+r.height/2}:null,busy:!!document.querySelector('button[aria-label=Stop]')}})()'''
            v=await val(draft)
            if not(v and v['url']==args.target and v['ids']==[cid] and v['body'].split()==body.split() and v['n']==1 and v['coords'] and not v['busy'] and (not args.require_high or v['model']==['High'])):
                raise RuntimeError('DRAFT_MISMATCH '+str({k:v.get(k) for k in ('url','ids','n','model')}))
            step('dispatch_intent',coords=v['coords'])
            xy=v['coords']
            await call('Input.dispatchMouseEvent',{'type':'mousePressed','x':xy['x'],'y':xy['y'],'button':'left','clickCount':1})
            await call('Input.dispatchMouseEvent',{'type':'mouseReleased','x':xy['x'],'y':xy['y'],'button':'left','clickCount':1})
            message='''(()=>{const marker=%s,ms=[...document.querySelectorAll('[data-chatgpt-search-unit-key]')].filter(x=>/:(user|assistant)$/.test(x.getAttribute('data-chatgpt-search-unit-key')||''));let users=ms.filter(x=>(x.getAttribute('data-chatgpt-search-unit-key')||'').endsWith(':user')&&x.innerText.includes(marker));const idx=ms.findIndex(x=>users.includes(x));return{url:location.href,visible:users.length,responded:idx>=0&&ms.slice(idx+1).some(x=>(x.getAttribute('data-chatgpt-search-unit-key')||'').endsWith(':assistant')),role:(ms.at(-1)?.getAttribute('data-chatgpt-search-unit-key')||'').split(':').at(-1),last:ms.at(-1)?.innerText.slice(-1200),busy:!!document.querySelector('button[aria-label=Stop],button[aria-label=Stopp]')}})()'''%json.dumps(args.marker)
            state2=None
            for i in range(40):
                state2=await val(message)
                if state2 and state2['url']==args.target and state2['visible']==1:break
                await asyncio.sleep(.3)
            if not(state2 and state2['visible']==1):
                raise RuntimeError('UNCERTAIN_SEND_NOT_VISIBLE '+str(state2)[:350])
            step('visible_once',visible_url=state2['url'])
            for i in range(240):
                state2=await val(message)
                if state2 and state2['responded'] and state2['role']=='assistant' and not state2['busy']:break
                await asyncio.sleep(.5)
            if not(state2 and state2['responded'] and state2['role']=='assistant' and not state2['busy']):
                step('visible_response_pending')
                return
            step('finished_answer',last_text=state2['last'])
    except Exception as e:
        step('stopped_or_uncertain',error=type(e).__name__+': '+str(e))
        raise
if __name__=='__main__':
 try:asyncio.run(main())
 except Exception as e:print('STOP',type(e).__name__,str(e)[:500],flush=True);sys.exit(2)
