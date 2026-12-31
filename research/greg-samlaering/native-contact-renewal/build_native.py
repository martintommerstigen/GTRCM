from pathlib import Path
p=Path(__file__).parent/'native'/'native_worker.py'
s=p.read_text()
def change(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a))
    s=s.replace(a,b)
change('''def __init__(self,whole,cell,rows=None,seen=None,geo=None):''','''def __init__(self,whole,cell,rows=None,seen=None,geo=None,order=None):''')
change('''        self.seen=tuple(seen) if seen is not None else None''','''        self.seen=tuple(seen) if seen is not None else None
        # This is current relative accessibility, not a clock or event history.
        # The underlying Cell still chooses inquiry, novelty, and contact.
        # At equal trace length, a realized relation yields place to the others.
        if order is None:order=list(ACTIONS)
        if not isinstance(order,(list,tuple)) or len(order)!=len(ACTIONS) or set(order)!=set(ACTIONS):
            raise ValueError("native contact order")
        self.order=list(order)
    ''')
# no extra indent line above except whitespace
change('''    def emit(self,r):''','''    def admitted(self,action):
        self.order.remove(action)
        self.order.append(action)
        self.dirty=True
    def emit(self,r):''')
change('''                self.learn(k,legacy,y)
                self.count["other_local_witness"]+=1''','''                self.learn(k,legacy,y)
                self.admitted(r["action"])
                self.count["other_local_witness"]+=1''')
change('''        offered={geometry(p,g,a):a for a in ACTIONS}''','''        offered={geometry(p,g,a):a for a in self.order}''')
change('''            self.learn(k,legacy,y)
            self.count["own_contact"]+=1''','''            self.learn(k,legacy,y)
            self.admitted(a)
            self.count["own_contact"]+=1''')
change('''return Bridge(whole,cell,v.get("native_meta",{}),seen,v.get("native_geometry",{}))''','''return Bridge(whole,cell,v.get("native_meta",{}),seen,v.get("native_geometry",{}),v.get("native_order"))''')
change('''       "native_cursor":list(b.seen) if b.seen else None}''','''       "native_cursor":list(b.seen) if b.seen else None,"native_order":b.order}''')
p.write_text(s)
