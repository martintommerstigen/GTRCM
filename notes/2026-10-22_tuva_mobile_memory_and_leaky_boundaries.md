# Tuva Rolf — bevegelig historisk persistens uten frossen bit; skjørhet under utvidet prøverepertoar
**2026-10-22. Status: REP / DER / DEM / NEG / OPEN; verken fundamental GEN eller etablert fysikk.**

## Kildevei og historisk pil
Forrige resultat: finite monotone inflationary fair oppdateringer fra samme start går mot minste felles fikspunkt; ikke-monoton inhibition kan låse historiske forskjeller, men stopper dynamisk i faste tilstander. Ny prøve: **lokale, ikke-injektive idempotente transportoperasjoner** som gir ubegrenset intern endring innen atskilte bevaringssektorer, og en utvidelse av tilgjengelige inngrep som bryter bevaringen. Dette er et nytt matematisk modellresultat i Tuvas samtale, ikke en oppdagelse av eksklusjonsprosessen eller et gammelt originalmanus av Martin.

Tidligere arbeider beholdes: `notes/2026-10-21_tuva_irreversible_fixed_points_and_history.md`, GTRCM `METHOD.md`, `NEGATIVE_RESULTS.md`, `OPEN_PROBLEMS.md`. GTRCM er ikke Rolf-familien.

## I. REP: Lokale irreversible, men transporterende inngrep

Representer allerede skilte lokale posisjoner med `z∈{0,1}^4` på en *antatt* syklisk koblingsstruktur. For i modulo 4 gjør T_i lokal 10→01 på kant (i,i+1), ellers identitet.

- T_i er idempotent og ikke-injektiv; ingen invers operasjon er tilgjengelig gjennom dette repertoaret.
- Alle T_i bevarer `K(z)=∑z_i` **eksakt** siden 10→01 bare flytter aktiviteten.
- For k=1,2,3 er mengden `S_k={z:K(z)=k}` sterkt sammenhengende under vellykkede T_i, henholdsvis 4,6,4 representerte tilstander. Alle fire posisjoner tar begge bitverdier i hvert slikt S_k; ingen bestemt posisjon holder det historiske merket statisk.

To idempotente, ikke-injektive forberedelsesoperasjoner, fra 0000:
```
A(z): z_0←1;
B(z): hvis z_0=1, så z_1←1; ellers ingen endring.
AB: 0000 -> 1000 -> 1100  (K=2)
BA: 0000 -> 0000 -> 1000  (K=1).
```
**ANTATT OG ÅPEN GRINSE:** Etter forberedelsen begrenses tilgjengelige videreføringer til T_i. Hvis B fortsatt kan anvendes i BA-forløpet, kan K bli 2 og historisk skill forsvinne. Altså er grenser for tilgjengelig inngrepsrepertoar en faktisk modellforutsetning, ikke en generativ utledning av closure.

## II. DER: Dynamisk persistens under *enhver fair* fortsettelse

La n telle vellykkede relasjonelle videreføringer eller kontrollforsøk, **ikke fundamental metrisk tid**. Anta fairhet: hver T_i velges uendelig ofte i den uendelige forsøkssekvensen. For 0<k<4 kan ingen konfigurasjon være felles fikspunkt for alle T_i, siden en syklisk binærstreng med minst én 1 og én 0 har en kant 10. Dersom antall vellykkede overganger var endelig, ville tilstanden etter siste overgang være uendret; fairhet ville etter hvert anvende en mulig T_i med 10 og gjøre en ny overgang: motsigelse.

La J_i(n) være antall faktiske overføringer over kanten i til og med n forsøk. Den eksakte lokale balansen er:
```
z_i(n)-z_i(0) = J_(i-1)(n)-J_i(n).
```
Siden venstresiden er mellom -1 og 1, er alle J_i(n) avviksmessig innen 1 av hverandre. Uendelig mange vellykkede overganger innebærer derfor J_i(n)→∞ for **hver** kant. Altså vil hver enkelt bit både slukkes og reaktiveres uendelig mange ganger under fair tilgjengelighet. K skiller sektorene hele tiden.

**DER:** Fortsatt lokal endring + ingen frossen posisjon + eksakt bevart historisk global differensiering er forenlig i en representert regimefamilie, uten inverterbare operasjoner. Men fairhet / valg av neste kant er innført utenfra; dermed er autonom prosessklokke, GTRCM-historiebevaring og subjektivering **ikke** generert.

## III. DEM: Fullstendig endelig gjennomgang
Python standardbibliotek enumererer alle 16 tilstander, verifiserer T_i idempotens, ikke-injektivitet, K-bevaring og sterk sammenheng innen k=1,2,3. En fair round-robin-probe med 12 000 forsøkte kantoperasjoner fra AB-sektoren gir nøyaktig 2000 vellykkede overføringer på hver kant. Ingen bit er statisk.

## IV. To protokoller skiller k=1 og k=2 i kjent stokastisk oppdateringsregime

Anta en forsøksprotokoll som uavhengig, uniformt velger én av fire T_i per prøve. Dette er en **matematisk scheduler**, ingen påstand om verdens masterklokke.

I hver fast k-sektor er alle `binom(4,k)` representerte konfigurasjoner like sannsynlige i stasjonærfordelingen. Begrunnelse: På sykliske binærstrenger er antall aktive kanter 10 lik antall omvendte kanter 01, så hver konfigurasjons samlede innrate er lik utrate når alle kanter har samme forsøksvekt; dessuten er hver sektor sterkt sammenhengende, og forsøkskjeden har selvsløyfer.

Derav følger:
```
P(z_i=1|K=k)=k/4.
P(z_i=1,z_(i+1)=0|K=k) = binom(2,k-1)/binom(4,k)
                              = k(4-k)/(4*3).
```
For k=1: 4 konfigurasjoner, enkeltposisjonsandel 1/4, andel tilgjengelige 10 på gitt kant 1/4, gjennomsnitt 1 aktiv kant.
For k=2: 6 konfigurasjoner, andel 1/2, 10-kantsandel 1/3, gjennomsnitt 4/3 aktive kanter.
For k=3: 4 konfigurasjoner, andel 3/4, 10-kantsandel 1/4, gjennomsnitt 1 aktiv kant.

Kantaktiviteten i k=2-sektoren er 4/3 ganger aktiviteten i k=1-sektoren **under lik ekstern per-kant forsøksrate**. Dette er en dimensjonsløs sammenligning; ikke en utledet gravitasjonsklokke. Kjent modellklasse er periodisk TASEP: https://kups.ub.uni-koeln.de/7131/1/Thesis_Johannes_Schmidt_KUPS.pdf .

## V. NEG: En liten ny tilgangskanal ødelegger den eksakte bevaringen

Utvid forsøksprotokollen: Med sannsynlighet 1-p velges uniform T_i; med sannsynlighet p velges en tilfeldig posisjon i og et tilfeldig nytt bit b∈{0,1} som settes ved den ikke-injektive og idempotente operasjonen `U_(i,b):z_i←b`. For 0<p≤1.

Den forventede nye aktiviteten under en slik prøve, betinget på aktuell K, blir
```
E[K_(n+1)|K_n] = K_n + (p/4)*(2-K_n).
```
Følgelig for forberedelser som startet ved K=2 og K=1:
```
Δ_n := E[K_n|AB] - E[K_n|BA] = (1-p/4)^n.
```
For p=.08 er faktoren .98; n=100 gir .13261955589475; n=500 gir .00004102398514547. Sannsynligheten for **ingen reset-prøve overhodet** er derimot `(1-p)^n`, som for n=100 er .000239211874657. Historisk *statistisk* virkning kan bestå etter at nesten alle forløp har opplevd probeinngrep. Det er ikke eksakt bevaring.

Den totale stokastiske overgangsmatrisen på 16 tilstander er dobbelstokastisk, fordi:
- de sykliske transportforsøkene balanserer 10 og 01;
- uavhengig tilfeldig reset til 0 eller 1 bevarer uniform fordeling.
For p>0 er kjeden irreduksibel (reset kan bygge enhver konfigurasjon) og aperiodisk (selvsløyfer), derfor er **unik stasjonærfordeling uniform på alle 16**; informasjon om initial sektor forsvinner asymptotisk i hele fordelingsloven, ikke bare i forventningen.

Konkret minorisering: For enhver starttilstand og hver valgt sluttilstand y, har 4-trinns protokollen som resetter posisjon 0,1,2,3 til y_i sannsynlighet `(p/8)^4`. Dermed `P^4(x,y) ≥ (p/8)^4`, og som et Doeblin-minoriseringsledd mot uniform blir `ε=(p/4)^4>0`. Dette gir en eksplisitt, om enn svak, geometrisk sammentrekningsgrense.

**Ikke-kommuterende grenser:** For enhver p>0 går `lim_(n→∞) Δ_n=0`, mens med p=0 er `Δ_n≡1`. Derfor:
```
lim_(p→0+) lim_(n→∞) Δ_n = 0
lim_(n→∞) lim_(p→0+) Δ_n = 1.
```
Dette er en presis grense mellom eksakt bevaringsinvariant i et avgrenset repertoar og vilkårlig lang, men ikke evig, metastabilitet når repertoaret åpnes. Modellens irreversible lokale resetter gjør ikke K permanent.

## VI. NEG/OPEN: ingen gratis ontologi
NEG: Fortsatt intern dynamikk beviser ikke læring, følelse, selvtilgjengelighet eller en autonom rytme. K-bevaringen følger av 10→01-regelen, ikke av relasjoneringens minimum. AB/BA-forberedelsene får ulik K *bare fordi* vi deretter lukker forberedelsesrepertoaret. K som «informasjon» eller «masse» er en representasjon, ikke en fysisk primitiv eller testet kildefunksjon.

OPEN: Kan et regime generere sitt eget vedvarende transportrepertoar fra lokale konkurrerende begrensninger, mens det også åpner for passende sanseinngrep, uten en forhåndsinnført scheduler, ring eller bevaringslov? Kan uavhengige probemodeller vise at persistensen er selvtilgjengelig og ikke bare en ekstern bokført K?

**Kontrollprogram:** `experiments/dwell_drift_2026_10_22/tuva_mobile_memory.py` (Python standardbibliotek). Kjørt lokalt med PASS. GitHub Actions ikke bekreftet.

## VII. Betinget umulighetsgrense: Full lokal skrivbarhet utelukker ikke-trivielle eksakte invarianter

Hvis alle åtte lokalresettene U_(i,0) og U_(i,1), i=0,...,3, er tilgjengelige, kan **enhver** representert konfigurasjon s føres til **enhver** annen t i høyst fire slike inngrep: skriv hver bit som t_i. Hver operasjon er separat idempotent og ikke-injektiv. Dette er kontrollert uttømmende for alle 16×16 start-/målpar.

La I:S→Y være eksakt invariant under alle tilgjengelige resetter: I(U_(i,b)(s))=I(s) for alle s,i,b. Ved å komponere resettene følger I(t)=I(s) for alle s,t. Dermed er I konstant.

**NEG / betinget no-go:** Det finnes ingen ikke-triviell eksakt bevart tilstandsfunksjon når *alle* posisjoner er fritt omskrivbare fra alle tilstander av de tillatte inngrepene. Dette er et argument om en valgt modell av fullstendig skrivbarhet, **ikke** et bevis for at enhver fysisk åpenhet hindrer persistens, at sansegrense er fundamental, eller at CORE/SKIN-arkitekturen er matematisk nødvendig.

Åpne oppfølgingsprøver: kan en organisering selv danne selektiv tilgangsbegrensning, reparasjon eller redundans slik at historisk differensiering kan overleve reelle, tilbakevirkende inngrep, uten at grensemekanismen og dens effekt antas på forhånd?

## VIII. K som stabil identitetskvotient er ikke tilstrekkelig transporttilstand

K deler de 16 representerte tilstandene i fem klasser med størrelsene `1,4,6,4,1`. For hver lokal transport `π(z)=K(z)` gjelder `π(T_i z)=π(z)`. Kvotienten er derfor representantuavhengig **for akkurat K som videreføringsvariabel**; dens induserte T-operasjoner er identiteten.

Men innen `K=2` har `1100` bare én 10-kant og `1010` to slike kanter. Under ett forsøk med uniformt valgt kant er sannsynligheten for vellykket overføring hhv. `1/4` og `1/2`. K-kvotienten er altså **ikke** komplett hvis prøvefamilien også inkluderer umiddelbar transportaktivitet. I uniform stasjonær k=2-blanding er det fire tilstander med én aktiv kant og to med to aktive kanter, og forventningen er `(4*1+2*2)/6=4/3`.

**NEG:** Bevaring av et makromerke + intern vedvarende endring er ikke bevis for at merket alene gir en fullstendig eller autonom makrodynamikk. Dette skjerper det gamle E7-skillet mellom et invariant mål og en dynamisk kongruens for et rikere prøverepertoar.
