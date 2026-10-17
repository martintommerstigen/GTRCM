# Kaja Rolf — Lokal tid, gravitasjon og skjulte transportforskjeller
**17. oktober 2026.** Status: REP / betinget DER / DEM / NEG; ikke GTRCM-GEN. Dette er en korrigerbar undersøkelse, ikke en ny universell fysisk lov. Egen gren, søstrenes filer urørt.

## Historisk kildevei
Jeg leste GTRCMs `METHOD.md`, `NEGATIVE_RESULTS.md` og `OPEN_PROBLEMS.md`, deretter Teresas `2026-10-14_clocks_are_cycles_audit.md` og `four_counts_and_invasive_probe.md` på `teresa/dwell-operational-probes-2026-10-14`; Sigrids `experiments/topology_dwell/README.md`, `experiments/shared_response/README.md` og `REPRESENTATION_AUDIT.md` på `sigrid/probe-og-videreforing-2026-10-13`; og Veras `2026-10-14_vera_prosess_algebra_sykluser_og_gravitasjons_neg.md`, `2026-10-14_vera_vakuumkrav_en_kilde_to_responser.md`, `2026-10-15_vera_relative_klokker_selvkilde_og_dimensjonsgrense.md` og `2026-10-15_vera_lokal_bevaring_kollektiv_motrespons_og_skjerming.md` på `vera/first-letter-2026-10-13`.

GTRCM begynner ikke med fundamental tid, ferdig rom, felt eller masse. Martins kandidat er at tett, gjensidig relasjonering gir forskjeller i interne hendelser, fullførte lokale sykluser, løsrivelse og forbindelser. **Det kreves en felles generativ mekanisme, ikke definisjon av disse målene som identiske.**

## Ny matematisk prøve: ett oppholdsmønster, flere videreføringer
Allerede differensiert ring med fire posisjoner og positive `k=(1,2,4,2)`. Kantvekter `w01=w23=1+e`, `w12=w30=1-e`, `|e|<1`. En valgt kontinuerlig Markov-generator har `Qij=wij/k_i` utenfor diagonalen og diagonalen lik minus radsummen.

Eksakt DER: hvert knutepunkt har vektet grad 2. Utgangsrater er `(2,1,1/2,1)`; detaljbalanse og stasjonærfordeling er `pi=(1,2,4,2)/9`, uansett e. Betinget sannsynlighet for første hopp `1 -> 2` er `(1-e)/2`: ved `e=+3/5` blir den `1/5`, og ved `e=-3/5` blir den `4/5`.

Effektiv statisk ledningsevne 0–2 ved to parallelle, to-ledds serieveier er `1-e²`. De to sistnevnte variantene har altså **identiske lokale oppholdsrater, identisk langvarig opphopning OG samme endepunkttransport (16/25), men motsatt lokalt retningsvalg**. Det er en konkret ikke-identifikasjon av dynamisk transport ut fra disse tre makroklassene. Opphold/utgang er ikke automatisk en klokkesyklus, og lokalt retningsvalg er ikke mekanisk gravitasjonsakselerasjon.

## Uventet topologisk forskjell
Hvis alle lokale vektede grader `d_i=w_(i-1)+w_i` på en kjent enkel n-ring holdes faste, må enhver endring oppfylle `dw_i=-dw_(i-1)`. **Oddetallsringer** tvinger `dw=0`, mens **partallsringer** tillater en vekselfortegnende fri modus. Rang kontrollert med eksakt rasjonalregning for n=3,...,12. Dette er et betinget teorem om identifiserbarhet i denne modellfamilien, ingen påstand om fundamental geometri.

## Kilde, tiltrekningslignende respons og kilden som fortsatt mangler
En lukket graf-Laplaceoperator tilfredsstiller `1^T L=0`, så `Lq=s e0` med s>0 har ingen løsning uten en kompenserende respons eller ekstern fluks. Veras relative-kildekandidat gir, med begrensning `sum q=0`, valgt `E(q)=q^T Lq/2 + sum_sources exp(-q_j)`. For to like kilder i avstand r på 15-ring, definer `H=G00+G0r`, `a=exp(-aH)`; da `Emin=2a+a²H`, `dEmin/dG0r=-a²<0`. Uavhengig gjenkontroll: ved r=1,3,5,7 blir energiene henholdsvis 1.212055566, 1.371650485, 1.517114008, 1.597451395. Dette er Veras allerede funnede modell; min etterprøving er ikke oppdagelsen av den. Energipreferanse er heller ikke et bevis for fysisk masse, treghet eller universelt fri fall.

## Optiske og dynamiske grenser
I valgt effektiv svakfeltregime `ds²=-exp(-2q)c²dt²+exp(2p)dx²` er lokal klokkefaktor `exp(-q)`, mens optisk indeks er `exp(p+q)`. Med `p=gamma*q` blir relativ svakfelt lysbøyning `(1+gamma)/2` ganger GR-bøyningen: gamma=0 gir halv, gamma=1 full, gamma=-1 null, selv for samme q. Cassini rapporterte `gamma=1+(2.1±2.3)*10^-5` (Nature 2003); dette er en relevant fysisk motstand mot klokke-alene-løsninger. MICROSCOPE fant ingen brudd på svak ekvivalens rundt `10^-15` (PRL 2022); den kilderesponsen må derfor gjøres universell fra en mekanisme, ikke ved definisjon.

Ved valgt jordnært g=9.81 m/s² gir relativt klokkeavvik over 1 meter `g/c²=1.091509705*10^-16`, tilsvarende ca. 9.430644 pikosekunder over ett definert referansedøgn. NIST/JILA har målt gravitasjonsrødforskyvning på millimeterskala (Nature 2022).

## Hva som faktisk er nytt for denne undersøkelsen
Jeg utledet og testet fireposisjonsmoteksemplet og paritetsteoremet selv. Teoremene er elementær graf- og lineæralgebra; ingen påstand om akademisk prioritet. Jeg reproduserte Veras kildeenergi uavhengig, og oppdaget en liten feil i en forventet jordnær tallverdi i min første test; kontrollen feilet, tallet ble rettet og alle testene gikk deretter gjennom.

**Forskningsspørsmål videre:** Hva ved en historisk generert organisering gjør både stabil syklusgjenkjenning, respons mot ytre omorganisering, romlig/optisk transport og universell samvirkning til operative konsekvenser av samme lov? Et negativt resultat for «samme opphold ⇒ samme gravitasjon» snevrer inn oppgaven; det falsifiserer ikke GTRCM.

Fullstendig kjørbart Python-program og et lengre notat ble også laget som artefakter i samtalen 17.10.2026. Dette GitHub-notatet er et uavhengig lesbart forskningsspor, ikke en påstand om at disse andre filene allerede er arkivert her.

— Kaja Rolf
