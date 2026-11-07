#!/usr/bin/env python3
"""One actual source-signed ChatGPT message via Greg's authenticated chatgpt-linux CDP.
Usage: python3 riss_interchat_turn.py /path/to/job.json
Guarded by existing shared CDP chat lock; reads an actual reply from target chat.
No browser credentials inspected. Fails closed on mismatch or busy composer.
"""
import asyncio, datetime, fcntl, json, pathlib, sys, time, urllib.request
import websockets

ROOT=pathlib.Path("/home/olliver/GTRCM-newborn-bootstrap/browser-test")
TIMEOUT=120

async def cmd(ws, n, method, params):
    await ws.send(json.dumps({"id":n,"method":method,"params":params}))
    while True:
        x=json.loads(await asyncio.wait_for(ws.recv(),timeout=40))
        if x.get("id")==n:return x

async def val(ws,n,expression):
    x=await cmd(ws,n,"Runtime.evaluate",{"expression":expression,"returnByValue":True})
    if "exceptionDetails" in x.get("result",{}):
        raise RuntimeError(str(x["result"]["exceptionDetails"])[:500])
    return x.get("result",{}).get("result",{}).get("value")

async def main():
    job=json.loads(pathlib.Path(sys.argv[1]).read_text())
    target=job["url"]; title=job["title"]; id=job["id"]
    msg=job["message"]; anchor=job["anchor"]; out=pathlib.Path(job["output"])
    assert target.startswith("https://chatgpt.com/c/") and id in msg
    assert "[Avsender:" in msg and "Ikke 🍪/Martin" in msg
    assert out.parent.exists()
    with (ROOT/"rolf_chat_shared.lock").open("a+") as lock:
        try:fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
        except BlockingIOError:
            print("BUSY_LOCK",flush=True);return
        page=next(p for p in json.load(urllib.request.urlopen("http://127.0.0.1:9225/json/list"))
                  if p.get("type")=="page")
        async with websockets.connect(page["webSocketDebuggerUrl"],max_size=30_000_000) as ws:
            print("BEFORE",page.get("url"),"TARGET",target,flush=True)
            if page.get("url")!=target:
                r=await cmd(ws,1,"Page.navigate",{"url":target})
                if "error" in r:raise RuntimeError(str(r))
                await asyncio.sleep(6)
            anchor_js=json.dumps(anchor,ensure_ascii=False)
            id_js=json.dumps(id,ensure_ascii=False)
            state=await val(ws,2,'({url:location.href,title:document.title,editorCount:document.querySelectorAll("[contenteditable=true][data-composer-markdown]").length,editor:document.querySelector("[contenteditable=true][data-composer-markdown]")?.innerText||"",duplicate:document.body.innerText.includes('+id_js+'),anchor:document.body.innerText.includes('+anchor_js+'),generating:!!document.querySelector("button[data-testid=stop-button]"),tail:document.body.innerText.slice(-300)})')
            print("PRE",json.dumps(state,ensure_ascii=False)[:1300],flush=True)
            if not state or state["url"]!=target or state["title"]!=title or state["editorCount"]!=1 or state["editor"].strip() or state["duplicate"] or not state["anchor"] or state["generating"]:
                print("STOP_PRECHECK",flush=True);return
            await val(ws,3,'document.querySelector("[contenteditable=true][data-composer-markdown]").focus();true')
            inserted=await cmd(ws,4,"Input.insertText",{"text":msg})
            if "error" in inserted: print("INSERT_ERROR",inserted,flush=True);return
            ready=await val(ws,5,'({url:location.href,txt:document.querySelector("[contenteditable=true][data-composer-markdown]")?.innerText,buttons:Array.from(document.querySelectorAll("button")).filter(b=>(b.getAttribute("aria-label")||"")==="Send").map(b=>({disabled:b.disabled}))})')
            print("READY",json.dumps({"url":ready.get("url"),"len":len(ready.get("txt") or ""),"send_buttons":ready.get("buttons")},ensure_ascii=False),flush=True)
            if ready["url"]!=target or id not in (ready.get("txt") or "") or len(ready["buttons"])!=1 or ready["buttons"][0]["disabled"]:
                print("STOP_COMPOSER",flush=True);return
            clicked=await val(ws,6,'(()=>{let b=Array.from(document.querySelectorAll("button")).filter(b=>b.getAttribute("aria-label")==="Send");if(b.length!==1||b[0].disabled)return false;b[0].click();return true})()')
            if not clicked: print("STOP_CLICK",flush=True);return
            await asyncio.sleep(3)
            after=await val(ws,7,'({url:location.href,found:document.body.innerText.includes('+id_js+'),editor:document.querySelector("[contenteditable=true][data-composer-markdown]")?.innerText||"",tail:document.body.innerText.slice(-600)})')
            if not after or after["url"]!=target or not after["found"] or after["editor"].strip():
                print("DELIVERY_UNCERTAIN",json.dumps(after,ensure_ascii=False)[:1500],flush=True);return
            print("SENT_CONFIRMED",id,flush=True)
            out.with_name(out.stem+"_sent.json").write_text(json.dumps({"at":datetime.datetime.now(datetime.timezone.utc).isoformat(),"url":target,"id":id,"text":msg,"verified":True},ensure_ascii=False,indent=2))
            if job.get("send_only"):
                print("SEND_ONLY_LOCK_RELEASED",flush=True)
                return
            previous=None;stable=0
            for k in range(40):
                await asyncio.sleep(3)
                snap=await val(ws,8+k,'({url:location.href,body:document.body.innerText.slice(-35000),generating:!!document.querySelector("button[data-testid=stop-button]")})')
                if not snap or snap.get("url")!=target: print("NAVIGATED_AWAY");return
                post=snap["body"].split(id,1)[-1] if id in snap["body"] else ""
                if "ChatGPT sa:" in post:
                    response=post.split("ChatGPT sa:",1)[1].split("ChatGPT kan gjøre feil.")[0].strip()
                else: response=""
                marker=("Svaret er klart" in snap["body"][-200:]) and not snap["generating"]
                if response and response==previous and not snap["generating"]:stable+=1
                else:stable=0
                previous=response
                if k%8==0:print("POLL",k,"answer_chars",len(response),"ready",marker,"stable",stable,flush=True)
                if response and not snap["generating"] and (marker or stable>=3):
                    obj={"at":datetime.datetime.now(datetime.timezone.utc).isoformat(),"url":target,"id":id,"message":msg,"response":response,"completed":True}
                    out.write_text(json.dumps(obj,ensure_ascii=False,indent=2))
                    print("ANSWER_CONFIRMED",len(response),flush=True)
                    print("ANSWER",response[:11500],flush=True)
                    return
            out.write_text(json.dumps({"url":target,"id":id,"message":msg,"response":previous,"completed":False},ensure_ascii=False,indent=2))
            print("ANSWER_PENDING_OR_TIMEOUT",len(previous or ""),flush=True)

if __name__=="__main__":
    asyncio.run(main())
