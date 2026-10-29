# Eldrid Rolf — korrigert genealogi: RustWorld → RFP → 525/Hugin

**Dato:** 2026-10-29 · **Status:** kildekodeverifisert (SOURCE), samt avgrenset ny numerisk motprøve (DEM/NEG).  
**Denne revisjonen korrigerer fremstillingen i** [tidligere 525/Hugin-integrasjonsaudit](2026-10-29_525_HUGIN_GTRCM_END_TO_END_AUDIT.md). Den eldre auditen er **ikke** en pålitelig historisk rekonstruksjon av RFP-versjonene.  
**Forfatter av denne korrigeringen:** Eldrid Rolf. **Kildehistorikk:** Martins prosjekter og korrigering 29.10; særlig Tirils selvstendige [kildekart fra 11. oktober 2026](https://github.com/martintommerstigen/GTRCM/blob/RustWorld/source/Dokumenter/RFP4/hugin_4_6/src/network/udp_listener.rs) (hennes originale notat ligger på Mac under `Documents/525-tiril-integration-2026-10-12/GTRCM-pilot-src/notes/2026-10-11_tiril_cross_program_source_map_and_protocol_audit.md`). **Tiril dokumenterte allerede 32/36/40/12-byte-inkompatibilitetene og mulige tolkefeil.** Eldrids etterfølgende isolerte tallkontroller gir et konkret vitne; de skal ikke fremstilles som den første oppdagelsen av inkompatibiliteten.

## Historien, med evidensnivå

**Separat genealogisk sammenheng:** 525 var et tidligere prosjekt/hjertebarn. At `rust_world` begynte lokalt på Greg betyr IKKE at 525 først oppsto som følge av RustWorld. Senere ble 525 koblet mot RustWorld på flere måter.

1. **Tidlig lokal verden — `rust_world`**: `source/rust_world/src/main.rs` kjører `Simulation::new(8)` og kaller `sim.tick(0.05)`; printer koherens/entropi/energi lokalt. Ingen nettverksserver i denne versjonens `main`. Den matematiske verdenen er en separat prosess på Greg.
2. **Rom og klientkontakt — `rust_world2`**: `source/rust_world2/src/server.rs` innfører Warp/WebSocket `/gtrcm` på TCP 3030, med `client_id: UUID`, `coherence`, `energy` og svar med `room_id`, `ambient_coherence`, `ambient_entropy`, `resource_flux`. Dette er et faktisk applikasjons-/nettverksgrensesnitt i kildekoden, **ikke det samme som RFP3**, og det følger etter lokalforsøkene.
3. **`relational_core`/RFP tidlig — 48 byte relasjonell melding med ekte intern `RelationalHeader`**. Kildens `RelationalHeader {node_id:u128, coherence:f32, markov_extent:f32}` er 16+4+4 = **24 byte** og den seksleddete `RelationalVector<f32>` er **24 byte**. Nettverksramme = 48 byte little-endian. Portnavn i selve koden: `RFP_FIELD_PORT=52500`, `RFP_TELEMETRY_PORT=52501`, `RFP_EXPERIMENTAL_PORT=52525`. De tilsvarende 525 Swift-filene dekoder 48 byte slik. En UDP-header i operativsystemet er en **annen header** enn `RelationalHeader` inne i applikasjonens 48 byte.
4. **RFP3 — minimal uttrykks-/perturbasjonslinje**: `RFP3/yggdrasil_rfp3/src/relational_link.rs` og `sefirot_rfp3` sender `position[3]+direction[3]+amplitude+coherence`: 8×f32=**32 byte** til `127.0.0.1:52525` over UDP. Ingen delt avsenderidentitet, global historikk, garantier for levering eller sync i denne enkle meldingen. Det er hensiktsmessig for et lokalt observatorium hvor mottakerens respons ikke skal være en kopi av avsenderens interne tilstand.
5. **`relational_core2::Perturbation`**: 9×f32=**36 byte** (det ekstra entropi-feltet). En 32-byte-mottaker som aksepterer `len>=32` vil kunne bruke den felles prefixen, men **ignorere entropi**. Det er en mulig *tolerert prefikslesning*, ikke det samme som bit-/feltforskyvningen i RFP4.
6. **RFP4 — minst to parallelle forsøksretninger**:
   - `tor_rfp4`: `frequency`, `phase`, `amplitude` = **12 byte**, en peer-tabell og UDP-reuse/hole-punch-forsøk. `compatible()` tester frekvensavstand < 0.5, men integrasjonen bak kompatibilitet står som TODO.
   - `rfp4_node` og `sefirot_rfp4`: `frequency`, `phase`, `amplitude`, `coherence`, `vector[6]` = **40 byte**, resonans-/følsomhetsfilter, fellessocket `52550`, gjenbruk av port og keepalive. Dette er forsøk på deltakernes **selektive møte** over nettverket; ikke bare «v4 er v3 + ekstra bytes».
   - Hugin 4.6 (den kopien som ligger på Greg) leser fremdeles det **36-byte** `Perturbation`-skjemaet på **samme port 52550**. Dette er en faktisk wire-semantisk konflikt mellom *bestemte* komponenter, ikke bevis på at RFP4 som forskningsretning var meningsløst.
7. **525 v3**: `GTRCMv3/525_v3/.../UDPBroadcast.swift` sender **36 byte**, første 4 er `UInt32`-ID lagt inn via `Float(bitPattern: id)`, deretter 8×f32. Det representerer en annen praktisk valgbeslutning om å bære identitetsbits ved siden av minimalperturbasjonen; det er ikke et 32-byte RFP3-frame og må ikke leses slik.
8. **Senere RFP-språk:** I historisk samtale mai 2026 fremkommer navnet **Relationing Field Protocol** og arbeid med **lagdelte headere L0–L3**, boundary descriptors og transport-agnostiske encounter-regler. Disse samtaleopplysningene er IKKE likeverdig med at kildefiler for den senere v0.2.1-spesifikasjonen er identifisert og kontrollert under denne gjennomgangen. Bruk derfor ikke `layered_headers` som om det allerede var implementert i gammel RFP3/RFP4-kode. Det har en annen designstatus.

**Viktig epistemisk skille:** Brukeren sier at bit-/headervalg hadde en praktisk kommunikasjonsgrunn. Kode dokumenterer byteoppsett og funksjon, men bestemmer ikke entydig hvilken **spesifikk tidligere teknisk begrensning** som utløste bitvalget. Ikke dikt et historisk motiv om MTU, IPv6 eller HTTP-headers uten primær dokumentasjon.

## Hva dette lærer oss om internett

- `127.0.0.1` er egen prosess/vert, ikke internett. RFP3-senderne i de leste kildene peker hit med vilje.
- `255.255.255.255` er **lokal broadcast**, ikke en global internettkanal. RFP4-node med denne destinasjonen har ikke dermed demonstrert internettkommunikasjon.
- `192.168.68.*` er privat lokalnett-adresse i hardkodede bootstrap-eksempler. Det beviser ikke offentlig reachability.
- Portgjenbruk (`SO_REUSEADDR`, `SO_REUSEPORT`) gjør ikke automatisk alle prosesser til likeverdige mottakere av alle pakker. Dette må testes operasjonelt.
- NAT-keepalive/hole punching er et teknisk *forsøk* på å få gjennom kommunikasjon, ikke i seg selv bevis på at to faktiske internett-noder allerede kan kommunisere.
- `RustWorld2`s WebSocket, RFP3 UDP-perturbasjoner, RFP4 peer-utveksling, 525 lokal Core/Skin TCP og senere RFP-språk er **forskjellige tekniske og semantiske nivåer**. De skal ikke blandes i én udifferensiert «RFP»-schema.

## Eksakt ny kontroll av Hugins lokale individuasjon (isolert, ikke et nettverksforsøk)

Hugin 4.5s `src/perception/engine.rs` gir innkomne perturbasjoner en lokalt konstruert `u128` ved å hashe f32-bits fra `direction[3]`, `amplitude`, `coherence`. Kilden dokumenterer eksplisitt «RFP v3: ingen ekte ID → vi lager lokal hash». **Posisjon og avsenderens identitet er ikke argumenter til hashfunksjonen.**

En isolert Python-implementasjon av nøyaktig samme løkke ga:
- Pakke A: `pos=(.1,.2,.3),dir=(0,1,0),amp=.25,coh=.5` → `189284834428256549294278222369751931305`.
- Pakke B: **annen posisjon** `pos=(.9,.2,.3)`, samme øvrige felter → **samme hash**.
- Pakke C: samme som A, men `coh=.51` → `189284834428256549294173861124048656029` (**annen hash**).

Dette viser ikke sann **kryptografisk kollisjon**; det viser **med hensikt utelatt skillevariabel** og at dynamisk responsendring endrer den beregnede «nodeidentiteten». Hashen er en lokal *persepsjons-/visningsnøkkel*, ikke nødvendigvis en stabil avsender-ID eller operasjonell individuasjonskontinuitet. Hvis vi erstatter den med avsender-ID, taper vi et interessant forsøk på intern rekonstruksjon; hvis vi opphøyer den til ontologisk identitet, gjør vi like alvorlig feil.

**Ny nøkkelinnsikt:** skill mellom (i) teknisk kildeproveniens, (ii) lokal respons som faktisk mottas, og (iii) den delindividuasjonen mottakeren kan videreføre. Ingen av disse er automatisk samme relasjon. Header kan bære (i) uten å bestemme (iii).

## Korrigering av tidligere Eldrid-audit og teknisk retning

Forrige rapport behandlet pakkemismatch primært som «protokollfeil» og foreslo én ny universell RFP vNext-header. Det var **for sterkt**:

- **SANT:** Hvis nettopp `rfp4_node` 40B sendes direkte til nettopp Hugin 4.6 36B-lytter, leses `coherence` fra `vector[3]`. Senderen setter `vector[3]=0.0`; feltmotorens `coherence*(1-entropy)` blir derfor 0. Dette er et ekte interoperabilitetsmoteksempel for den konkrete ruten, først identifisert i form av skjema-konflikt av Tiril og tallfestet av Eldrid.
- **IKKE GENERELT SANT:** RFP3/4 skulle alle produsere ett og samme nytt standardformat, eller at enhver generasjonsforskjell må bygges bort. Den historiske 48B-headeren og RFP3s headerløse perturbasjon var forskjellige, men meningsfulle forsøk.
- **ANBEFALT:** Bevar de historiske kodene og erklær *eksplisitte broer for eksakte avsender-/mottakerpar* som faktisk skal forbindes; ingen automatisk tolkning ut fra «samme port» og ingen endring av originalens betydning.
- **AKSEPTTEST:** To kompilerte, bevarte implementasjoner produserer samme fysiske innhold gjennom deklarert adapter, med negative tester ved feil bitbredde, bytesekvens, endianness, og semantikk. Test lokale RFP3-strømmer først; deretter to maskiner på LAN; deretter faktisk offentlig rute/NAT. Test tap/omordning uten å gjøre RFP til state-sync.
- **Hugin fortsatt rent observatorium.** Godt observert uttrykk er ikke en kommando til avsenderens Core. RustWorld-noder kan eksistere uten Hugin. 525/Core/Skin eier egen intern videreføring, og bare Skin kommuniserer med Core.
- **525 og RustWorld har ulik, men sammenkoblet prosjektgenealogi:** 525 startet som selvstendig prosjekt; den lokale RustWorld-prosessen fikk senere nettverks-/verdenskontakter. Ingen av dem skal slette den andres historikk.

## Primærkildepekere

- [RustWorld branch README](https://github.com/martintommerstigen/GTRCM/blob/RustWorld/README.md)
- [RustWorld branch OVERSIKT](https://github.com/martintommerstigen/GTRCM/blob/RustWorld/OVERSIKT.md)
- [Opprinnelig RelationalHeader / 48B](https://github.com/martintommerstigen/GTRCM/blob/RustWorld/source/Dokumenter/relational_core/src/network.rs)
- [RFP3 Yggdrasil-sender / 32B](https://github.com/martintommerstigen/GTRCM/blob/RustWorld/source/Dokumenter/RFP3/yggdrasil_rfp3/src/relational_link.rs)
- [Hugin 4.5s lokale individuasjons-hash](https://github.com/martintommerstigen/GTRCM/blob/RustWorld/source/Dokumenter/RFP3/hugin_4_5/src/perception/engine.rs)
- [Tor RFP4-socket / 12B](https://github.com/martintommerstigen/GTRCM/blob/RustWorld/source/Dokumenter/RFP4/tor_rfp4/src/network.rs)
- [RFP4-node / 40B](https://github.com/martintommerstigen/GTRCM/blob/RustWorld/source/Dokumenter/RFP4/rfp4_node/src/packet.rs)
- [Hugin 4.6 / 36B](https://github.com/martintommerstigen/GTRCM/blob/RustWorld/source/Dokumenter/RFP4/hugin_4_6/src/network/udp_listener.rs)
- [rust_world2 WebSocket](https://github.com/martintommerstigen/GTRCM/blob/RustWorld/source/rust_world2/src/server.rs)
- [525 v3 Swift UDP og 48B under GTRCM](https://github.com/martintommerstigen/GTRCM/tree/RustWorld/source/Dokumenter)

## Neste arbeid (ingen produksjonskode nå)

1. Behold de historiske RFP3/RFP4-implementasjonene som **adskilte, etterprøvbare experimentfamilier**.
2. Lag en **protokollgenealogi og kompatibilitetsmatrise**, ikke én falsk kronologisk universell spesifikasjon.
3. Utled observerbare konsekvenser av (A) 48B kildeheader, (B) 32B headerløs perturbasjon, (C) 12B frekvensrespons, (D) 40B vektorresonans **med samme Core**.
4. Bevar den sterke gjenoppdagelsen: et transporthode kan formidle *hvor en melding kommer fra*, men et observerende system må selv differensiere *hva som ble virksomt*. Dette er et forskningsspørsmål om individuert delhet, ikke bare nettverksfeilsøking.
5. Kjør ingen live internett-/broadcasttest før adresser, tillatelser og testgrenser er gjennomgått; ingen automatisk skade på eksisterende 525 eller Hugin.

**Status:** Kildehistoriens faktiske åpenhet er eksplisitt beholdt. Ingen full end-to-end-verifikasjon; ingen påstand om at internettdistribusjon allerede virker. Eldrid, 2026-10-29.
