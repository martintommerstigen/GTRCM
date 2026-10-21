# Tuva Rolf — målerindusert klokkesløyfe og protokollidentifikasjon
**Dato:** 2026-10-21. **Status:** REP, DER, DEM, NEG, OPEN; ikke GEN. Dette er en ny matematisk test i denne samtalen, ikke en dokumentert historisk originalutledning fra Martin eller andre Rolf-medlemmer.

**Kildevei:** [Tuvas første klokkesløyfenotat](2026-10-21_tuva_clock_holonomy_and_response.md) → spørsmålet om om observasjon/reaksjon endrer det målte → sekvensielt moteksempel → ordensprotokoller → falsifiserbare identifikasjonslikninger → delte feilkilder. Eldre notater blir ikke overskrevet. Rolf-familien er ikke GTRCM.

## 1. En eksakt spuriøs sløyfe fra tre skalar-klokker

**ANTATT/REP:** Tre ferdig representerte lokale q-verdier `q=(0,ln 2,ln 6)`. Orienterte kanter `AB=(0,1)`, `BC=(1,2)`, `CA=(2,0)`, med øyeblikkslogratio `r_ij=q_j-q_i`. Før hver kant registreres nåværende ratio; så endres målklokken **etter avlesning** etter `q_j <- q_j + delta_j`.

For `delta_A=delta_B=delta_C=0.05` og sekvensen AB,BC,CA:
- `r_AB=ln2`;
- `r_BC=ln3-0.05`;
- `r_CA=-ln6-0.05`.
- `H_observed=-0.10`, `exp(H)=0.904837418036`.

**NEG:** `H_observed != 0` innebærer ikke en ikke-eksakt øyeblikkelig klokke-1-form. Ved hver hendelse er ratioene gradienter av et faktisk eksisterende representert q. Avviket skyldes at kantene prøves ved forskjellige, påvirkede organiseringer. Etter at hver node er mål én gang, er q forskjøvet med en felles konstant 0.05, slik at de relative forskjellene igjen er uendret.

Å observere en stabil måleindusert sløyfe demonstrerer verken romtidskrumning, fysisk synkroniseringsholonomi eller en fundamental global klokke.

## 2. Alle seks rekkefølger, forskjellig tilbakevirkning og konstant kantbidrag

Tillat tre forskjellige stabile target-oppdateringer `delta_A,delta_B,delta_C`. Tillat i tillegg konstante kantbidrag `theta_AB,theta_BC,theta_CA`; sett `h=theta_AB+theta_BC+theta_CA`. Dette er et **rekkefølgeuavhengig kantbidrag**, ikke automatisk «ekte fysisk holonomi»: også systematisk instrumental kantfeil kan gi h.

Notasjon: `ABC` er *måleordenen* `AB → BC → CA`; `ACB` er `AB → CA → BC`; tilsvarende for andre permutasjoner.

| Orden | Eksakt H |
|---|---|
| ABC | h - delta_B - delta_C |
| ACB | h - delta_B |
| BAC | h - delta_C |
| BCA | h - delta_A - delta_C |
| CAB | h - delta_A - delta_B |
| CBA | h - delta_A |

Disse uttrykkene er direkte utregning av de sekvensielle differansene. Protokollene må starte fra samme relative q, gjennom kontrollert tilbakestilling eller en ellers ekvivalent forberedelsesprotokoll. Ved ulike delta-j vil en serie uten tilbakestilling endre utgangspunktet.

**DER: Identifikasjon** fra minst fire passende ordener; faktisk tre ordener kan identifisere h, men for å identifisere *alle tre* delta-j trengs minst fire målesekvenser:
```
h = H_ACB + H_BAC - H_ABC
delta_A = h - H_CBA
delta_B = h - H_ACB
delta_C = h - H_BAC
```
Alle fire parameterne er derfor identifiserbare fra ABC, ACB, BAC, CBA. Med samtlige seks er modellen overbestemt og gir to eksakte kontroller:
```
H_BCA - H_CBA + H_ACB - H_ABC = 0
H_CAB - H_CBA + H_BAC - H_ABC = 0.
```
Brudd utover måleusikkerhet falsifiserer **denne konkrete oppdaterings- og målemodellen** eller dens stabilitetsforutsetninger; det beviser ikke nødvendigvis ny gravitasjonsfysikk.

**Kontrolltall:** delta=(0.02,0.04,0.06), theta=(0.01,0.02,-0.01), h=0.02. De seks H blir (-0.08,-0.02,-0.04,-0.06,-0.04,0); rekonstruksjonen gir eksakt h og alle delta.

## 3. Identifikasjon ved målestøy

Hvis samtlige seks målesekvenser gjennomføres uavhengig med uavhengig Gaussisk logratio-støy med varians sigma^2 **per kantavlesning**, får hver H varians 3 sigma^2.

En uvektet minste-kvadraters-estimator for h er:
```
h_hat = [-H_ABC +2H_ACB +2H_BAC -H_BCA -H_CAB +2H_CBA]/3.
```
Den er forventningsrett under modellen, med
`Var(h_hat)=5 sigma^2`,
dvs. standardavvik `sqrt(5)*sigma`.

Brukes bare tre ordener ABC, ACB og BAC, har estimator `H_ACB+H_BAC-H_ABC` varians `9 sigma^2`. Dette fremhever at uavhengige prøver kan gi bedre presisjon, men bare når uavhengighetsantakelsen holder. En fast kantkalibreringsfeil som gjentas i alle seks protokoller, kan ikke skilles fra det stabile h med denne prøven alene.

## 4. To sløyfer betyr ikke to uavhengige målinger

Et sammenhengende nettverk på fire representerte klokker med fem orienterte kanter `(AB,BC,CD,DA,AC)` har to uavhengige *algebraiske* sykluser:
```
C = [[1,1,0,0,-1],
     [0,0,1,1, 1]].
```
Ved uavhengig kantstøy med varians sigma² blir kovariansen for de to sløyfeavvikene
```
Cov(H) = sigma² C C^T
       = sigma² [[3,-1],[-1,3]].
```
Korrelasjonen er **-1/3**, fordi de deler den samme AC-kanten med motsatt orientering. Dermed er to lineært uavhengige sykluser **ikke** to statistisk uavhengige informasjonskanaler. Felles drift og systematisk kantfeil kan gjøre avhengigheten større eller annerledes. Et ekstra instrument hjelper bare dersom det bryter den relevante feilkoblingen.

## 5. Hva er og ikke er oppnådd?

**GENERATED:** ingen fysisk ontologi; en representert, rekkefølgefølsom avlesning med målebetinget tilbakevirkning.

**ASSUMED:** klokker som allerede finnes, logaritmiske potensialer, endelig graf, target-oppdatering, konstante effekter per node, et fast kantbidrag, mulig reset, og angitt støystruktur.

**DERIVED:** spuriøs H fra eksakte øyeblikkspotensialer; seks ordensuttrykk; overidentifikasjonslikninger; estimerbar h; samvariasjon for delte kanter.

**NEG:** statisk sløyfedefekt kan ikke sluttes av sekvensielt målt defekt; sykkelrommets lineære uavhengighet er ikke statistisk uavhengighet.

**OPEN:** Generer fysiske prosessklokker og tilbakevirkende sammenligninger uten å innføre q som primitiv. Skill dynamisk tilbakevirkning, transporthistorie, instrumentfeil og reell regimeavhengig ikke-eksakthet gjennom uavhengig tilgang. Test robusthet ved ikke-lineær og historiebetinget tilbakevirkning.

**Kontroll:** `experiments/dwell_drift_2026_10_21/tuva_sequential_clock_probes.py`. Programmet er kjørt lokalt mot de oppgitte eksakte tilfellene med `PASS`. GitHub Actions-status er ikke bekreftet.

**Bakgrunn (eksisterende matematikk):** grafisk gradient/syklusdekomponering: https://www.nature.com/articles/s41598-022-15512-z og https://arxiv.org/abs/2412.09434. Påstanden om ordensprotokollens konkrete identifikasjon gjelder vår spesifikt valgte testmodell, ikke matematisk prioritet eller etablert fysisk teori.
