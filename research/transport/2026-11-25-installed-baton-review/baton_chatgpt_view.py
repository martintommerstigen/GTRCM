"""Baton-integrated ChatGPT view (optional PySide6 QtWebEngine dependency).

Runs ChatGPT *inside* a Baton-owned window with a persistent, local browser
profile. No cookie extraction. Local model tools are armed for the active chat while Baton runs.
"""
import re
from urllib.parse import urlparse

CHAT_ID = re.compile(r"^[0-9a-f]{8}-[0-9a-f-]{20,64}$", re.I)

def conversation_url(chat_id):
    if not isinstance(chat_id, str) or not CHAT_ID.fullmatch(chat_id):
        raise ValueError("invalid conversation ID")
    return "https://chatgpt.com/c/" + chat_id

def is_chatgpt_conversation_url(url, chat_id):
    parsed = urlparse(url)
    if not isinstance(chat_id, str) or not CHAT_ID.fullmatch(chat_id):
        return False
    # Existing ChatGPT project conversations may have a project prefix.
    # Accept the exact chat ID, not arbitrary pages or a URL with parameters.
    plain = parsed.path == "/c/" + chat_id
    project = bool(re.fullmatch(
        r"/g/g-p-[0-9a-f]{32}(?:-[a-z0-9-]{1,120})?/c/" + re.escape(chat_id),
        parsed.path, re.I))
    return (parsed.scheme == "https" and parsed.hostname == "chatgpt.com"
            and parsed.username is None and parsed.password is None
            and parsed.port in (None, 443) and (plain or project)
            and not parsed.query and not parsed.fragment)

def main():
    import argparse
    from pathlib import Path
    parser = argparse.ArgumentParser(description="Baton embedded ChatGPT")
    parser.add_argument("--contact-views", type=int, choices=(0,1,2), default=0, help="Open bounded additional manual browser views; never send")
    parser.add_argument("--chat-id", help="Open a known existing ChatGPT conversation")
    parser.add_argument("--message", help="Prepare a message for manual send")
    parser.add_argument("--wake-queue", help="Claim one queued wake intent")
    parser.add_argument("--invitation-file", help="Load a checked existing one-shot draft for human approval (never auto-send)")
    args = parser.parse_args()
    invitation_bundle = None
    if args.invitation_file:
        if args.chat_id or args.message or args.wake_queue:
            parser.error("--invitation-file cannot combine with other destination/message/queue options")
        from baton_manual_invitation import load_manual_invitation
        try:
            invitation_bundle = load_manual_invitation(args.invitation_file)
        except (ValueError, OSError) as exc:
            parser.error("manual invitation rejected: " + str(exc))
        args.chat_id = invitation_bundle.recipient_chat_id
        args.message = invitation_bundle.message
    if args.wake_queue:
        if args.chat_id or args.message:
            parser.error("--wake-queue cannot be combined with --chat-id or --message")
        from baton_wake_claim import claim_next
        intent = claim_next(args.wake_queue)
        if intent is None:
            print("No pending wake requests")
            return 0
        args.chat_id, args.message = intent.chat_id, intent.message
    if args.message and not args.chat_id:
        parser.error("--message requires --chat-id")
    target = conversation_url(args.chat_id) if args.chat_id else "https://chatgpt.com/"
    try:
        from PySide6.QtCore import QUrl
        from PySide6.QtWidgets import QApplication, QMainWindow
        from PySide6.QtWebEngineCore import QWebEngineProfile
        from PySide6.QtWebEngineWidgets import QWebEngineView
    except ImportError as exc:
        raise SystemExit("Requires PySide6 and PySide6-Addons (QtWebEngine): "+str(exc))
    app = QApplication([])
    # Baton owns the local Core lifetime; an existing authenticated user Core
    # is reused. Never expose this service beyond loopback.
    from baton_local_runtime import start_local_core, stop_local_core
    local_core = start_local_core()
    app.aboutToQuit.connect(lambda: stop_local_core(local_core))
    profile = QWebEngineProfile("baton-chatgpt", app)
    storage = Path.home()/".local/share/baton/chatgpt-profile"
    storage.mkdir(parents=True,exist_ok=True)
    profile.setPersistentStoragePath(str(storage))
    profile.setCachePath(str(storage/"cache"))
    profile.setPersistentCookiesPolicy(QWebEngineProfile.PersistentCookiesPolicy.ForcePersistentCookies)
    from PySide6.QtWebEngineCore import QWebEnginePage
    view = QWebEngineView()
    page = QWebEnginePage(profile,view)
    view.setPage(page)
    window = QMainWindow()
    window.setWindowTitle("Baton · ChatGPT")
    from baton_conversation_panel import attach_baton_panel
    window.setCentralWidget(view)
    from baton_extra_views import install_extra_views
    extra_views = install_extra_views(window, profile)
    dock = attach_baton_panel(window, view, page,
                              initial_chat=args.chat_id, initial_message=args.message,
                              invitation_bundle=invitation_bundle)
    # Read-only local heartbeat for the *embedded* browser. Never capture
    # message content, cookies, drafts, credentials, or execute page actions.
    from PySide6.QtCore import QTimer
    import json
    import os
    from datetime import datetime, timezone
    heartbeat_file = (Path.home()/".local/state/rolf-recovery/"
                      "BATON_CHATGPT_GUI_STATUS.json")
    heartbeat_file.parent.mkdir(parents=True,exist_ok=True)
    status_timer = QTimer(window)
    status_timer.setInterval(12000)
    browser_snapshot = """(() => {
      const turns = [...document.querySelectorAll('[data-chatgpt-search-unit-key]')];
      const last = turns.at(-1);
      const editor = document.querySelector('[contenteditable=true][data-composer-markdown]');
      return {
        document_url: location.href,
        rendered_turns: turns.length,
        alternate_turns: document.querySelectorAll('[data-testid="conversation-turn"]').length,
        legacy_turns: document.querySelectorAll('[data-message-author-role]').length,
        body_characters: document.body?.innerText?.length || 0,
        is_loading_conversation: /Laster inn ChatGPT-samtale|Loading conversation/.test(document.body?.innerText||''),
        shows_projects_nav: /Prosjekter|Projects/.test((document.body?.innerText||'').slice(0,1200)),
        shows_login_control: !!document.querySelector('a[href*="/auth/login"],a[href*="/login"]'),
        last_turn_role: (last?.getAttribute('data-chatgpt-search-unit-key')||'').split(':').at(-1),
        composer_present: !!editor,
        composer_empty: !!editor && !(editor.innerText||'').trim(),
        generating: !!document.querySelector('button[data-testid=stop-button]'),
        conversation_ready: document.body?.innerText?.includes('Svaret er klart') || false
      };
    })()"""
    def save_browser_status(snapshot):
        url=view.url().toString()
        from baton_conversation_panel import chat_id_from_url
        cid=chat_id_from_url(url)
        # Qt WebEngine converts a JavaScript object to a null QVariant on
        # some builds. Serialize inside JS and decode locally, as the
        # already-tested Baton model bridge does.
        if isinstance(snapshot,str):
            try: snapshot=json.loads(snapshot)
            except ValueError: snapshot={}
        if not isinstance(snapshot,dict):
            snapshot={}
        callback_document_url=snapshot.get("document_url")
        callback_url_matches=(callback_document_url == url)
        if not callback_url_matches:
            # An older callback is diagnostic, NOT evidence that the new page
            # loaded. Keep the heartbeat but never attribute old turns to it.
            snapshot={"rendered_turns":0,"last_turn_role":None,
                      "composer_present":False,"composer_empty":False,
                      "generating":False,"conversation_ready":False}
        print("BATON_GUI_STATUS_CALLBACK",
              "matched="+str(callback_url_matches),
              "turns="+str(snapshot.get("rendered_turns",0)),flush=True)
        from baton_model_bridge import automation_gate
        gate_reason=automation_gate(cid)
        data={
            "observed_utc":datetime.now(timezone.utc).isoformat(),
            "app":"Baton embedded Qt WebEngine ChatGPT",
            "url":url if url.startswith("https://chatgpt.com/") else "[non-chatgpt]",
            "conversation_id":cid,
            "recognizes_exact_conversation":bool(cid),
            "page_callback_url_matches":callback_url_matches,
            "page_loaded_with_turns":bool(cid and callback_url_matches and snapshot.get("rendered_turns",0)>0),
            "chatgpt_ui_write_gate":gate_reason or "not_blocked_by_gate",
            "retired_or_ui_hold_can_still_block_sends":True,
            **{k:v for k,v in snapshot.items()
               if k in {"rendered_turns","last_turn_role",
                         "alternate_turns","legacy_turns","body_characters",
                         "is_loading_conversation","shows_projects_nav",
                         "shows_login_control",
                         "composer_present","composer_empty",
                         "generating","conversation_ready"}}
        }
        tmp=heartbeat_file.with_suffix(".tmp")
        fd=os.open(tmp,os.O_CREAT|os.O_WRONLY|os.O_TRUNC,0o600)
        with os.fdopen(fd,"w",encoding="utf8") as f:
            json.dump(data,f,ensure_ascii=False,indent=2)
            f.flush();os.fsync(f.fileno())
        os.replace(tmp,heartbeat_file)
    def sample_browser_status():
        print("BATON_GUI_STATUS_SAMPLE",flush=True)
        page.runJavaScript("JSON.stringify("+browser_snapshot+")",save_browser_status)
    status_timer.timeout.connect(sample_browser_status)
    page.loadFinished.connect(lambda ok: QTimer.singleShot(1800,sample_browser_status) if ok else None)
    status_timer.start()
    QTimer.singleShot(4000,sample_browser_status)
    # attach_baton_panel already installs the model/Core bridge in its scrollable layout.
    window.resize(1200,800)
    view.setUrl(QUrl(target))
    window.show()
    for number in range(1, args.contact_views + 1):
        extra_views[1](number)
    return app.exec()

if __name__ == "__main__":
    raise SystemExit(main())
