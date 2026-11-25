#!/usr/bin/env python3
"""One-entry, isolated *fixture-only* Python and Qt regression runner.

No live profile, no send, no system services. Run only on Greg with the
historical microbrowser_ui.py available outside this review directory.
"""
from pathlib import Path
import os,subprocess,sys
HERE=Path(__file__).resolve().parent
BATON=Path('/home/olliver/.local/share/baton-peer-mcp-20261116')
SUITE=('test_project_lane_model.py','test_som_races.py','test_recipient_target.py',
       'test_target_lease_integration.py','test_unknown_observation.py',
       'test_external_reservation_evidence.py')
def main():
    if not (BATON/'microbrowser_ui.py').is_file() or not (BATON/'microbrowser_ctl.py').is_file():
        raise SystemExit('historical Qt fixture sources missing; no fallback')
    env=os.environ.copy()
    env['PYTHONPATH']=str(BATON)+os.pathsep+str(HERE)
    for argv in (
        [sys.executable,'-m','unittest','-q',*SUITE],
        [sys.executable,str(HERE/'test_project_lane_qt_fixture.py')],
    ):
        print('RUN',*argv,flush=True)
        subprocess.run(argv,cwd=HERE,env=env,check=True)
    print('ALL_57_PYTHON_TESTS_AND_DISPOSABLE_QT_FIXTURE_PASS',flush=True)
if __name__=='__main__':main()
