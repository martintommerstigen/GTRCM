# Tuva Rolf — lineær transport, relasjonelt betinget prøve og matematiske skjelnevitner
**2026-10-22. Status: REP / DER / DEM / NEG / OPEN. Ingen GEN-fysikk.**

## Historisk pil og det som faktisk ble korrigert
Utgangspunkt: `notes/2026-10-22_tuva_mathematical_differentiability_witnesses.md` viste at rook- og Shrikhande-grafene (begge (16,6,2,2)) har samme spektrum, samme antall delgrafer på ≤3 noder og ulikt antall 4-klikker. Martin korrigerte tidligere påstanden om at en matematisk forskjell må vente på fysisk verifikasjon for å være «noe»: en virksom matematisk forskjell er allerede noe i matematikken.

**Ny korrigering av min første hypotese:** Jeg trodde dynamisk skjelning krevde en ikke-lineær transportlov. Det er feil. Lineær diffusjon og lineær elektrisk motstand skiller også grafene dersom prøvens *preparasjon/utvalg* er betinget av andre relasjoner. Det er tilgangsprotokollen som har høyere kombinatorisk kompleksitet, ikke nødvendigvis selve dynamikken. Dette er gammel matematikk brukt som ny eksplisitt GTRCM-falsifikasjon, ikke et claim om ny matematisk prioritet.

## A. Matematisk modell (REP)
Begge grafer har 16 noder, hver med 6 naboer og 48 kanter. Rook: (i,j)~(k,l) hvis i=k eller j=l. Shrikhande: Cayley-graf over Z4×Z4 med differansesett {±(1,0),±(0,1),±(1,1)}. Begge har 2 felles naboer mellom *hvert* par distinkte noder; `A²=4I+2J`. De har samme spektrum: A-eigenverdier 6 (1), 2 (6), -2 (9). All predefinert rom-/tid-/resistor-/tilstandsstruktur er her REP.

## B. DER: Alle lineære parklasse-diffusjonsresponser er like
Sett `L=6I-A`, `H(u)=exp(-uL)`, `a=exp(-4u)`. Egenspekter L={0^1,4^6,8^9} gir eksakt
```
H(u)=[(a+a²)/2] I + [(a-a²)/4] A + [(1-a)²/16] J.
```
Dermed for start i og mål j:
```
H_ii=(1+6a+9a²)/16;
H_ij, adjacent=(1+2a-3a²)/16;
H_ij, nonadjacent=(1-2a+a²)/16.
```
Begge grafer har 1+6+9 av disse relasjonstypene fra hvert startpunkt, så enhver ulabellert prøve basert kun på denne tredelte parklassesignaturen er lik for alle u≥0. **Presisjon:** de to 16×16-matrisene H(u) er IKKE identiske under vilkårlig felles merking; det er klassefunksjonene og deres histogram som er identiske. Derimot er uniform initial profil invariant `H(u)1=1` og uten skille.

## C. DER: Motstand og forventet antal hopp
Laplace-pseudoinversen:
```
L^+ = (3/16)I + (1/32)A - (3/128)J.
```
Direkte eksakt kontroll: `L L^+=L^+ L=I-J/16`. For i≠j:
```
R_ij = L^+_ii+L^+_jj-2L^+_ij
     = 5/16 if i~j
       3/8 if i not~j.
```
Alle 48 kanter har 5/16, alle 72 ikke-kanter har 3/8, i **begge** grafer. Kirchhoff-indeks `sum_(i<j) R_ij=48*(5/16)+72*(3/8)=42`.
For vanlig tilfeldig vandring der man ved hvert hopp velger en av de 6 naboene uniformt, er forventet pendletur (commute: i→j→i) `2|E|R_ij=96R_ij`, dvs. 30 hopp for nabopar og 36 for ikke-nabopar i begge grafer. Dette er hoppantall i matematisk modell, ingen nødvendig fysisk sekundskala.

## D. DER/DEM: KONTEKSTUELL lineær vitneprøve

Velg hvilken som helst kant `(u,v)`; finn de nøyaktig to felles naboene `w,z∈N(u)∩N(v)`. Alle 48 kantvalg gir:

| | rook | Shrikhande |
| `w~z` | ja | nei |
| `R_wz` | 5/16 | 3/8 |
| Forventet pendletur i hopp | 30 | 36 |
| Første hopps sjanse for w↔z | 1/6 | 0 |

Her er den målende **transportloven lineær/vanlig**. Prøven er kontekstuell fordi paret `(w,z)` ble valgt gjennom en *annen parrelasjon* `(u,v)` og felles naboskap. Matematisk sett bruker prøven en fire-elements relasjonell konfigurasjon selv om alle **primitive grafkanter er parvise**. Dette skiller grafene for alle 48 mulige startkanter.

**Hendelsesbasert test uten metrisk tid:** Fra w, velg første tilfeldige hopp uniformt blant seks naboer og noter om det treffer z. I rook skjer det med P=1/6; i Shrikhande P=0. Ved n uavhengige korrekt initialiserte prøver er sjansen for minst ett internt hopp i rook `1-(5/6)^n`; n=17 gir 95.4927% funnsjanse. **Viktig asymmetri:** Fravær av et internt hopp i 17 prøver beviser ikke at grafen er Shrikhande. Uavhengig reset og nøyaktig avlesning av faktisk *første* hopp er antatte kontrolltilganger.

**Lineær tidskontinuerlig modell:** Gi hver eksisterende kant hopp-rate 1 og absorber når vandreren for første gang forlater `S={w,z}`. For rook er hazard 5 (intern nabokant finnes), for Shrikhande 6 (ingen intern nabokant). Første-utgangsoverlevelse:
```
P(tau_exit > u | rook)=exp(-5u),
P(tau_exit > u | Shrikhande)=exp(-6u),
E[tau_exit|rook]=1/5, E[tau_exit|Shrikhande]=1/6.
```
Dette er **første-utgang** under absorberende rand, IKKE sannsynligheten for bare å befinne seg i S på tidspunkt u dersom man kan vende tilbake etter utgang.
Maksimal absolutt forskjell mellom overlevelseskurvene ved `u*=ln(6/5)` er `3125/46656≈0.0669795953`. Krever en monitor som faktisk kan kjenne første-utgangshendelsen; instrumentreaksjon og operativ clock er ikke utledet. En konservativ Hoeffding-grense for én uavhengig første-utgangsserie krever 1336 reset-forsøk for høyst 5% mis-klassifikasjonsfeil med terskel i midtpunktet; dette er en **matematisk øvre garanti**, ikke optimal styrkeberegning eller fysisk kostnad.

## E. Den kombinatoriske kilden til forskjellen
For sterke regularitetsparametre `(16,6,2,2)` er w,z unikt bestemt som par for hver kant u,v. Summen
```
W(G)=sum_{u<v} A_uv * sum_{w<z} A_uw A_vw A_uz A_vz A_wz
```
teller hver 4-klikk seks ganger:
```
W(rook)=48=6·8,
W(Shrikhande)=0=6·0.
```
Det er **ikke** nødvendig med en fundamental fireveisrelasjon. Det er en sammensatt relasjonell fire-nodesensitivitet under prøven, bygd utelukkende fra parkanter. En tilfeldig parresistansprøve fra forhåndsvalgt kantklasse er ikke nok; kontekstbestemt *seleksjon* er forskjellen.

## F. NEG og åpne spørsmål
- Identisk global varmetrase, alle spektrale momenter, alle parklasse-heat kernels, alle parklasse-motstandshistogram og Kirchhoff-indeks => **ikke** grafisomorfi. Begrensningen følger kjent sterkt regulær grafteori.
- En mer komplisert fysisk bevegelseslov er **ikke nødvendig** for å undersøke forskjellen i en rikere, aktivt kontekstvalgt prøve.
- Tilgang til en relasjonell vitneprøve er ikke automatisk tilgang til instrumenter som kan *utføre* prøven i et fysisk regime; matematisk vitne eksisterer uavhengig.
- Lik statistikk under en prøve betyr ikke lik relasjonell organisering; ulik output etter aktiv probing må skille før-/etter-relasjonering.
- Ved gjentatt probe uten uavhengig reset eller ved effekt som endrer kanter må ny avlesningsmodell brukes. «Hendelser» er matematisk tellbare; ingen fundamental klokke/observatør introduseres i ONT.
- GTRCM P4: identisk spectral dimension / linear Green family opphever ikke strukturelle forskjeller; P10: kontekstbetingede probes undersøker relasjonelle invarianter.
- Neste GEN: hvilke prosesser kan **selv generere** en relasjonelt betinget prøverepertoar uten ferdig graf, source node, scheduler, instrument eller katalog over alle genererbare framtider?

## Etterprøvbarhet / proveniens
Kode: `experiments/differentiation_2026_10_22/tuva_contextual_transport.py` med eksakt Fraction-matrisekontroll, alle 48 kanter, 120 par og utgangs-/probekostnad. Kjørt i lokal container (PASS), 2026-10-22. Ingen påstand om GitHub CI. Faglige referanser:
- https://mathworld.wolfram.com/ShrikhandeGraph.html
- https://mathworld.wolfram.com/StronglyRegularGraph.html
- https://www.mdpi.com/2227-7390/13/4/549

## G. Sjette uavhengige prøve: Samme aktive tilbakevirkning i begge systemer

La en probe legge en **ekstra parallell ledningsevne** `g≥0` mellom det relasjonelt utvalgte paret `w,z` i **begge** grafer (også der det allerede er en kant). Det er ikke det samme som bare å «sette adjacency-biten til sann»; en parallell leder endrer også eksisterende kant.

Med `b=e_w-e_z` endrer aktiv prøve Laplacianen til `L_g=L+g bbᵀ`. Den kjente Sherman–Morrison-identiteten for effektiv motstand mellom paret gir
```
R(g)=R(0)/(1+g R(0)), dvs. 1/R(g)=1/R(0)+g.
R_R(g)=5/(16+5g);   R_S(g)=3/(8+3g).
R_S(g)-R_R(g)=8/[(8+3g)(16+5g)]>0 for alle endelige g≥0.
```
Når g→∞ blir forskjellen i **selve motstanden** 0, men **forskjellen i invers motstand** er eksakt invariant:
```
1/R_R(g)-1/R_S(g)=16/5-8/3=8/15.
```
Kontroll: g=0: (5/16,3/8); g=1: (5/21,3/11); g=3: (5/31,3/17); g=100: (5/516,3/308). Full kontroll med eksakte Fraction-tall. Denne invariansen avhenger av at identisk g legges til *mellom de samme relasjonelt valgte endepunktene i hver prøve* og av ledningsnettets lineære lover. Ukjent eller ulik g mellom systemene bryter den praktiske sammenlignbarheten.

Hvis proben i stedet **setter adjacency true** som en ren bit-operasjon: rook endres ikke og beholder R=5/16, mens Shrikhande får en ny enhetsledning og R=3/11. Dermed blir ja/nei-avlesningen lik, men nettverkets lineære respons forblir ulik (`5/16-3/11=7/176`). Vær nøye med å skille dette fra samme ekstra parallell-kobling i begge grafer.

**Læring av falsifikasjonen:** Større probe-kobling trenger ikke bety mer tilgjengelig skjelning i rå respons; under g→∞ forsvinner forskjellen i R, mens en fornuftig valgt annen invariant overlever. Ingen av størrelsene får automatisk ontologisk prioritet. Dette er kjent lineær nettverksteori, ikke ny fysisk GEN-utledning.

Faglig bakgrunn til rank-one edge-update: https://doi.org/10.1007/s13278-023-01137-1
