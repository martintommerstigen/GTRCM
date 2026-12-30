"""Native Wayland work surface: local human contact with OmenOS."""
import argparse
from pathlib import Path
import subprocess
import sys
from PyQt6.QtCore import QTimer
from PyQt6.QtWidgets import (QApplication,QWidget,QVBoxLayout,QHBoxLayout,QLabel,
    QPushButton,QGridLayout,QGroupBox,QProgressBar)
from serve import call

CAPTIONS={
    "cpu_busy":"Prosessor","memory_available":"Ledig minne","disk_available":"Ledig disk",
    "pressure_cpu":"CPU-trykk","pressure_mem":"Minnetrykk","pressure_io":"I/O-trykk",
    "gpu_load":"Grafikkort","gpu_temp":"GPU-temperatur (skalert)",
    "ear_left":"Venstre øre · nivå","ear_right":"Høyre øre · nivå",
    "eye_motion":"Syn · endring","eye2_motion":"Syn 2 · endring",
    "file_present":"Forsøksmateriale","pipe_fill":"Kanal · fylling",
    "document_present":"Felles dokument · finnes","document_extent":"Dokument · omfang"}
ACTIONS={"create":"Opprett materiale","remove":"Fjern materiale","write":"Fyll kanal","drain":"Tøm kanal"}
class Desk(QWidget):
    def __init__(self,base):
        super().__init__()
        self.base=Path(base);self.endpoint=self.base/"state"/"contact.sock"
        self.setWindowTitle("OmenOS · felles arbeidsflate")
        self.resize(850,650)
        self.setStyleSheet("""
        QWidget { background:#171b22; color:#e4e9ef; font-size:14px; }
        QGroupBox { border:1px solid #39434e; border-radius:8px; margin-top:12px; padding-top:10px; }
        QGroupBox::title { subcontrol-origin:margin; left:10px; padding:0 5px; color:#b5c8d8; }
        QPushButton { background:#253543; border:1px solid #4c6577; border-radius:6px; padding:8px; }
        QPushButton:hover { background:#354c5d; } QPushButton:disabled { color:#75818a; }
        QProgressBar { border:1px solid #39434e; border-radius:4px; text-align:center; height:15px; }
        QProgressBar::chunk { background:#4c9b91; border-radius:3px; }
        """)
        outer=QVBoxLayout(self);outer.setContentsMargins(18,18,18,18);outer.setSpacing(11)
        title=QLabel("OmenOS");title.setStyleSheet("font-size:26px;font-weight:600;");outer.addWidget(title)
        self.status=QLabel("Lokal forsøksflate");outer.addWidget(self.status)
        sensors=QGroupBox("Maskinens tilgjengelige sansekanaler");grid=QGridLayout(sensors);self.bars={}
        for i,(key,label) in enumerate(CAPTIONS.items()):
            bar=QProgressBar();bar.setRange(0,100);bar.setFormat("ukjent");bar.setValue(0)
            grid.addWidget(QLabel(label),i//2,2*(i%2));grid.addWidget(bar,i//2,2*(i%2)+1)
            self.bars[key]=bar
        outer.addWidget(sensors)
        material=QGroupBox("Kontakt med faktiske Linux-ressurser");g=QGridLayout(material);self.buttons={};self.pred={}
        for i,(action,label) in enumerate(ACTIONS.items()):
            btn=QPushButton(label);btn.clicked.connect(lambda _,a=action:self.act(a))
            p=QLabel("—");g.addWidget(btn,i//2,2*(i%2));g.addWidget(p,i//2,2*(i%2)+1)
            self.buttons[action]=btn;self.pred[action]=p
        self.pause=QPushButton("Sett egne forsøk på pause");self.pause.setEnabled(False)
        self.pause.clicked.connect(self.toggle_pause);self.paused=None
        g.addWidget(self.pause,3,0,1,4)
        self.receipt=QLabel("Ingen ny handling");self.receipt.setWordWrap(True)
        g.addWidget(self.receipt,2,0,1,4);outer.addWidget(material)
        native=QGroupBox("Felles materiale og ekte programmer");row=QHBoxLayout(native)
        editor=QPushButton("Åpne i Kate");editor.clicked.connect(self.editor);row.addWidget(editor)
        files=QPushButton("Åpne i Dolphin");files.clicked.connect(self.files);row.addWidget(files)
        outer.addWidget(native)
        note=QLabel("Avgrenset kontakt med arbeider 709. Egen og annen lokal handling registreres separat. "
                    "Ingen tekst, skjermbilder eller lydopptak arkiveres av dette feltet.")
        note.setStyleSheet("color:#a9b6c4;");note.setWordWrap(True);outer.addWidget(note)
        outer.addStretch()
        self.timer=QTimer(self);self.timer.timeout.connect(self.refresh);self.timer.start(900)
        self.refresh()
    def editor(self):
        subprocess.Popen(["/usr/bin/kate","--new",str(self.base/"workspace"/"shared.txt")],close_fds=True)
    def files(self):
        subprocess.Popen(["/usr/bin/dolphin",str(self.base/"workspace")],close_fds=True)
    def update_view(self,s):
        if "error" in s:raise ValueError(s["error"])
        values=s["observed"];updates=s["updates"]
        self.status.setText(f"Lokal kontakt · {len(values)} sanseverdier · {sum(updates.values())} parameteroppdateringer")
        for k,bar in self.bars.items():
            if k in values:
                bar.setValue(round(100*values[k]));bar.setFormat("%p%");bar.setEnabled(True)
            else:bar.setValue(0);bar.setFormat("ukjent");bar.setEnabled(False)
        for k,b in self.buttons.items():
            b.setEnabled(True);self.pred[k].setText(f"{s['predictions'][k]:.0%} forventet")
        route=s.get("native_contact")
        if isinstance(route,dict):
            self.paused=route["paused"];self.pause.setEnabled(True)
            self.pause.setText("Fortsett egne forsøk" if self.paused else "Sett egne forsøk på pause")
            self.status.setText(self.status.text()+(" · kontakt fra 709 registrert" if route["worker_seen"] else " · venter på 709"))
        last=s.get("last_receipt")
        if last:
            effect=last["effect"]
            result="virkning" if effect["accepted"] else effect["errno"]
            origin="Gregs kontaktvei" if last.get("origin")=="worker_route" else "Annen lokal kontakt"
            self.receipt.setText(f"{origin}: {ACTIONS[last['action']]} → {result}   (før handling: {last['prior_prediction']:.0%})")
    def refresh(self):
        try:self.update_view(call(self.endpoint,{"op":"status"}))
        except (OSError,ValueError,KeyError):
            self.status.setText("Lokal kontakt utilgjengelig")
            for b in self.buttons.values():b.setEnabled(False)
            self.pause.setEnabled(False)
    def toggle_pause(self):
        if self.paused is None:return
        try:self.update_view(call(self.endpoint,{"op":"native_pause","paused":not self.paused}))
        except (OSError,ValueError,KeyError):self.refresh()
    def act(self,action):
        try:self.update_view(call(self.endpoint,{"op":"act","action":action}))
        except (OSError,ValueError,KeyError):self.refresh()
def main():
    p=argparse.ArgumentParser();p.add_argument("--base",required=True);p.add_argument("--smoke",action="store_true")
    a=p.parse_args();app=QApplication(sys.argv[:1]);desk=Desk(a.base);desk.show()
    if a.smoke:
        def done():
            print("OMEN_DESK_SMOKE_OK platform="+app.platformName(),flush=True);app.quit()
        QTimer.singleShot(1800,done)
    return app.exec()
if __name__=="__main__":sys.exit(main())

