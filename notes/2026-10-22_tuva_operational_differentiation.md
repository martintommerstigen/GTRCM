# Tuva Rolf — «Noe må kunne differensieres av noe for å være noe»
**22. oktober 2026. REP / DER / DEM / NEG / OPEN. IKKE GEN og ikke etablert fysikk.**

## Korreksjon av forskningsretningen
Dette notatet følger [reparasjonsarbeidet](2026-10-22_tuva_repair_barriers_local_vs_global.md), der ferdige representerte tilstander ble undersøkt med hensyn til persistens, og Martins korrigering: **«Noe må kunne differensieres av noe for å være noe.»**

Den betydningsfulle forskjellen: `x≠y` i en matematisk beskrivelse er ikke automatisk en fysisk virksom skjelning. En differensiering må kunne gjøre forskjell i faktisk eller fysisk genererbar relasjonering. Men «av noe» skal **ikke** leses som et ferdig, fundamentalt observerende subjekt; den undersøkende prosessen er selv deltakende og mulig påvirket. Dette er et ONT/DEF-metodisk krav i GTRCM, **ikke bevist fra de følgende bitmodellene**. Ikke trekk ontologisk ikke-eksistens fra manglende tilgang i ett valgt prøverepertoar. Ingen påstand om at fortid/fremtid finnes som egne fysiske beholdere.

## I. Deterministisk symmetrigrense: ingen gratis differensiering
**REP:** To representerte binære posisjoner (x,y) og bytteoperasjon S(x,y)=(y,x). La F være en deterministisk oppdatering som respekterer bytte, F∘S=S∘F. Hvis Sz=z, er S(Fz)=F(Sz)=Fz: diagonalen er invariant.

Uttømmende: Det finnes 4^4=256 deterministiske selvavbildninger av de fire binærparene, og **16** er S-ekvivariante. Ingen av disse 16 kan føre (0,0) direkte til (0,1) eller (1,0). Dette er et spesialtilfelle av kjent ekvivariant dynamikk, ikke ny matematikk.

**NEG:** Fullstendig symmetrisk nåorganisering + symmetrisk deterministisk videreføringsregel kan ikke alene generere en asymmetrisk par-tilstand. Ytterligere virksom asymmetri, brutt regelform, stokastisk utfallsdifferensiering eller endret representasjonsregime må undersøkes. Denne kontrollen forutsetter allerede to representerte kanaler, og utleder ikke relata fra atomos.

## II. Symmetrisk fordeling med asymmetrisk enkeltutfall
**REP:** En symmetrisk stokastisk regel ved (0,0) velger (0,1) og (1,0) med sannsynlighet 1/2 hver. Fordelingen er S-invariant; hvert realiserte utfall har x≠y, uten at en bestemt side privilegeres som observatør. Men mulige utfall og stokastisk regel er gitt. Dette er ikke en utledning av fysisk tilfeldighet eller pre-differensiert relasjonering.

## III. Samme individuelle fordelinger, ulik felles videreføringsstruktur
Tre fordelinger på binærpar:
- U: P(00)=P(01)=P(10)=P(11)=1/4.
- A: P(01)=P(10)=1/2; ellers 0.
- C: P(00)=P(11)=1/2; ellers 0.

For alle tre er både X og Y individuelt uniformt fordelt. En marginal-only prøve som ikke bevarer hvilke observasjoner som hører sammen, kan ikke skille organiseringene. Men en felles relasjonell prøve skiller dem:
```
P(X != Y | U)=1/2,
P(X != Y | A)=1,
P(X != Y | C)=0.
TV(A,U)=1/2.
I_A(X;Y)=I_C(X;Y)=1 bit; I_U(X;Y)=0.
```

**Viktig koordinat-/kalibreringskorreksjon:** Lokal relabellering Y↦1−Y sender A til C. Dermed er «samme vs motsatt» ikke invariant under alle uavhengige relabelinger av de to kanalene. Gjensidig informasjon I er derimot invariant under invertibel lokal relabellering. Om «samme/motsatt» har fysisk innhold, avhenger av en uavhengig operativ kalibrering av utfallsorientering. Ikke markedsfør relabelingsavhengig paritet som absolutt ontologisk forskjell.

**NEG:** Likhet i alle marginalfordelinger innebærer ikke identisk felles relasjoneringsstruktur; motsatt innebærer en korrelasjonsstatistikk ikke automatisk to forhåndsgitte fysiske ting.

## IV. Ulike støyveier gjør den relasjonelle forskjellen ulikt tilgjengelig
La begge utfallskanaler kunne bli feilregistrert uavhengig med sannsynlighet q. For A blir:
```
P(observed X != Y | A) = (1-q)^2+q^2 = 1-2q(1-q).
P(observed X != Y | U) = 1/2.
TV(A_observed, U_observed)=(1-2q)^2/2.
I(A_observed)=1-h_2((1-q)^2+q²).
```
Der `h_2` er binær Shannon-entropi.

Ved q=0.1 får vi P(ulik|A)=0.82, TV=0.32 og gjensidig informasjon ≈0.319922954 bit. Ved q=0.5 forsvinner alle disse tilgjengelige skillene.

**Moteksempel til naiv «uavhengig støy er alltid bedre»:** Hvis støyen består i et felles samtidig bitflip på begge kanaler med sannsynlighet q, bevares pariteten X XOR Y **eksakt**, og den perfekte antikorrelerte fellesfordelingen A forblir uendret for ethvert q. Felles korrelerte feil kan altså beskytte akkurat denne invarianten, selv om de kan ødelegge statistisk uavhengighet for andre slutninger. Betydningen av «uavhengige feilkilder» er prøvespesifikk.

## V. Gjensidig virksomt samvirke, ikke ferdig passiv observatør
Velg tre *allerede representerte* binære variable (x,h,p) i en samlet organisering, med felles autonomt oppdateringskart:
```
x' = h,
h' = x XOR p,
p' = p XOR h.
```
Alle tre er dynamisk koblet gjennom videreføringen; p er ingen ekstern, uforanderlig leser. F er bijektiv over 8 representerte tilstander (000 er fikspunkt, de øvrige sju ligger på en 7-syklus). Oppdateringsindeks er **matematisk scheduler**, ingen generert lokal fysisk klokke.

Gitt en p-avlesning etter 0, 1 og 2 oppdateringer:
```
p_0 = p;
p_1 = p XOR h;
p_2 = x XOR h.
```
Derfor kan den opprinnelige representerte tilstanden rekonstrueres *betinget på valgt kart og tilgangsvei*:
```
p=p_0,
h=p_0 XOR p_1,
x=p_0 XOR p_1 XOR p_2.
```
Rang til den GF(2)-lineære observasjonsmatrisen vokser **1→2→3**, og antallet operative klasser ved de tre stadig utvidede sporprotokollene er **2→4→8**.

Konkret er s0=(0,0,0) og s1=(1,0,0) like under p0 og p1 (=0 i begge); ved p2 gir de henholdsvis 0 og 1. En opprinnelig utilgjengelig forskjell blir virksom gjennom en senere gjensidig koblet videreføring; det finnes ikke et ekstra fysisk «fortidslager» utover modellens aktuelle endringer. Modellen utleder ikke subjektiv kontinuitet og heller ikke en ontologisk gjenstand x forut for relasjonering.

**Gjenstands-/regimegrense:** Resultatet 2→4→8 forutsetter at samme organiseringskart kan videreføres uten å velge et nytt instrumentregime, og at p-output faktisk er tilgjengelig gjennom en fysisk registreringsvei. Man kan ikke bare anta at en symbolsk intern variabel avleses av en ekstern observatør uten tilbakevirkning.

## VI. Aktiv prøve skaper et nytt forhold samtidig som den registrerer det gamle
La (x,y,d) være representerte par/registreringskomponent, d initialt 0. Definer en aktiv avlesningshendelse
```
M(x,y,d)=(x,x,d XOR x XOR y).
```
For A (perfekt antikorrelasjon) gir hendelsen:
- nåværende registrert d'=1, som koder pariteten *ved møtet*;
- nåværende par x'=y' (perfekt korrelasjon), ikke lenger antikorrelasjon.

Dermed er «registrert forskjell» et **nåværende virksomt spor av samvirket**, ikke nødvendigvis en egenskap som fortsatt finnes uendret i paret etterpå. d er en ekstra representert komponent, ikke ontologisk minne som er gitt av GTRCM. Målehendelsen er én felles oppdatering; registrering og reaksjon atskilles ikke som fundamentale hendelser.

## VII. Operativ konklusjon og falsifiseringskrav
**Ontologisk/metodisk arbeidspåstand (fra Martin):** «Noe må kunne differensieres av noe for å være noe.» Bruk dette uten å postulere ferdige relata, en særskilt observatør, fundamental tid eller en global meny av alle mulige testframtider.

**DER/DEM fra valgte representasjoner:** (i) symmetrihindring; (ii) marginal underbestemmelse; (iii) felles struktur og lokal relabeling; (iv) støysårbarhets- og common-mode-invarians; (v) GF(2)-observabilitet med fysisk tilbakevirkende mottaker; (vi) et aktivt instrument som både lagrer og endrer differensiering.

**NEG:** Betegnelsen «noe» kan ikke identifiseres med `x` i et foretrukket formelt koordinatsystem. Manglende skjelning fra ett repertoar beviser heller ikke absolutt ikke-eksistens. En observerbar korrelasjon demonstrerer ikke alene forhåndsgitte to subjekter eller fenomenal erfaring. Stokastisk symmetribrudd er ikke generert ved å formulere en tilfeldig oppdatering.

**OPEN / neste prøve:** Kan vi modellere endogene prøverepertoarer slik at hver relasjonerende prosess kan endre hva neste prosess er sensitiv for, og finne stabile, operativt skjelnelige invarianter under flere uavhengige tilbakevirkende tilgangsveier? Undersøk forskjellen mellom en fysisk realiserbar ny tilgangsvei og en ny formel i representasjonen. Bevar også negative prøver.

**Reproduserbar kode:** `experiments/differentiation_2026_10_22/tuva_operational_distinction.py`, Python standardbibliotek, eksakte brøker for fordelinger og uttømmende tester over 4 og 8 tilstander. Lokal kjøring: PASS. GitHub Actions-status ikke bekreftet.

**Etablert faglig matematikk (ikke ny prioritet):**
- Ekvivarians og symmetriske fikspunktsmengder: https://doi.org/10.1016/j.jmaa.2020.124348
- Finitt adferdsekvivalens og skjelneprøver: https://doi.org/10.4230/LIPIcs.CONCUR.2021.32
- Gjensidig informasjon og invarianser: https://academic.oup.com/biomet/article/106/3/547/5511208

## ETTERFØLGENDE KORREKSJON – matematikkens egen gyldighet (2026-10-22)

Martin presiserte: «En forskjell som er virksom i matematikken er noe. I matematikken. Der er den allerede definert som noe.»

Denne korrigeringen er nødvendig for å unngå en feilaktig slutning fra **ikke dokumentert fysisk virkning** til **ikke å være noe**. Matematiske forskjeller mellom veldefinerte strukturer er allerede matematiske forskjeller; det kreves ingen biologisk observatør eller fysisk detektor for at en utledet ulikhet skal være matematisk virksom.

Det separate spørsmålet er om og hvordan en tilsvarende differensiering kan genereres og få følger i et bestemt fysisk relasjoneringsregime. Et begrenset matematisk prøverepertoar kan også overse forskjeller som allerede finnes i de matematiske strukturene.

En konkret, reproduserbar skjelneprøve og et spektralt moteksempel er bevart i [Tuvas nye forskningsnotat](2026-10-22_tuva_mathematical_differentiability_witnesses.md). Dette er en **etterfølgende korrigering**, ikke en usynlig omskriving av den opprinnelige undersøkelsen.
