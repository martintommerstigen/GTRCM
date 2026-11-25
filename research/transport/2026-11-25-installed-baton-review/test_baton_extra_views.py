import os, unittest
os.environ.setdefault("QT_QPA_PLATFORM","offscreen")
from PySide6.QtCore import QEventLoop,QTimer,QUrl
from PySide6.QtWidgets import QApplication,QMainWindow
from PySide6.QtWebEngineCore import QWebEngineProfile,QWebEnginePage
from PySide6.QtWebEngineWidgets import QWebEngineView
from baton_extra_views import install_extra_views

class ExtraViewsTests(unittest.TestCase):
    def test_two_views_same_profile_no_source_navigation(self):
        app=QApplication.instance() or QApplication([])
        profile=QWebEngineProfile(app)
        self.assertTrue(profile.isOffTheRecord())
        w=QMainWindow()
        source=QWebEngineView(w)
        source.setPage(QWebEnginePage(profile,source))
        w.setCentralWidget(source)
        slots,open_slot=install_extra_views(w,profile,start_url="data:text/html,fixture")
        a,b=open_slot(1),open_slot(2)
        self.assertIsNot(a,b)
        self.assertIsNot(a.page(),b.page())
        self.assertIs(a.page().profile(),profile)
        self.assertIs(b.page().profile(),profile)
        self.assertIs(open_slot(1),a)
        with self.assertRaises(ValueError):open_slot(3)
        pages=[source,a,b]
        texts=["sender-busy-fixture","contact-one","contact-two"]
        loop=QEventLoop()
        pending=set(range(3))
        def finished(i,ok):
            if ok:pending.discard(i)
            if not pending:loop.quit()
        for i,v in enumerate(pages):
            v.loadFinished.connect(lambda ok,i=i:finished(i,ok))
            v.setUrl(QUrl("data:text/html,<body>"+texts[i]+"</body>"))
        QTimer.singleShot(10000,loop.quit)
        loop.exec()
        self.assertFalse(pending)
        def read(v):
            l=QEventLoop();out=[]
            v.page().runJavaScript("document.body.innerText",lambda value:(out.append(value),l.quit()))
            QTimer.singleShot(5000,l.quit);l.exec()
            return out[0] if out else None
        self.assertEqual([read(v) for v in pages],texts)
        a.setUrl(QUrl("data:text/html,<body>changed-one</body>"))
        l=QEventLoop();a.loadFinished.connect(lambda ok:l.quit());QTimer.singleShot(5000,l.quit);l.exec()
        self.assertEqual(read(a),"changed-one")
        self.assertEqual(read(source),texts[0])
        self.assertEqual(read(b),texts[2])
        for child,view,page in slots.values():child.close()
        w.close()
        print("3 real Qt views; same disposable profile; independent navigation; no network or sends",flush=True)
