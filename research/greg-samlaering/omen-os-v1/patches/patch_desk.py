from pathlib import Path
import sys
src=Path(sys.argv[1]); dst=Path(sys.argv[2]); s=src.read_text()
def rep(a,b):
 global s
 assert s.count(a)==1,(a,s.count(a));s=s.replace(a,b)
rep('        self.receipt=QLabel("Ingen ny handling");self.receipt.setWordWrap(True)',
'''        self.pause=QPushButton("Sett egne forsøk på pause");self.pause.setEnabled(False)
        self.pause.clicked.connect(self.toggle_pause);self.paused=None
        g.addWidget(self.pause,3,0,1,4)
        self.receipt=QLabel("Ingen ny handling");self.receipt.setWordWrap(True)''')
rep('        note=QLabel("Skyggefelt. Gregs eksisterende kjerne er ikke koblet til disse handlingene ennå. "',
'''        note=QLabel("Avgrenset kontakt med arbeider 709. Egen og annen lokal handling registreres separat. "''')
rep('        last=s.get("last_receipt")','''        route=s.get("native_contact")
        if isinstance(route,dict):
            self.paused=route["paused"];self.pause.setEnabled(True)
            self.pause.setText("Fortsett egne forsøk" if self.paused else "Sett egne forsøk på pause")
            self.status.setText(self.status.text()+(" · kontakt fra 709 registrert" if route["worker_seen"] else " · venter på 709"))
        last=s.get("last_receipt")''')
rep('            self.receipt.setText(f"{ACTIONS[last[\'action\']]}','''            origin="Gregs kontaktvei" if last.get("origin")=="worker_route" else "Annen lokal kontakt"
            self.receipt.setText(f"{origin}: {ACTIONS[last['action']]}''')
rep('            for b in self.buttons.values():b.setEnabled(False)','''            for b in self.buttons.values():b.setEnabled(False)
            self.pause.setEnabled(False)''')
rep('    def act(self,action):','''    def toggle_pause(self):
        if self.paused is None:return
        try:self.update_view(call(self.endpoint,{"op":"native_pause","paused":not self.paused}))
        except (OSError,ValueError,KeyError):self.refresh()
    def act(self,action):''')
dst.write_text(s)

