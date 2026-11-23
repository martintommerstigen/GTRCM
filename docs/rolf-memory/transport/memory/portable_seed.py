#!/usr/bin/env python3
"""Export and read the *portable* Rolf memory seed.

This is a read-only, privacy-filtered COPY of reviewed orientation, not the
original archive, a signature, a transport capability, or an LLM activator.
Only the private GTRCM repository should receive the seed. No personal chat
recollections, raw conversations, credentials, or external UI actions.
"""
from __future__ import annotations
import argparse
import datetime as dt
import hashlib
import json
from pathlib import Path
import re

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[1]
DEFAULT_SEED=ROOT/'ROLF_PORTABLE_SEED_20261122.json'
PERSONAL_PREFIXES=('martin', 'martin.')

def canonical(obj: dict)->bytes:
    return json.dumps(obj,sort_keys=True,ensure_ascii=False,
                      separators=(',',':')).encode('utf-8')

def sha(data: bytes)->str:
    return hashlib.sha256(data).hexdigest()

def source_validation(root=ROOT):
    import knowledge_layers as kl
    import knowledge_lineage as hist
    import topic_tree as tt
    import knowledge_gate as kg
    a=kl.load(root/'transport/memory/knowledge_layers.json',root)
    h=hist.load(root/'transport/memory/knowledge_lineage.json',root)
    t,_,_=tt.load_tree(root/'transport/memory/topic_tree.json',
                        root/'transport/memory/knowledge_layers.json',root)
    cards=kg.source_card_catalog(root,root/'transport/memory/source_cards.json')
    stale_topics=[x['id'] for x in a['topics'] if x['source_integrity']!='UNCHANGED']
    stale_steps=[x['id'] for tr in h['tracks'] for x in tr['steps']
                 if x['source_integrity']!='UNCHANGED']
    stale_cards=[c['id'] for c in cards if not c['source_verified']]
    return a,h,t,cards,stale_topics+stale_steps+stale_cards

def disallowed_private_text(data):
    # Defense in depth: public/private GitHub copy contains NO raw personal
    # context, URLs for individual ChatGPT chats, secrets or machine paths.
    text=json.dumps(data,ensure_ascii=False)
    bad=[]
    for pattern in (r'/home/olliver/',r'chatgpt\.com/[^\s"\]]*/c/[a-f0-9-]{20,}',
                    r'(?i)api[_-]?key\s*[:=]',r'(?i)bearer\s+[a-z0-9]{16,}',
                    r'(?i)password\s*[:=]'):
        if re.search(pattern,text):
            bad.append(pattern)
    return bad

def build(root=ROOT,now=None):
    layers,hist,tree,cards,stale=source_validation(root)
    if stale:
        raise ValueError('SOURCE_INTEGRITY_FAILURE '+str(stale[:20]))
    if now is None:
        now=dt.datetime.now(dt.timezone.utc).isoformat()
    safe_nodes=[n for n in tree['nodes']
                if not n['id'].startswith(PERSONAL_PREFIXES)]
    safe_ids={n['id'] for n in safe_nodes}
    for n in safe_nodes:
        if any(p not in safe_ids for p in n.get('parents',[])):
            raise ValueError('PERSONAL_ANCESTOR_LEAK')
    clean_topics=[]
    for t in layers['topics']:
        clean_topics.append({k:v for k,v in t.items()
              if k in ('id','title','tiny','short','long','aliases','evidence_class',
                       'open_questions','sources','web_sources')})
    clean_tracks=[]
    for h in hist['tracks']:
        clean_tracks.append({k:v for k,v in h.items()
               if k in ('id','topic','aliases','steps','current_boundary','next_probe')})
        for s in clean_tracks[-1]['steps']:
            # The dynamic source_integrity field is an observation at export
            # time, not a future guarantee of the original's availability.
            s.pop('source_integrity',None)
    clean_cards=[{k:v for k,v in c.items()
                 if k in ('id','topic','claim','why_this_matters','source','source_sha256',
                          'source_locator','state')}
                 for c in cards]
    payload={
        'schema':'rolf.portable_memory/1',
        'generated_utc':now,
        'status':'SOURCE_CHECKED_AT_EXPORT_PROVISIONAL_NOT_RATIFIED',
        'scope':'PRIVATE_GTRCM_NAVIGATION_ONLY',
        'source_validation':'LOCAL_SHA256_MATCH_AT_EXPORT_NOT_PHYSICAL_TRUTH_OR_LIVE_SOURCE',
        'identity_boundary':'Distinct Rolf conversations have distinct author identities; documents do not transfer a person or activate a model.',
        'privacy_boundary':'No private personal-conversation hints, no original chat transcripts, no credentials.',
        'transport_boundary':'No message-sending capability, no production permission or automated ChatGPT wake is granted by this file.',
        'originals':'Local Greg source documents; relative paths and hashes preserved as leads, but originals are NOT included in this portable seed.',
        'contents':{
            'topics':clean_topics,
            'lineages':clean_tracks,
            'source_cards':clean_cards,
            'topic_tree':safe_nodes
        },
        'sources_on_greg':{
            x:sha((root/'transport/memory'/f'{x}.json').read_bytes())
            for x in ('knowledge_layers','knowledge_lineage','source_cards','topic_tree')
        }
    }
    issues=disallowed_private_text(payload)
    if issues:raise ValueError('REJECT_POTENTIAL_SECRET '+str(issues))
    return {'payload':payload,'payload_sha256':sha(canonical(payload)),
            'integrity_note':'Unkeyed SHA256 detects accidental change only; it does not authenticate the author or source truth.'}

def validate(obj):
    if not isinstance(obj,dict) or 'payload' not in obj:
        raise ValueError('not a portable packet')
    actual=sha(canonical(obj['payload']))
    if obj.get('payload_sha256')!=actual:
        raise ValueError('portable checksum mismatch')
    p=obj['payload']
    if p.get('schema')!='rolf.portable_memory/1':
        raise ValueError('unexpected schema')
    if disallowed_private_text(obj):
        raise ValueError('detected disallowed data')
    keys=p.get('contents',{})
    for kind in ('topics','lineages','source_cards','topic_tree'):
        if not isinstance(keys.get(kind),list):raise ValueError('missing '+kind)
    if any(n['id'].startswith(PERSONAL_PREFIXES) for n in keys['topic_tree']):
        raise ValueError('personal context present')
    return p

def lex(s):
    return {w for w in re.findall(r'[^\W_]+',str(s).casefold()) if len(w)>1}

NOISE={'hva','hvem','hvordan','hvor','hvilke','og','eller','jeg','vi','dere',
       'en','et','den','det','vil','kan','må','skal','for','med','uten',
       'til','fra','som','i','av','om','nye','gamle','er','på','å','rolf'}

def match(query,payload,limit=3):
    terms=lex(query)-NOISE
    if not terms:
        return []
    result=[]
    for t in payload['contents']['topics']:
        names=lex(' '.join(t.get('aliases',[]))+' '+t['title'])
        common=terms&names
        score=10*len(common)
        if t['id'].casefold()==query.strip().casefold():score+=30
        if score:result.append((score,t))
    result.sort(key=lambda x:(-x[0],x[1]['id']))
    return [t for _,t in result[:limit]]

def answer(query,seed,level='short',compare=False):
    p=validate(seed)
    if level not in ('tiny','short','long'):
        raise ValueError('bad level')
    topics=match(query,p,3)
    viewed=[]
    for t in topics:
        obj={'id':t['id'],'title':t['title'],
             'evidence_class':t['evidence_class'],
             'explanation':t[level],
             'source_leads':t.get('sources',[])[:3],
             'source_check':'MATCHED_ON_GREG_AT_EXPORT_NOT_RECHECKED_HERE'}
        if level=='long':
            obj['open_questions']=t.get('open_questions',[])
            obj['existing_research_routers']=t.get('web_sources',[])
        viewed.append(obj)
    matches=[]
    q=lex(query)-NOISE
    for t in p['contents']['lineages']:
        keys=lex(' '.join(t.get('aliases',[]))+' '+t['topic'])
        common=q&keys
        if common:matches.append((len(common),t))
    matches.sort(key=lambda a:(-a[0],a[1]['id']))
    history=[]
    for _,h in matches[:2]:
        history.append({'id':h['id'],'current_boundary':h['current_boundary'],
                        'last_two_steps':h['steps'][-2:],
                        'next_probe':h['next_probe']})
    related=[]
    for card in p['contents']['source_cards']:
        if not(compare or card['state']=='provisional'):
            continue
        if q & lex(card['topic']):
            related.append({'id':card['id'],'status':card['state'],
                            'claim':card['claim'],'source':card['source'],
                            'source_sha256':card['source_sha256']})
    return {'query':query,'seed_built_utc':p['generated_utc'],
            'source_status':'LOCAL_SNAPSHOT_NOT_LIVE_VERIFICATION',
            'topics':viewed,'relevant_historical_corrections':history,
            'source_cards':related[:4],
            'no_curated_answer':not bool(viewed or history or related),
            'next_action':'Check the smallest relevant original and later correction before claiming new knowledge.',
            'not_model_activation':True}

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--seed',type=Path,default=DEFAULT_SEED)
    sp=ap.add_subparsers(dest='action',required=True)
    sp.add_parser('export')
    sp.add_parser('validate')
    a=sp.add_parser('ask')
    a.add_argument('question')
    a.add_argument('--level',choices=('tiny','short','long'),default='short')
    a.add_argument('--compare',action='store_true')
    args=ap.parse_args()
    if args.action=='export':
        packet=build()
        if args.seed.exists():
            old=json.loads(args.seed.read_text(encoding='utf8'))
            validate(old)
        args.seed.write_text(json.dumps(packet,ensure_ascii=False,indent=2,sort_keys=True)+'\n',encoding='utf8')
        out={'created':str(args.seed),
             'payload_sha256':packet['payload_sha256'],
             'topics':len(packet['payload']['contents']['topics']),
             'lineages':len(packet['payload']['contents']['lineages']),
             'private_nodes_excluded':True}
    else:
        obj=json.loads(args.seed.read_text(encoding='utf8'))
        p=validate(obj)
        if args.action=='validate':
            out={'payload_sha256':obj['payload_sha256'],
                 'generated_utc':p['generated_utc'],
                 'status':'HASH_VALID_NOT_SOURCE_AUTHENTICATION',
                 'topics':len(p['contents']['topics']),
                 'lineages':len(p['contents']['lineages']),
                 'personal_nodes':0}
        else:
            out=answer(args.question,obj,args.level,args.compare)
    print(json.dumps(out,ensure_ascii=False,indent=2))
if __name__=='__main__':
    main()
