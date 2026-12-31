from pathlib import Path
S=Path(__file__).parent/'src'
def edit(name,pairs):
    p=S/name;s=p.read_text()
    for a,b in pairs:
        assert s.count(a)==1,(name,a,s.count(a))
        s=s.replace(a,b)
    p.write_text(s)
edit('greg_contact_device.py',[
('''    error=None
    try:
        while True:''','''    error=None;drain_finished=False
    try:
        while True:'''),
('''            if draining and not received:break''','''            if draining and not received:
                drain_finished=True;break'''),
('''                    if not packet or len(packet)%EVENT.size:total['bad_packet']+=1;continue''','''                    if not packet or len(packet)%EVENT.size:
                        total['bad_packet']+=1
                        if draining:total['shutdown_bad_packets']+=1
                        continue'''),
('''                            total['invalid_sequence']+=1;continue''','''                            total['invalid_sequence']+=1
                            if draining:total['shutdown_invalid_rows']+=1
                            continue'''),
('''                    total['unavailable_rows']+=len(rows)''','''                    total['unavailable_rows']+=len(rows)
                    if draining:total['shutdown_unprocessed_rows']+=len(rows)'''),
('''        preserve()
        publish(error)''','''        total['shutdown_drained']=drain_finished
        preserve()
        publish(error)''')
])
edit('greg_relation_observer.py',[
('''    try:
        while True:''','''    drain_finished=False
    try:
        while True:'''),
('''                    totals['bad_packets']+=1
                    continue''','''                    totals['bad_packets']+=1
                    if draining:totals['shutdown_bad_packets']+=1
                    continue'''),
('''            if draining and not received:break''','''            if draining and not received:
                drain_finished=True;break'''),
('''                    totals['unavailable_batches']+=1''','''                    totals['unavailable_batches']+=1
                    if draining:totals['shutdown_unprocessed_rows']+=sum(len(x)//24 for x in slabs)'''),
('''                except (ValueError,OSError):totals['rejected_batches']+=1''','''                except (ValueError,OSError):
                    totals['rejected_batches']+=1
                    if draining:totals['shutdown_unprocessed_rows']+=sum(len(x)//24 for x in slabs)'''),
('''        preserve();publish()''','''        totals['shutdown_drained']=drain_finished
        preserve();publish()''')
])
edit('greg_groups_contact_repeats.py',[
('''    EGW._lagre(tving=True)
    report('stopped')''','''    old_errors=EGW.feil
    EGW._lagre(tving=True)
    stats['shutdown_egne_grenser_save_failed']=EGW.feil-old_errors
    report('stopped')'''),
('''                          'shutdown_contact_unflushed','shutdown_relation_unflushed'):''','''                          'shutdown_contact_unflushed','shutdown_relation_unflushed',
                          'shutdown_egne_grenser_save_failed'):'''),
('''                if report.get('checkpoint_dirty') or report.get('checkpoint_error') or report.get('checkpoint_blocked'):
                    incomplete.append(name+': incomplete checkpoint')''','''                if report.get('checkpoint_dirty') or report.get('checkpoint_error') or report.get('checkpoint_blocked'):
                    incomplete.append(name+': incomplete checkpoint')
                if report.get('shutdown_drained') is not True:
                    incomplete.append(name+': no drain completion witness')
                for k in ('shutdown_bad_packets','shutdown_invalid_rows','shutdown_unprocessed_rows'):
                    if report.get(k,0):incomplete.append(name+': '+k+'='+str(report[k]))''')
])
