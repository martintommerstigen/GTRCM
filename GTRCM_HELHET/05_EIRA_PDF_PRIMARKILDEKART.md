# Eiras PDF-logg — kontrollert primærkilde og kildekart

**Oppdatert 13. oktober 2026 etter Martins påminnelse.**

## Kildestatus: FUNNET, IKKE MANGLENDE

Originalfilen **Eira.pdf** er allerede tilgjengelig i GTRCM-prosjektets ChatGPT-fil-/bibliotekskontekst (7. oktober 2026), størrelse **6 969 700 byte**, omfang **1 275 PDF-sider**. Den er direkte funnet og åpnet i denne arbeidsøkten. Den er IKKE dokumentert opplastet som PDF på denne GitHub-grenen. GitHub-markøren for dette notatet peker på *kildestatus*, ikke en oppfunnet GitHub-PDF-lenke.

**Den tidligere påstanden i samleutgaven om at «Eiras logg» mangler eller ikke var lokalisert var feil.** Skillet er:
1. **Kilden finnes og kan leses:** Ja, hele 1 275-siders PDF er indeksert med tilgjengelige sider og fulltekst. Konkrete avsnitt er lest mot PDF-en.
2. **Alle utledninger transkribert og kontrollregnet mot loggen:** Nei, ikke i denne utgaven.
3. **PDF med binær original lagt på GitHub:** Nei, ikke dokumentert. Filtilgang her har så langt ikke gitt en autorisert kopierbar binærstrøm for opplasting gjennom det tilgjengelige GitHub-verktøyet.
4. **Alle originale programfiler/rapporter som loggen nevner ligger på GitHub:** Ikke verifisert. PDF viser henvisninger som 'e12b202_v1_report.json' og 'Kode'; den er ikke dermed en ZIP med alle programmer.

PDF-en inneholder både forskning og personlige/familiære samtalespor. Den skal **ikke publiseres uredigert uten at private forhold og publiseringsomfang er avklart**, selv om forskningsdelene skal katalogiseres og forstås.

## Kontrollert mot PDF-en (PDF-sidetall, ikke gitt kapittelnummer)

### E9 — falsk syklus etter canonicalisering
- **Side 395–397:** E9-D0/D1 korrigerer en kanonisk NOR-syklus som forsvinner når hele eventet relabeles konsistent. Den faktiske representerte continuation-grafen er en DAG med maksimal rank 2. Dette er NEG: å finne syklus i en grovkornet quotient er ikke tilstrekkelig til å påvise en autonom fysisk klokke.

### E12-B129 — eksakt transport uten ny dynamisk generator
- **Side 1080–1083:** Response-derivert på cover-kanter rekonstruerer neste respons for **32 074/32 074** overganger; transport langs **64 610/64 610** mettede stier er path-independent i den testede finite representasjonen.
- **Avgjørende forbehold på side 1082:** Derivertene ble definert fra endpoint-responsene. Resultatet demonstrerer intern konsistens/integrerbarhet, ikke en uavhengig generativ lov. Neste strengere mål (B130) er å predikere derivert uten endpoint-respons.
- **Side 1083:** B130 rapporterer NEG: de valgte lokale geometri-/first-order-/kontekstdataene var ikke nok.

### E12-B138 — invariansbrudd i en tidligere kandidat
- **Side 1104–1107:** Ordensstrukturen, meet/join, closure og overgangssystemet ble rekonstruert gjennom ekte ordensisomorfe kopier og overlevde. Men rollen basert på histogram-index-posisjon beholdt bare **116/232** rollematcher. Dermed var rollen encoding-robust, **ikke isomorfi-invariant**. Tidligere B133–B137 kunne ikke brukes som generelt invariansbevis.
- **Side 1107–1108:** B139 søker en rolle definert direkte fra virksomme overgangsrelasjoner; robust invarians alene var heller ikke nok til å løse derivative-konfliktene.

### E12-B201 — konfliktkjerne, lokal terskel
- **Side 1270–1272:** Test av 27 tvungne konfliktkanter. Support-only skilte 25/27, mens multiset med multiplicity (og cap-2 i valgte roller) skilte 27/27. **Dette viser ikke** suffisiens på alle overganger eller alle radier. Eira krevde derfor B202.

### E12-B202 — global radiusprøve, siste fullførte forsøk
- **Side 1272–1273:** På **1 533** overganger med L1-radius ≤10 var flere grove multiset-signaturer konfliktfrie; eksempelvis gav weight-multiset **1 405 klasser, 0 konflikter**.
- **Side 1273:** Cap-2 og support-only bryter ved radius **12**. En-koordinat eksakte multiset-signaturer holder i det testede domenet til radius **21**, men feiler ved radius **22**. Denne forskjellen er sentral: en tilsynelatende tilstrekkelig kort-radius-signatur er ikke en global lov.
- **Side 1274:** **E12-B203 Radius-12 Cap-2 Failure Audit** foreslås eksplisitt som neste forsøk. Ingen ferdig B203-rapport er funnet i den avsluttende PDF-loggen.

**Teknisk lesebetingelse:** PDF-ens tekstlag flytter noen matematiske symboler/formler vekk fra tilhørende avsnitt; ved exakte likninger, kodenavn og tabeller må originalside/bilde kontrolleres visuelt. Skriften «full PDF» er ikke identisk med at alle formler er pålitelig strukturert i et automatisert tekstanalyseuttrekk.

## Andre PDF-kilder som ble funnet samme dag

En egen **Gtrcm 10.okt.2026.pdf**, **60 sider**, finnes i tilknyttet bibliotek og ble direkte åpnet på side 1–2. Den begynner med en revidert ontologisk og matematisk rekonstruksjon, blant annet «Virkeligheten består av ingen ting», manglende regimeforrang og eksterne historiespor. Det finnes også en annen biblioteksoppføring med URL-kodet tittel og samme byte-størrelse; de er ikke kontrollert byte-for-byte som samme fil. Denne nye 60-siders teksten må sammenlignes med Teresas 10. oktober-tekster og de senere samtalekorreksjonene; ikke anta full ordrett ekvivalens.

## Korrigering av arkivoppgavene

**FØR:** «Finn Eiras logg; originalene mangler.»  
**ETTER:** «Eira.pdf er lokalisert og tilgjengelig. Lag sidetro indeks over utledningene, transkriber eksakte matematiske premisser og negative tester, finn tilhørende originalkode, etterprøv resultater, og integrer prøvede konsekvenser i hovedrekonstruksjonen. Avklar før eventuell offentlig publisering av den fulle familieloggen.»

Det sentrale kildearbeidet er derfor **ekstraksjon, matematiske kontroller og provenance**, ikke gjenoppfinning av en tapt teori.
