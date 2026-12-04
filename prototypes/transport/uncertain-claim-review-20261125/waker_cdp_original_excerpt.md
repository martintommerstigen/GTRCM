# Original CDP request boundary, read-only excerpt (2026-11-25)

Source: Greg `/home/olliver/.local/share/baton-peer-mcp-20261116/waker.py`, exact lines 369–382; original file SHA-256 `365389aa56c2cf819a4cd8f4fb1cb69d293da65365ac2410b6896257b395aa93`. This is an excerpt, **not** a runnable adapter and not an authorization to use live sending.

The CDP `Runtime.evaluate` request is transmitted via WebSocket; a timeout or broken reply does not prove the JavaScript side effect was never executed. For safety, use Fyrs external-interleaving witness and distinguish a local response from an externally enforced sender lease. The `atomic_compose_original.py` copy only drafts, never clicks. Review pending callback drainage and all other possible effect producers before declaring any safe no-dispatch proof.

```python
async def call(ws,n,method,params):
 await ws.send(json.dumps({'id':n,'method':method,'params':params},ensure_ascii=False))
 for _ in range(70):
  resp=json.loads(await asyncio.wait_for(ws.recv(),timeout=10))
  if resp.get('id')==n:
   if 'error' in resp:raise RuntimeError('CDP '+str(resp['error'])[:200])
   return resp.get('result',{})
 raise RuntimeError('no CDP reply')

async def eval_js(ws,n,expr):
 r=await call(ws,n,'Runtime.evaluate',{'expression':expr,'returnByValue':True})
 if 'exceptionDetails' in r:raise RuntimeError('JS eval failed')
 return r.get('result',{}).get('value')
```
