"""Single-CDP-evaluation input: bind destination+composer before any text.

The old pattern did a preflight, then `Input.insertText` as a separate CDP
command, leaving a navigation/focus race. JS executes synchronously; it verifies
project/chat and last assistant message before manipulating this DOM. It does
not send the message. A separate send click must re-check ALL binding fields.
"""
import json

def build(url,chat,last_assistant_key,text):
    for item in (url,chat,last_assistant_key,text):
        if not isinstance(item,str) or not item:
            raise ValueError('missing atomic compose input')
    if len(text)>4000:
        raise ValueError('message exceeds bounded composer')
    args=','.join(json.dumps(x,ensure_ascii=False) for x in (url,chat,last_assistant_key,text))
    return '''(()=>{
 const [TARGET,CID,LAST,TEXT]=[%s];
 const visible=e=>{const r=e.getBoundingClientRect();const style=getComputedStyle(e);return r.width>0&&r.height>0&&style.display!=="none"&&style.visibility!=="hidden"};
 if(location.href!==TARGET)return {ok:false,reason:"target-url-changed"};
 const ids=[...new Set([...document.querySelectorAll("[data-chatgpt-selection-conversation-id]")].map(x=>x.getAttribute("data-chatgpt-selection-conversation-id")).filter(Boolean))];
 if(ids.length!==1||ids[0]!==CID)return {ok:false,reason:"target-chat-changed"};
 const units=[...document.querySelectorAll("[data-chatgpt-search-unit-key]")].filter(e=>/:(user|assistant)$/.test(e.getAttribute("data-chatgpt-search-unit-key")||"")&&e.innerText.trim());
 const u=units.at(-1);
 const key=(u?.getAttribute("data-chatgpt-search-message-ids")||"").trim().split(/\\s+/)[0]||u?.getAttribute("data-chatgpt-search-unit-key");
 if(!u||!u.getAttribute("data-chatgpt-search-unit-key").endsWith(":assistant")||key!==LAST)return {ok:false,reason:"last-message-changed"};
 const busy=[...document.querySelectorAll("button")].some(b=>b.getAttribute("data-testid")==="stop-button"||["Stopp","Stop","Stop generating"].includes(b.getAttribute("aria-label")));
 if(busy)return {ok:false,reason:"recipient-generating"};
 const es=[...document.querySelectorAll("[contenteditable=true][data-composer-markdown]")].filter(visible);
 if(es.length!==1)return {ok:false,reason:"not-one-visible-chat-composer"};
 const e=es[0],form=e.closest("form");
 if(!form||!form.hasAttribute("data-chatgpt-composer")||e.innerText.trim())return {ok:false,reason:"wrong-or-nonempty-composer"};
 e.focus();
 if(document.activeElement!==e)return {ok:false,reason:"composer-focus-failed"};
 const sel=window.getSelection();
 if(!sel)return {ok:false,reason:"selection-unavailable"};
 const range=document.createRange();range.selectNodeContents(e);
 sel.removeAllRanges();sel.addRange(range);
 const inserted=document.execCommand("insertText",false,TEXT);
 if(!inserted)return {ok:false,reason:"insert-command-failed"};
 e.dispatchEvent(new InputEvent("input",{bubbles:true,inputType:"insertText",data:TEXT}));
 const normalized=x=>(x||"").replace(/\\s+/g," ").trim();
 if(normalized(e.innerText)!==normalized(TEXT))return {ok:false,reason:"insertion-not-verified"};
 if(location.href!==TARGET)return {ok:false,reason:"navigation-during-insertion"};
 const now=[...new Set([...document.querySelectorAll("[data-chatgpt-selection-conversation-id]")].map(x=>x.getAttribute("data-chatgpt-selection-conversation-id")).filter(Boolean))];
 if(now.length!==1||now[0]!==CID)return {ok:false,reason:"identity-changed-during-insertion"};
 return {ok:true,reason:"atomic-bound-draft-only"};
})()''' % args
