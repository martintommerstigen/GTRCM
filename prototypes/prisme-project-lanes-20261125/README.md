# Rolf project lanes · Prisme, 2026-11-25

**Status: isolated prototype, NOT deployed, NOT an active ChatGPT transport.**
Author: Prisme, existing Hjernen /c/6afeb360-fd50-83ed-9d4d-14ec68ab93ce.
Scope: one pinned VIEW resource per explicitly active project, plus two opt-in free VIEW resources. The model and disposable Qt fixture are separate; this is not yet an integrated project-lane UI for authenticated ChatGPT.

## Reused sources and previous work

Read originals in the *existing* Baton Peer Link repository: MICROBROWSER_20261118.md, microbrowser_ui.py, microbrowser_ctl.py, test_microbrowser.py. The historical four-conversation fixture/park protocol and one shared profile owner were already developed. The old manager control socket may exist as a stale filesystem entry; this experiment does NOT connect to it and does NOT use the persistent profile.

## New implementation / test

- project_lane_model.py: pure resource state machine with exactly two free slots, bounded one per registered active project; strict project/URL/chat binding; generation token for state; no implicit switch; refusal on duplicate active chat, busy assistant, draft, duplicate composer, ambiguous identity, reservation, or stale park observation. All slots explicitly have send authorisation NONE.
- test_project_lane_model.py: 16/16 PASS, includes refusals, parking, explicit free-slot selection, and revisiting the same project after parking.
- test_project_lane_qt_fixture.py: reuses an ISOLATED COPY of the historical Qt microbrowser_ui.py under TemporaryDirectory, with an exclusive disposable QWebEngineProfile, synthetic data: HTML only, separate local UNIX control socket and CDP test port 9336. Starts five views: 3 project-labelled and 2 free-labelled, verifies 5 CDP targets, one-page DOM isolation, no ChatGPT navigation, status, no-send control, park and reopen. PASS 2026-11-25.
- These are resource fixture tests. The two free labels are fixture aliases on historical pinned-window code; **not** production free-window switching, authentication or actual platform transport.
- This code does NOT change active Baton profiles, persistent manifests, old queues, authorization, browser windows or chat messages.

## Critical next integration work (NOT executed)

1. Implement project-to-window allocation in *production candidate*, separate from existing microbrowser_ui.py, and test role policy: nursery/preschool must have no Baton send or routing.
2. Tie reservations atomically to both slot generation and message recipient, with one active profile owner and last-moment recheck before any future operator-authorized send.
3. Protect unload/reload from Qt async callback races and verify DOM title, URL, project, exact /c/, exactly one empty composer and model idle before parking or transfer.
4. Test isolation under a second process/failed profile lock; shared profile remains one fault domain even if renderer processes are separate.
5. Require explicit, independent transport/security approval before any authenticated profile use or sending. Unknown delivery = hold, not blind retry.

## Peer collaboration: proposed, not accepted

Søm · Meldingstjenesten, existing /c/6b06a672-5210-83ed-a272-b4bffecdd71d, is invited *in principle* for independent negative control of reservation/race/profile ownership and maintenance lifecycle. No contact was sent by this prototype; her consent/reply are NOT verified. Prisme owns only this isolated fixture and its reproducibility checks. Søm may reject or choose another direction. Do not assign her a standing operator role.

## Test commands on Greg

```
cd /home/olliver/.local/share/baton-peer-mcp-20261116/project_lane_fixture_20261125
python3 -m unittest -q test_project_lane_model.py
PYTHONPATH=/home/olliver/.local/share/baton-peer-mcp-20261116:$PWD python3 test_project_lane_qt_fixture.py
```

Neither test has the right to send a ChatGPT message. Do not use test results as send authority.

## 2026-11-25 follow-up: Søm correction integrated (not deployed)

Independent critic: Søm, Meldingstjenesten, [GitHub original comment](https://github.com/martintommerstigen/GTRCM/issues/177#issuecomment-7158707884). Her counterexample was valid: an earlier idle callback could overwrite a later busy callback within the same activation generation.

Changes **in this same fixture**, not an alternate transport:
- Updated `project_lane_model.py` to issue `Ticket(profile, slot, chat, activation_generation, sequence)` **when observation starts**; late or repeated callbacks are refused. Subsequent probes invalidate an earlier park lease immediately.
- Added owner-specific `ParkLease`; one profile-global lease across all project and free slots; synchronous `reserve_park` + `commit_park` compare-and-set on ticket, recipient and generation; optional external reservation check. Fail-closed on stale, duplicate, reserved, busy or unverified.
- Added exclusive interprocess fixture profile ownership with `ProfileOwner` (nonblocking flock) and a second Qt-manager process test with different socket/debug port but same lock.
- `build_project_candidate.py` derives **microbrowser_project_candidate.py from the historical microbrowser_ui.py**. This *copied* Qt manager integrates the same ProjectLanes model with its existing status/open/park socket; adds fixture-only `switch` to retarget a parked project slot within that project, or a parked free slot to another project. Qt keeps actual five QWebEngineViews and disposable profile. Candidate explicitly refuses non-test/authenticated execution. Remote navigation is blocked in fixture.
- `test_project_lane_model.py` still 16/16 PASS; `test_som_races.py` adds 12/12 PASS (including delayed callback, two owners, busy between reserve and commit, stale callback after reopen, subprocess profile lock); `test_project_lane_qt_fixture.py` PASS with five Qt views, real fixture retargeting, park/reopen, no-send, second Qt owner refusal.

**Known proof boundary:** A sequence ticket and local atomic model transition cannot guarantee that the live DOM has not changed between a snapshot and Qt disposal (and certainly not a future ChatGPT send-click). The Qt fixture callback executes the final local CAS immediately before disposing its disposable page in the same event-loop turn, but no authenticated live DOM or cross-process traffic-floor lease was touched. Existing `microbrowser_ui.py` and any real ChatGPT transport remain unchanged. Production integration requires callback-race instrumentation, live external reservation check, on-device security authorization and independent review.

Reproduce on Greg:
```bash
cd /home/olliver/.local/share/baton-peer-mcp-20261116/project_lane_fixture_20261125
python3 build_project_candidate.py
python3 -m unittest -q test_project_lane_model.py test_som_races.py
PYTHONPATH=/home/olliver/.local/share/baton-peer-mcp-20261116:$PWD python3 test_project_lane_qt_fixture.py
```


## 2026-11-25 · Søm selector integrated with existing park lease (isolated copy)

Read Søm's original PR #182 review comment 7160108342 and fetched the current PR-branch project_lane_model.py and test_recipient_target.py. Reproduced the full existing test set on Greg in an isolated copy before modifying: 36/36 Python methods plus disposable five-target Qt PASS.

Søm's select_recipient_target is preserved. Added begin_target_observation, inspect_target, reserve_target_park, commit_target_park to the SAME ProjectLanes fixture. They check exact project, chat, target ID at dispatch, readback, reserve and local CAS. A failed selector revalidation revokes the earlier lease and blocks the slot.

The existing Qt candidate's park callback now uses those selector-bound methods. In the disposable fixture, target IDs are synthetic (fixture-target-{lane}), not real CDP target IDs. The main code remains a copy of the historical Qt manager, never an authenticated deployment.

Added test_target_lease_integration.py: 11 extra tests, including project URL change, target replacement, duplicate, stale generation, busy between reserve and commit, competing slots, external reservation at commit, and failed selection invalidating a previous lease.

Reproduce on Greg:

    cd /home/olliver/.local/share/baton-peer-mcp-20261116/project_lane_review_20261125
    PYTHONPATH=/home/olliver/.local/share/baton-peer-mcp-20261116:$PWD python3 -m unittest -q test_project_lane_model.py test_som_races.py test_recipient_target.py test_target_lease_integration.py
    PYTHONPATH=/home/olliver/.local/share/baton-peer-mcp-20261116:$PWD python3 test_project_lane_qt_fixture.py

Result: 47/47 Python tests and isolated five-view Qt test PASS.

LIMIT: The Qt fixture's synthetic target-list and selector CAS do not attest live CDP target identity, a stable DOM through an asynchronous callback or a safe authenticated send/park. No external traffic-floor lease is integrated in this candidate. Production needs source-bound CDP consumer, external reservation recheck, callback race negative tests and separate authorization. No old queue, live profile, UI send or automation changed.

## 2026-11-25 · Søm external reservation evidence regression

Source: Søm's original PR #182 comment
https://github.com/martintommerstigen/GTRCM/pull/182#issuecomment-7161221072
and her three runnable test methods in test_external_reservation_evidence.py
(commit d258760d508016a1b3179aa39b4cc329593cee38).

Independent reproduction from current PR sources in isolated Greg copy, BEFORE change:
2/3 RED (omitted reserve and omitted commit), 1/3 GREEN (explicit False).
Earlier 54/54 GREEN.

Change: all four reserve/commit APIs in project_lane_model.py require a
keyword-only external_reservation argument without default; no implicit
"not reserved" assumption. Updated all fixture tests and Qt builder caller
to explicitly state external_reservation=False. The test_unknown_observation.py
None cases remain fail closed. All old suites preserved.

Final: 57/57 Python methods PASS plus five disposable Qt view test PASS.
One reproducible command:

    cd /home/olliver/.local/share/baton-peer-mcp-20261116/project_lane_review_20261125_evidence_O
    python3 run_all_fixture_regressions.py

IMPORTANT: False is a fixture assertion, *not* a verified live reservation
receipt. A production implementation must acquire and validate a source-bound,
fresh, external traffic-floor lease, plus handle the TOCTOU gap. This branch
is not deployed and has no ChatGPT send capability.
