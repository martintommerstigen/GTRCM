from pathlib import Path
S=Path(__file__).parent/'src'
p=S/'legacy-contact.py';s=p.read_text()
a='            v["native_geometry"]=extra' # original uses single quotes
a="            v['native_geometry']=extra"
assert s.count(a)==1
s=s.replace(a,a+'''
        if 'native_order' in existing:
            order=existing['native_order']
            if not isinstance(order,list) or sorted(order)!=['create','drain','remove','write']:
                raise ValueError('invalid native access order')
            v['native_order']=order
        if 'native_transfer' in existing:
            from native_transfer import Transfer
            v['native_transfer']=Transfer(existing['native_transfer']).dump()''')
p.write_text(s)
p=S/'native_worker.rollback.py';s=p.read_text()
a='    return Bridge(whole,cell,v.get("native_meta",{}),seen,v.get("native_geometry",{}),v.get("native_order"))'
assert s.count(a)==1
s=s.replace(a,'''    b=Bridge(whole,cell,v.get("native_meta",{}),seen,v.get("native_geometry",{}),v.get("native_order"))
    # Deactivate transfer without deleting its learned condition.
    if "native_transfer" in v:
        from native_transfer import Transfer
        b.retained_transfer=Transfer(v["native_transfer"]).dump()
    return b''')
a='    atomic(path,v);b.dirty=False'
assert s.count(a)==1
s=s.replace(a,'''    if hasattr(b,"retained_transfer"):v["native_transfer"]=b.retained_transfer
    atomic(path,v);b.dirty=False''')
p.write_text(s)
