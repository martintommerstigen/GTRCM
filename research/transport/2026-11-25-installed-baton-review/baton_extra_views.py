"""Bounded manual auxiliary views, sharing one existing Qt profile.
No automatic messages, bridge, profile extraction, queue or background task.
"""
from PySide6.QtCore import QUrl
from PySide6.QtGui import QAction
from PySide6.QtWidgets import QMainWindow
from PySide6.QtWebEngineCore import QWebEnginePage
from PySide6.QtWebEngineWidgets import QWebEngineView

def install_extra_views(window, profile, *, start_url="https://chatgpt.com/"):
    slots = {}
    menu = window.menuBar().addMenu("Kontaktvisninger")
    def open_slot(number):
        if number not in (1, 2):
            raise ValueError("only two auxiliary views")
        if number not in slots:
            child = QMainWindow(window)
            child.setWindowTitle("Baton · Kontaktvisning "+str(number))
            child.resize(1000, 760)
            view = QWebEngineView(child)
            page = QWebEnginePage(profile, view)
            view.setPage(page)
            child.setCentralWidget(view)
            slots[number] = (child,view,page)
            view.setUrl(QUrl(start_url))
        child, view, page = slots[number]
        child.show()
        child.raise_()
        return view
    for n in (1,2):
        action = QAction("Åpne kontaktvisning "+str(n),window)
        action.triggered.connect(lambda checked=False, n=n: open_slot(n))
        menu.addAction(action)
    # The original window owns the auxiliary windows; ordinary closing
    # hides rather than resets them. No automatic park or retarget.
    return slots, open_slot
