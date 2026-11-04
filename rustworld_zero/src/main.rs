use rustworld_zero::journal::{writer,reader,Journal};
use rustworld_zero::world::World;
use rustworld_zero::{skin,inbox};
use std::{env,fs::File,io::Read,path::PathBuf,thread,time::Duration};

fn err(x:&str)->!{eprintln!("RustWorld Zero refused: {x}");std::process::exit(2);}
fn ids()->Result<[u128;4],String>{
    let mut f=File::open("/dev/urandom").map_err(|e|e.to_string())?;
    let mut raw=[0u8;64];
    f.read_exact(&mut raw).map_err(|e|e.to_string())?;
    let mut ids=[0u128;4];
    for i in 0..4 { ids[i]=u128::from_be_bytes(raw[i*16..i*16+16].try_into().unwrap()); }
    Ok(ids)
}
fn usize_param(s:&str,max:usize)->Result<usize,String>{
    let n=s.parse::<usize>().map_err(|_|"invalid positive integer")?;
    if n==0||n>max{Err(format!("must be in 1..={max}"))}else{Ok(n)}
}
fn real_main()->Result<(),String>{
    let argv:Vec<String>=env::args().skip(1).collect();
    if argv.len()<2{return Err("Usage: rustworld_zero init|init-v3|...|init-v12|init-v13|witness-*|active-*|temporal-open|temporal-observe|temporal-decline|temporal-status|temporal-answer|temporal-inquiry-decline|experience|analogy-*|inquiry-status|learn-status|identity|branch|step|offer|probe|show|verify|repair-tail|queue|ingest|run HOME [args]".into())}
    let home=PathBuf::from(&argv[1]);
    match argv[0].as_str(){
        "init"=>{
            let _writer=writer(&home)?;
            let new=Journal::new(&home,&World::initial_record_v2(&ids()?))?;
            println!("Initialized NEW version-2 world; old v1 journals remain readable.\n{}",new.world.summary());
        }
        "init-v3"=>{
            // New worlds must explicitly opt in to G3. Existing histories
            // are never retroactively migrated from G1 or G2.
            let _writer=writer(&home)?;
            let new=Journal::new(&home,&World::initial_record_v3(&ids()?))?;
            println!("Initialized NEW version-3 energy-accounted world.\n{}",new.world.summary());
        }
        "init-v4"=>{
            let _writer=writer(&home)?;
            let new=Journal::new(&home,&World::initial_record_v4(&ids()?))?;
            println!("Initialized G4 correction-learning Core; previous histories unchanged.\n{}",new.world.summary());
        }
        "init-v5"=>{
            let _writer=writer(&home)?;
            let new=Journal::new(&home,&World::initial_record_v5(&ids()?))?;
            println!("Initialized opt-in G5 Core-owned inquiry; no initial external request.\n{}",new.world.summary());
        }
        "init-v6"=>{
            let _writer=writer(&home)?;
            let new=Journal::new(&home,&World::initial_record_v6(&ids()?))?;
            println!("Initialized G6 source-period continuity Core; earlier histories untouched.\n{}",new.world.summary());
        }
        "init-v7"=>{
            let _writer=writer(&home)?;
            let new=Journal::new(&home,&World::initial_record_v7(&ids()?))?;
            println!("Initialized G7 discrepancy-led Core with no source authority.\n{}",new.world.summary());
        }
        "init-v8"=>{
            let _writer=writer(&home)?;
            let new=Journal::new(&home,&World::initial_record_v8(&ids()?))?;
            println!("Initialized opt-in G8 analogy-audit Core; inferred values are not observations.\n{}",new.world.summary());
        }
        "init-v9"=>{
            let _writer=writer(&home)?;
            let new=Journal::new(&home,&World::initial_record_v9(&ids()?))?;
            println!("Initialized opt-in G9 Core-owned pair-analogy inquiry; target=DETECT one bad relation.\n{}",new.world.summary());
        }
        "init-v10"=>{
            let _writer=writer(&home)?;
            let new=Journal::new(&home,&World::initial_record_v10(&ids()?))?;
            println!("Initialized opt-in G10 Core-selected finite inquiry. All source reports remain unverified.\n{}",new.world.summary());
        }
        "init-v11"=>{
            let _writer=writer(&home)?;
            let new=Journal::new(&home,&World::initial_record_v11(&ids()?))?;
            println!("Initialized opt-in G11 witness-CLAIM inquiry; not a signed physical instrument.\n{}",new.world.summary());
        }
        "init-v12"=>{
            let _writer=writer(&home)?;
            let new=Journal::new(&home,&World::initial_record_v12(&ids()?))?;
            println!("Initialized opt-in G12 witness inquiry + explicit temporal continuity bridge capability. Journal order alone is not continuity.\n{}",new.world.summary());
        }
        "init-v13"=>{
            let _writer=writer(&home)?;
            let new=Journal::new(&home,&World::initial_record_v13(&ids()?))?;
            println!("Initialized opt-in G13 Core-owned temporal inquiry. Open an explicit temporal bridge before Core can choose continuity audits.\n{}",new.world.summary());
        }
        "temporal-open"=>{
            if argv.len()!=5{return Err("temporal-open HOME FROM_EPOCH TO_EPOCH ERROR_BUDGET".into())}
            let budget=argv[4].parse::<usize>().map_err(|_|"bad temporal error budget")?;
            let event=World::temporal_open_record(&argv[2],&argv[3],budget)?;
            let _writer=writer(&home)?;
            let mut j=Journal::open(&home)?;
            if j.world.policy_version!=12 && j.world.policy_version!=13{
                return Err("temporal-open requires G12/G13".into())
            }
            j.append(&event)?;
            j.checked_replay()?;
            println!("G12_TEMPORAL_BRIDGE_OPEN_STORED head={}\n{}",j.head,j.world.summary());
        }
        "temporal-observe"=>{
            if argv.len()!=5{return Err("temporal-observe HOME NODE_A NODE_B CHANGED_0_OR_1".into())}
            let changed=argv[4].parse::<u8>().map_err(|_|"bad temporal changed bit")?;
            let event=World::temporal_report_record(&argv[2],&argv[3],changed,"local_temporal_test")?;
            let _writer=writer(&home)?;
            let mut j=Journal::open(&home)?;
            if j.world.policy_version!=12{return Err("temporal-observe requires G12".into())}
            j.append(&event)?;
            j.checked_replay()?;
            println!("G12_TEMPORAL_REPORT_STORED head={}\n{}",j.head,j.world.summary());
        }
        "temporal-decline"=>{
            if argv.len()!=4{return Err("temporal-decline HOME NODE_A NODE_B".into())}
            let event=World::temporal_decline_record(&argv[2],&argv[3],"local_temporal_test")?;
            let _writer=writer(&home)?;
            let mut j=Journal::open(&home)?;
            if j.world.policy_version!=12{return Err("temporal-decline requires G12".into())}
            j.append(&event)?;
            j.checked_replay()?;
            println!("G12_TEMPORAL_DECLINE_STORED head={}\n{}",j.head,j.world.summary());
        }
        "temporal-status"=>{
            let _reader=reader(&home)?;
            let j=Journal::open(&home)?;
            if j.world.policy_version!=12 && j.world.policy_version!=13{
                return Err("temporal-status requires G12/G13".into())
            }
            j.checked_replay()?;
            println!("{}",j.world.summary());
            if j.world.temporal_bridge.is_some(){
                let e=j.world.temporal_explanations()?;
                println!("G12_TEMPORAL_EXPLANATIONS state={:?} candidates={} budget={}",
                    e.state,e.candidates.len(),e.assumed_bad_audit_budget);
                for (i,candidate) in e.candidates.iter().enumerate(){
                    println!("G12_TEMPORAL_CANDIDATE index={} required_audit_errors={:?} full_pair_change={:?}",
                        i,candidate.required_audit_errors,candidate.full_pair_change);
                }
            }
        }
        "temporal-answer"=>{
            if argv.len()!=3{return Err("temporal-answer HOME CHANGED_0_OR_1".into())}
            let changed=argv[2].parse::<u8>().map_err(|_|"bad temporal changed bit")?;
            let _writer=writer(&home)?;
            let mut j=Journal::open(&home)?;
            if j.world.policy_version!=13{return Err("temporal-answer requires G13".into())}
            let q=j.world.temporal_inquiry.clone()
                .ok_or_else(||"no Core-owned temporal inquiry".to_string())?;
            let event=World::temporal_answer_record(
                &q.pair.0,&q.pair.1,changed,"local_temporal_skin_test")?;
            j.append(&event)?;
            j.checked_replay()?;
            println!("G13_TEMPORAL_ANSWER_STORED edge={}-{} head={}\n{}",
                q.pair.0,q.pair.1,j.head,j.world.summary());
        }
        "temporal-inquiry-decline"=>{
            if argv.len()!=2{return Err("temporal-inquiry-decline HOME".into())}
            let _writer=writer(&home)?;
            let mut j=Journal::open(&home)?;
            if j.world.policy_version!=13{return Err("temporal-inquiry-decline requires G13".into())}
            let q=j.world.temporal_inquiry.clone()
                .ok_or_else(||"no Core-owned temporal inquiry".to_string())?;
            let event=World::temporal_inquiry_decline_record(
                &q.pair.0,&q.pair.1,"local_temporal_skin_test")?;
            j.append(&event)?;
            j.checked_replay()?;
            println!("G13_TEMPORAL_DECLINE_STORED edge={}-{} head={}\n{}",
                q.pair.0,q.pair.1,j.head,j.world.summary());
        }
        "witness-permit"=>{
            if argv.len()!=3{return Err("witness-permit HOME allow|deny".into())}
            let _writer=writer(&home)?;
            let mut j=Journal::open(&home)?;
            if j.world.policy_version!=11 && j.world.policy_version!=12 && j.world.policy_version!=13{
                return Err("witness-permit requires G11/G12/G13".into())
            }
            let req=j.world.active_probe.pending.clone()
                .ok_or_else(||"no Core-originated permission request".to_string())?;
            if !matches!(req,rustworld_zero::active_probe::Request::Permission{..}){
                return Err("pending request is not permission".into())
            }
            let e=format!("P11G;{};{};{}",req.seq(),req.probe(),argv[2]);
            j.append(&e)?;
            j.checked_replay()?;
            println!("G11_UNVERIFIED_PERMISSION_STORED seq={} probe={} head={}",
                req.seq(),req.probe(),j.head);
        }
        "witness-answer"=>{
            if argv.len()!=5{return Err("witness-answer HOME binary_value sha256 YYYYMMDDTHHMMSSZ".into())}
            let _writer=writer(&home)?;
            let mut j=Journal::open(&home)?;
            if j.world.policy_version!=11 && j.world.policy_version!=12 && j.world.policy_version!=13{
                return Err("witness-answer requires G11/G12/G13".into())
            }
            let req=j.world.active_probe.pending.clone()
                .ok_or_else(||"no Core-originated observation request".to_string())?;
            if !matches!(req,rustworld_zero::active_probe::Request::Observation{..}){
                return Err("pending request is not observation".into())
            }
            let e=format!("PW;{};{};{};{};{}",req.seq(),req.probe(),argv[2],argv[3],argv[4]);
            j.append(&e)?;
            j.checked_replay()?;
            println!("G11_WITNESS_CLAIM_STORED seq={} probe={} raw_sha256={} sample={} head={} NOT_NOAA_SIGNED",
                req.seq(),req.probe(),argv[3],argv[4],j.head);
        }
        "witness-log"=>{
            let _reader=reader(&home)?;
            let j=Journal::open(&home)?;
            if j.world.policy_version!=11 && j.world.policy_version!=12 && j.world.policy_version!=13{
                return Err("witness-log requires G11/G12/G13".into())
            }
            j.checked_replay()?;
            for link in &j.world.active_probe.witnesses{
                println!("G11_LINK seq={} probe={} answer={} sha256={} sample={}",
                    link.seq,link.probe,link.answer,link.raw_sha256,link.sample_utc);
            }
            println!("G11_LINK_TOTAL={} head={}",j.world.active_probe.witnesses.len(),j.head);
        }
        "active-status"=>{
            let _reader=reader(&home)?;
            let j=Journal::open(&home)?;
            if j.world.policy_version!=10 && j.world.policy_version!=11 && j.world.policy_version!=12 && j.world.policy_version!=13{
                return Err("active-status requires G10/G11/G12/G13".into())}
            j.checked_replay()?;
            println!("{}",j.world.active_probe.summary());
        }
        "active-permit"=>{
            if argv.len()!=3{return Err("active-permit HOME allow|deny".into())}
            let _writer=writer(&home)?;
            let mut j=Journal::open(&home)?;
            if j.world.policy_version!=10{return Err("active-permit requires G10".into())}
            let req=j.world.active_probe.pending.clone()
                .ok_or_else(||"Core has not requested permission".to_string())?;
            if !matches!(req,rustworld_zero::active_probe::Request::Permission{..}) {
                return Err("pending Core action is not a permission request".into())
            }
            let event=format!("PG;{};{};{};local_manual",req.seq(),req.probe(),argv[2]);
            j.append(&event)?;
            j.checked_replay()?;
            println!("G10_PERMISSION_RESPONSE_UNVERIFIED head={}\n{}",j.head,j.world.active_probe.summary());
        }
        "active-answer"=>{
            if argv.len()!=3{return Err("active-answer HOME 0|1".into())}
            let _writer=writer(&home)?;
            let mut j=Journal::open(&home)?;
            if j.world.policy_version!=10{return Err("active-answer requires G10".into())}
            let req=j.world.active_probe.pending.clone()
                .ok_or_else(||"Core has not requested observation".to_string())?;
            if !matches!(req,rustworld_zero::active_probe::Request::Observation{..}) {
                return Err("pending Core action is not an observation".into())
            }
            let event=format!("PA;{};{};{};local_manual",req.seq(),req.probe(),argv[2]);
            j.append(&event)?;
            j.checked_replay()?;
            println!("G10_OBSERVATION_STORED_UNVERIFIED head={}\n{}",j.head,j.world.active_probe.summary());
        }
        "active-predict"=>{
            if argv.len()!=3{return Err("active-predict HOME probe_0_to_7".into())}
            let p=argv[2].parse::<u8>().map_err(|_|"bad input probe id")?;
            let _reader=reader(&home)?;
            let j=Journal::open(&home)?;
            if j.world.policy_version!=10 && j.world.policy_version!=11 && j.world.policy_version!=12 && j.world.policy_version!=13{
                return Err("active-predict requires G10/G11/G12/G13".into())}
            j.checked_replay()?;
            println!("G10_CONDITIONAL_MODEL_PREDICTION_NOT_OBSERVATION probe={} outcome={:?} live={} min_mismatches={}",
                p,j.world.active_probe.predict(p),j.world.active_probe.live_count(),
                j.world.active_probe.minimum_mismatches);
        }
        "inquiry-status"=>{
            let _reader=reader(&home)?;
            let j=Journal::open(&home)?;
            if !(5..=9).contains(&j.world.policy_version){return Err("requires opt-in G5-G9 inquiry Core".into());}
            j.checked_replay()?;
            println!("{}",j.world.observatory_json());
        }
        "analogy-observe"=>{
            if argv.len()!=6{return Err("analogy-observe WORLD FAMILY EVENT_ID NODE REPORT".into())}
            let report=argv[5].parse::<u8>().map_err(|_|"bad binary report")?;
            let event=World::analogy_record(&argv[2],&argv[3],&argv[4],report,"local_manual")?;
            let _writer=writer(&home)?;
            let mut j=Journal::open(&home)?;
            if j.world.policy_version!=8{return Err("analogy-observe requires a G8 world".into())}
            j.append(&event)?;
            j.checked_replay()?;
            println!("G8_ANALOGY_OBSERVATION_STORED events={} head={}\n{}",j.count,j.head,j.world.summary());
        }
        "analogy-predict"=>{
            if argv.len()!=4{return Err("analogy-predict WORLD FAMILY REFERENCE_REPORT".into())}
            let report=argv[3].parse::<u8>().map_err(|_|"bad binary reference report")?;
            let _reader=reader(&home)?;
            let j=Journal::open(&home)?;
            if j.world.policy_version!=8{return Err("analogy-predict requires a G8 world".into())}
            j.checked_replay()?;
            let inferred=j.world.analogy_predict(&argv[2],report)?;
            for (node,value) in inferred {
                println!("INFERRED_NOT_OBSERVED family={} reference_report={} node={} report={}",
                    argv[2],report,node,value);
            }
        }
        "analogy-pair-status"=>{
            let _reader=reader(&home)?;
            let j=Journal::open(&home)?;
            if j.world.policy_version!=9{return Err("analogy-pair-status requires a G9 world".into())}
            j.checked_replay()?;
            println!("{}",j.world.summary());
        }
        "analogy-pair-answer"=>{
            if argv.len()!=4{return Err("analogy-pair-answer WORLD REPORT_A REPORT_B".into())}
            let ra=argv[2].parse::<u8>().map_err(|_|"bad binary report A")?;
            let rb=argv[3].parse::<u8>().map_err(|_|"bad binary report B")?;
            let _writer=writer(&home)?;
            let mut j=Journal::open(&home)?;
            if j.world.policy_version!=9{return Err("analogy-pair-answer requires a G9 world".into())}
            let q=j.world.analogy_pair_inquiry.clone()
                .ok_or_else(||"no Core-owned pair inquiry".to_string())?;
            let event=World::analogy_pair_answer_record(
                &q.family,&q.event_id,&q.a,ra,&q.b,rb,"local_skin_test")?;
            j.append(&event)?;
            j.checked_replay()?;
            println!("G9_PAIR_ANSWER_STORED events={} head={}\n{}",j.count,j.head,j.world.summary());
        }
        "analogy-pair-decline"=>{
            if argv.len()!=2{return Err("analogy-pair-decline WORLD".into())}
            let _writer=writer(&home)?;
            let mut j=Journal::open(&home)?;
            if j.world.policy_version!=9{return Err("analogy-pair-decline requires a G9 world".into())}
            let q=j.world.analogy_pair_inquiry.clone()
                .ok_or_else(||"no Core-owned pair inquiry".to_string())?;
            let event=World::analogy_pair_decline_record(
                &q.family,&q.event_id,&q.a,&q.b,"local_skin_test")?;
            j.append(&event)?;
            j.checked_replay()?;
            println!("G9_PAIR_DECLINE_STORED events={} head={}\n{}",j.count,j.head,j.world.summary());
        }
        "analogy-pair-predict"=>{
            if argv.len()!=6{return Err("analogy-pair-predict WORLD FAMILY REFERENCE_NODE REFERENCE_REPORT TARGET_NODE".into())}
            let report=argv[4].parse::<u8>().map_err(|_|"bad binary reference report")?;
            let _reader=reader(&home)?;
            let j=Journal::open(&home)?;
            if j.world.policy_version!=9{return Err("analogy-pair-predict requires a G9 world".into())}
            j.checked_replay()?;
            match j.world.analogy_pair_predict(&argv[2],&argv[3],report,&argv[5])?{
                Some(value)=>println!(
                    "INFERRED_NOT_OBSERVED family={} reference_node={} reference_report={} target_node={} report={}",
                    argv[2],argv[3],report,argv[5],value),
                None=>println!(
                    "UNRESOLVED_NO_CONNECTED_ANALOGY family={} reference_node={} target_node={}",
                    argv[2],argv[3],argv[5]),
            }
        }
        "experience"=>{
            if argv.len()!=5{return Err("experience WORLD STREAM SEQUENCE SYMBOL".into())}
            let seq=argv[3].parse::<u64>().map_err(|_|"bad sequence")?;
            let event=format!("E;local_manual;{};{};{}",argv[2],seq,argv[4]);
            let _writer=writer(&home)?;
            let mut j=Journal::open(&home)?;
            if j.world.policy_version!=4{return Err("experience requires a G4 world".into())}
            j.append(&event)?;
            j.checked_replay()?;
            println!("G4_EXPERIENCE_STORED events={} head={}\n{}",j.count,j.head,j.world.learning.summary());
        }
        "learn-status"=>{
            let _reader=reader(&home)?;
            let j=Journal::open(&home)?;
            if j.world.policy_version<4{return Err("no G4/G5 learner in this world".into())}
            j.checked_replay()?;
            print!("{}",j.world.learning.summary());
        }
        "identity"=>{
            let _reader=reader(&home)?;
            let j=Journal::open(&home)?;
            println!("RW0_PUBLIC_GENESIS_ID={}",j.genesis_head()?);
            println!("RW0_EFFECTIVE_RECIPIENT_ID={}",j.recipient_id());
        }
        "branch"=>{
            // Forks are explicit, local Core-only historical events. Never
            // silently create a new branch on startup or when replaying.
            let _writer=writer(&home)?;
            let mut j=Journal::open(&home)?;
            if j.world.policy_version<3{
                return Err("explicit lineage branch requires G3/G4".into())
            }
            let previous=j.recipient_id();
            let mut marker=[0u8;16];
            let mut random=File::open("/dev/urandom").map_err(|e|e.to_string())?;
            random.read_exact(&mut marker).map_err(|e|e.to_string())?;
            let event=format!("F;{}",rustworld_zero::hash::hex(&marker));
            j.append(&event)?;
            j.checked_replay()?;
            println!("BRANCHED_GENESIS={}",j.genesis_head()?);
            println!("BRANCHED_PARENT_RECIPIENT={previous}");
            println!("BRANCHED_NEW_RECIPIENT={}",j.recipient_id());
        }
        "json"=>{
            let _reader=reader(&home)?;
            let j=Journal::open(&home)?;
            // One immutable projection; Core changes only through events.
            println!("{}",j.world.observatory_json());
        }
        "show"=>{
            let _reader=reader(&home)?;
            let j=Journal::open(&home)?;println!("{}",j.world.summary());
            println!("journal_events={} journal_head={}",j.count,j.head);
        }
        "verify"=>{
            let _reader=reader(&home)?;
            let j=Journal::open(&home)?;j.checked_replay()?;
            println!("PASS event_replay={} head={} learners={}",
                j.count,j.head,j.world.nodes.iter().filter(|x|!x.mature).count());
        }
        "step"=>{
            let count=if argv.len()>2{usize_param(&argv[2],250)?}else{1};
            let _writer=writer(&home)?;let mut j=Journal::open(&home)?;
            for _ in 0..count{j.append("T")?;}
            j.checked_replay()?;println!("{}",j.world.summary());
            println!("PASS persisted_{}_new_cycles journal_head={}",count,j.head);
        }
        "offer"=>{
            if argv.len()!=7{return Err("offer HOME SOURCE TARGET CHANNEL AMOUNT NONCE".into())}
            let amount=argv[5].parse::<i32>().map_err(|_|"bad amount")?;
            // CLI self-reported physical sources are NOT attestations.
            // A future verified sensor path must have its own authority.
            if argv[2]!="unverified" {
                return Err("direct CLI source claim is unverified: use 'unverified', never 'noaa' as authority".into())
            }
            let event=World::offer_record("unverified",&argv[3],&argv[4],amount,&argv[6])?;
            let _writer=writer(&home)?;let mut j=Journal::open(&home)?;
            j.append(&event)?;
            println!("OFFER recorded without direct authority over Core. event={} hash={}",j.count,j.head);
        }
        "probe"=>{
            if argv.len()!=4{return Err("probe HOME TARGET gentle|strong".into())}
            let event=World::witness_record(&argv[2],&argv[3])?;
            let _writer=writer(&home)?;let mut j=Journal::open(&home)?;
            j.append(&event)?;
            println!("{}",j.world.summary());
        }
        "queue"=>{
            // Independent local Skin can offer through the exact same durable
            // untrusted inbox as a remote Skin. It does not open Core or write
            // to its journal.
            if argv.len()!=9{return Err("queue INBOX KEYFILE RECIPIENT_ID SOURCE TARGET CHANNEL VALUE NONCE".into())}
            let value=argv[7].parse::<i32>().map_err(|_|"bad value")?;
            let packet=skin::create_packet(&PathBuf::from(&argv[2]),
                &argv[3],&argv[4],&argv[5],&argv[6],value,&argv[8])?;
            println!("{}",inbox::spool(&home,&packet)?);
        }
        "ingest"=>{
            if argv.len()!=4{return Err("ingest WORLD INBOX KEYFILE".into())}
            let inbox_home=PathBuf::from(&argv[2]);
            let key=skin::secret(&PathBuf::from(&argv[3]))?;
            let _writer=writer(&home)?;
            let mut j=Journal::open(&home)?;
            let report=inbox::ingest(&mut j,&inbox_home,&key)?;
            j.checked_replay()?;
            println!("CORE_INGEST accepted={} refused={} processed={} events={} head={}",
                report.accepted,report.refused,report.moved,j.count,j.head);
        }
        "listen"=>{
            if argv.len()!=7{return Err("listen INBOX PRIVATE_IP PORT KEYFILE SECONDS RECIPIENT_ID".into())}
            let port=argv[3].parse::<u16>().map_err(|_|"bad port")?;
            let secs=usize_param(&argv[5],180)?;
            skin::serve(&home,&argv[2],port,&PathBuf::from(&argv[4]),&argv[6],secs as u64,32)?;
        }
        "send"=>{
            if argv.len()!=11{return Err("send CONTEXT PRIVATE_IP PORT KEYFILE RECIPIENT_ID CLAIM TARGET CHANNEL VALUE NONCE".into())}
            let port=argv[3].parse::<u16>().map_err(|_|"bad port")?;
            let value=argv[9].parse::<i32>().map_err(|_|"bad value")?;
            println!("{}",skin::client(&argv[2],port,&PathBuf::from(&argv[4]),
                &argv[5],&argv[6],&argv[7],&argv[8],value,&argv[10])?);
        }
        "repair-tail"=>{
            // Deliberately explicit, never automatic. Retain the ORIGINAL
            // incomplete journal as a durable archived file before truncation.
            let _writer=writer(&home)?;
            let result=Journal::recover_torn_tail(&home)?;
            println!("{result}");
        }
        "run"=>{
            if argv.len()!=4&&argv.len()!=6{return Err("run WORLD ITERATIONS INTERVAL_MS [INBOX KEYFILE]".into())}
            let cycles=usize_param(&argv[2],100_000)?;
            let ms=usize_param(&argv[3],100_000)?;
            let intake=if argv.len()==6 {
                Some((PathBuf::from(&argv[4]),skin::secret(&PathBuf::from(&argv[5]))?))
            }else{None};
            // Full verification once at startup. Each subsequent cycle only
            // verifies new events, including asynchronous Skin offers.
            // A fresh kernel lease is acquired per cycle; no network listener
            // is opened. Full historical replay is repeated every 64 cycles.
            let mut j={let _reader=reader(&home)?;Journal::open(&home)?};
            for i in 0..cycles{
                {
                    let _writer=writer(&home)?;
                    j.refresh()?;
                    if let Some((ref mailbox,ref key))=intake {
                        let report=inbox::ingest(&mut j,mailbox,key)?;
                        if report.moved>0 {
                            println!("CORE_MAILBOX accepted={} refused={} consumed={}",
                                report.accepted,report.refused,report.moved);
                        }
                    }
                    j.append("T")?;
                    if i%64==0{j.checked_replay()?;}
                    if i%10==0{println!("tick={} event={} head={}",j.world.cycles,j.count,j.head);}
                }
                thread::sleep(Duration::from_millis(ms as u64));
            }
            {
                let _writer=writer(&home)?;
                j.refresh()?;
                j.checked_replay()?;
            }
            println!("PASS completed finite run cycles={}",j.world.cycles);
        }
        _=>return Err("Unknown command; refusing potential remote code execution".into()),
    }
    Ok(())
}
fn main(){if let Err(e)=real_main(){err(&e)}}
