from pathlib import Path
S=Path(__file__).parent/'src'
def edit(name,pairs):
    p=S/name;s=p.read_text()
    for a,b in pairs:
        assert s.count(a)==1,(name,a,s.count(a))
        s=s.replace(a,b)
    p.write_text(s)
# A producer's final flush must not race a consumer's shutdown.
edit('greg_contact_device.py',[
('''        while not stop.wait(.005):
            rows=[]''','''        while True:
            draining=stop.wait(.005)
            received=False
            rows=[]'''),
('''                        row=packet[off:off+EVENT.size];j,seq=struct.unpack_from('<ii',row)''','''                        row=packet[off:off+EVENT.size];j,seq=struct.unpack_from('<ii',row)'''), # checked anchor
('''                    if not packet or len(packet)%EVENT.size:''','''                    received=True
                    if not packet or len(packet)%EVENT.size:'''),
('''            cursor=(cursor+1)%len(sockets)
            if rows:''','''            cursor=(cursor+1)%len(sockets)
            if draining and not received:break
            if rows:'''),
])
edit('greg_relation_observer.py',[
('''        while not stop.wait(.075):
            slabs=[]''','''        while True:
            draining=stop.wait(.075)
            received=False
            slabs=[]'''),
('''                if not data or len(data)%24:''','''                received=True
                if not data or len(data)%24:'''),
('''            if slabs:
                start''','''            if draining and not received:break
            if slabs:
                start'''),
])
edit('greg_groups_contact_repeats.py',[
('''    contact_link.flush()
    ear.close()
    checkpoint()
    report('stopped')''','''    # Consumers remain alive until every producer has stopped.
    # Do not manufacture an outcome for a missing return; preserve only admitted rows.
    deadline=time.monotonic()+3
    while (contact_link.pending or rel_buffer) and time.monotonic()<deadline:
        contact_link.poll()
        if rel_buffer:
            try:rel_tx.send(rel_buffer)
            except BlockingIOError:pass
            except OSError:break
            else:
                stats['worker_relation_shadow_sent']+=len(rel_buffer)//rel_format.size
                rel_buffer.clear()
        if contact_link.pending or rel_buffer:time.sleep(.005)
    stats['shutdown_contact_unflushed']=len(contact_link.pending)
    stats['shutdown_relation_unflushed']=len(rel_buffer)//rel_format.size
    ear.close()
    checkpoint()
    EGW._lagre(tving=True)
    report('stopped')'''),
('''    end=ctx.Event()
    rel_rx''','''    end=ctx.Event()
    gpu_end=ctx.Event()
    rel_rx'''),
('''args=(rel_rx,end,path/'relation-rtx.json',''','''args=(rel_rx,gpu_end,path/'relation-rtx.json','''), # patched by normalized literal below
('''args=([p[1] for p in contact_pairs],end,path/'contact-gpu.json',''','''args=([p[1] for p in contact_pairs],gpu_end,path/'contact-gpu.json','''),
('''        end.set()
        # The same thread which evolves the GPU field must export it; never
        # concurrently export from the main thread or abandon a successful save.
        if contact_thread is not None:
            contact_thread.join(15)
            if contact_thread.is_alive():
                print('GPU checkpoint shutdown timeout',file=sys.stderr,flush=True)
        if relation_thread is not None:
            relation_thread.join(15)
            if relation_thread.is_alive():
                print('relation GPU checkpoint shutdown timeout',file=sys.stderr,flush=True)
        for p in [*ps,ear]:
            if p.pid is None:continue
            p.join(2)
            if p.is_alive():p.kill();p.join()''','''        end.set()
        incomplete=[]
        # Producers checkpoint in parallel. Keep both consumers available.
        deadline=time.monotonic()+25
        for p in [*ps,ear]:
            if p.pid is None:
                incomplete.append('producer not started')
                continue
            p.join(max(0,deadline-time.monotonic()))
            if p.is_alive():
                incomplete.append('producer timeout:'+p.name)
                p.kill();p.join()
            elif p.exitcode!=0:incomplete.append('producer exit:'+p.name)
        # After all producers have exited, drain already admitted IPC and save.
        gpu_end.set()
        for thread,name in ((contact_thread,'contact'),(relation_thread,'relation')):
            if thread is None:incomplete.append(name+' not started');continue
            thread.join(25)
            if thread.is_alive():incomplete.append(name+' checkpoint timeout')
        for i in range(len(cores)):
            try:
                with (path/f'group-{i}.jsonl').open() as f:
                    last=None
                    for line in f:last=json.loads(line)
                if last is None or last.get('event')!='stopped':raise ValueError('no stop witness')
                for k in ('worker_checkpoint_failed','worker_stemmeminne_lagrefeil',
                          'worker_metric_save_failed','worker_whole_absorb_failed',
                          'shutdown_contact_unflushed','shutdown_relation_unflushed'):
                    if last.get(k,0):incomplete.append(f'group {i}: {k}={last[k]}')
            except (OSError,ValueError,TypeError):incomplete.append(f'group {i}: unreadable stop witness')
        for name in ('contact-gpu','relation-rtx'):
            try:
                report=json.loads((path/(name+'.json')).read_text())
                if report.get('checkpoint_dirty') or report.get('checkpoint_error') or report.get('checkpoint_blocked'):
                    incomplete.append(name+': incomplete checkpoint')
            except (OSError,ValueError):incomplete.append(name+': missing stop witness')
        # This is a transport/worker stop audit, not a global snapshot of Omen.
        # External writers and pending/unadmitted perceptions require separate reconciliation.
        (path/'shutdown-audit.json').write_text(json.dumps({'complete':not incomplete,'problems':incomplete,
            'scope':'worker stop and admitted IPC only; not global Omen cut'}))
        if incomplete:raise RuntimeError('incomplete shutdown: '+repr(incomplete))''')
])
