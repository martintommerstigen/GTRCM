from pathlib import Path
p=Path(__file__).parent/'src/native_worker.py'
s=p.read_text()
def change(a,b):
 global s
 assert s.count(a)==1,(a,s.count(a))
 s=s.replace(a,b)
change('from greg_whole import Whole,read_worker','from greg_whole import Whole,read_worker\nfrom native_transfer import Transfer,loss as transfer_loss')
change('def __init__(self,whole,cell,rows=None,seen=None,geo=None,order=None):','def __init__(self,whole,cell,rows=None,seen=None,geo=None,order=None,transfer=None):')
change('        self.order=list(order)','        self.order=list(order)\n        self.transfer=Transfer(transfer)')
change('    def learn(self,k,legacy,y):','    def learn(self,k,legacy,y,forecast=None):')
change('        blank=uniform()\n        prior=self.geometry.read(k,blank)','''        blank=uniform()
        # For own actions this is frozen before operating. For an observed
        # other-local contact no outcome is passed into the forecast.
        if forecast is None:forecast=self.transfer.forecast(self.geometry.rows,k)
        _,_,borrow,authority,names=forecast
        prior=self.geometry.read(k,blank)''')
change('            self.count["geometry_born"]+=1','''            if borrow is not None:
                # A source earns influence only in the receiving operation.
                # No reward for acceptance and no source overwrites the direct return.
                self.count["transfer_first_offered"]+=1
                if transfer_loss(borrow,y)<transfer_loss(prior,y):
                    prior=[authority*t+(1-authority)*z for t,z in zip(borrow,prior)]
                    self.count["transfer_first_used"]+=1
                else:self.count["transfer_first_not_used"]+=1
            self.count["geometry_born"]+=1''')
change('        if not self.geometry.contact(k,y,prior):raise RuntimeError("invalid geometry contact")','''        if not self.geometry.contact(k,y,prior):raise RuntimeError("invalid geometry contact")
        if self.transfer.encounter(k,forecast,y):self.count["transfer_compared"]+=1''')
change('        a=offered[trial.contact]\n        try:','        a=offered[trial.contact]\n        forecast=self.transfer.forecast(self.geometry.rows,trial.contact)\n        try:')
change('            self.learn(k,legacy,y)\n            self.admitted(a)','            self.learn(k,legacy,y,forecast)\n            self.admitted(a)')
change('v.get("native_geometry",{}),v.get("native_order"))','v.get("native_geometry",{}),v.get("native_order"),v.get("native_transfer"))')
change('"native_order":b.order}','"native_order":b.order,"native_transfer":b.transfer.dump()}')
change('"geometry_rows":len(b.geometry.rows)})','"geometry_rows":len(b.geometry.rows),"transfer_relations":len(b.transfer.st),"transfer_supported":sum(e[3] and e[0]>0 for e in b.transfer.st.values())})')
p.write_text(s)
