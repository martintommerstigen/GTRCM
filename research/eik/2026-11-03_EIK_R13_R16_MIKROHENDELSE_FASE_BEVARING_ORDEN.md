# Eik R13–R16 — fra minimal gjensidig mikrohendelse til orientert fase, bevaring og lokal kausal orden
**Dato:** 2026-11-03  
**Gren:** `research/eik-full-physics-2026-11-03`  
**Status:** REP / uttømmende DER / DEM / NEG / OPEN. Ingen påstand om fundamental bit-ontologi eller ferdig naturfysikk.  
**Proveniens:** Bygger på Martins P1a/P6/P9, Seljes/Truls'/Svanhilds lovseleksjons-NEG, Sølves kausal-/CFS-arbeid og Eik R1–R12. Bevar pilene.

## 1. Hvorfor gå tilbake til mikrohendelsen?

R1–R12 ga sterke representasjonsbroer:
- individuasjon som operativ kvotient;
- historiesrespons -> Hilbert/GNS-kandidat;
- lokal evaluering -> CFS-lignende operator;
- balansert signatur under rolle-reverserende anti-isometri;
- betinget CFS-actionstruktur.

Men alt dette kunne fortsatt gjemme den viktigste åpne pilen:

> Hvilken faktisk lokal hendelse gjør forskjell virksom og viderefører den?

Derfor ble den minste mulige reversible boolske grammatikk uttømt fullstendig.

---

## 2. R13 — to deltagere er for lite

To binære deltagere `(a,b)` gir 4 tilstander og `4!=24` reversible globale lover.

Eksakt uttømming:

- reversible lover: 24;
- rollebytte-ekvivalente under `a<->b`: 4;
- alle fire er også involusjoner;
- faktisk kryssavhengighet begge veier: 2;
- hver utgang avhenger både av seg selv og den andre et sted: **0**.

De to kryssvirkende lovene er i praksis SWAP og komplementert SWAP.

**NEG:** To binære deltagere alene er for fattige til en fullt integrert P6-lignende gjensidig hendelse under disse kravene.

---

## 3. R13 — legg til én mediator/orientering

Utvid til

    (a,b,m),

8 tilstander og `8!=40320` reversible lover.

Krav:
- full reversibilitet;
- rollebytte `a<->b`;
- hver av de tre utgangene avhenger et sted av alle tre inngangene.

Uten å kreve `F^2=I`:

- reversible totalt: 40320;
- rollebytte + full avhengighet: 112;
- i tillegg deltagerkomplement
  `(a,b,m)->(1-a,1-b,m)`: 16;
- i tillegg mediator-komplement
  `m->1-m`: **0**.

Dette siste er robust i hele den uttømte grammatikken.

### Tolkning

Deltagernes 0/1 kan fortsatt behandles som relabeling/gauge-lik symmetri. Mediatorens 0/1 kan **ikke** være ren navnereversering hvis hendelsen samtidig skal være:
- reversibel;
- rolleekvivalent;
- fullt integrert.

Mediatorbiten må derfor bære en faktisk polaritet/orientering i denne representasjonen.

Dette sier IKKE hva polariteten er fysisk.

---

## 4. Involusjon var en felle

Hvis man feilaktig likestiller reversibilitet med

    F^2=I,

blir familien mye mindre og en tilsynelatende unik regel kan dukke opp under ekstra «passiv mediator»-krav.

Når `F^2=I` fjernes, åpner familien seg igjen.

**Metodisk NEG:** Naturens inverse hendelse behøver ikke være den samme hendelsen. Involutivitet må aldri smugles inn som synonym for reversibilitet.

Fil:
`experiments/eik/minimal_binary_microevent_grammar_audit.py`

Greg: full uttømming PASS.

---

## 5. R14 — én unoriented lov overlever et skarpere fysisk kravsett

Ta de 40320 lovene igjen og påfør eksplisitt:

**C1** F er bijektiv.  
**C2** F kommuterer med deltagerbytte.  
**C3** samtidig 0/1-komplement av begge deltagere er relabeling-symmetri.  
**C4** hver utgang avhenger av hver inngang et sted.  
**C5** `F != F^{-1}`: hendelsen har ekte orientering.  
**C6** mediatorpolaritetsbytte implementerer tidsreversering:

    C_m F C_m = F^{-1}.

**C7** selektiv likegyldighet / mediator uten egen agency:

    a=b
      =>
    F(a,b,m)=(a,b,m)

for begge m.

Uttømmingen gir:

    40320
      -> 192
      -> 64
      -> 16
      -> 8
      -> 8
      -> 2 orienterte lover.

De to er hverandres inverse.

Dermed finnes **én unoriented lov modulo tidsorientering**.

### Forward-representant

Sett

    d = a XOR b.

Da:

    a' = a XOR (m AND d)
    b' = b XOR (m AND d)
    m' = m XOR d.

Når `d=0`:

    identitet.

Når `d=1`:

    010 -> 011 -> 100 -> 101 -> 010.

Inverse lov går syklusen motsatt vei.

### Viktig status

Dette er den første betinget unike mikrohendelseskandidaten i Eik-linjen, men unikheten gjelder **bare** innen C1–C7 og den valgte trebitsgrammatikken.

Særlig C4, C6 og C7 er fysiske hypoteser, ikke allerede utledede P0–P11-teoremer.

Fil:
`experiments/eik/oriented_difference_microevent_unique.py`

Første versjon feilet sin egen mellomtelling og ble ikke brukt. Hele 40320-rommet ble enumerert på nytt, mellomtallet korrigert fra 32 til 64, og revidert fil PASS.

---

## 6. R15 — den differensierte hendelsen er eksakt en Z4-fase

På sektoren `d=1`, definer

    q = 2a + m  mod 4.

Da er R14-loven eksakt:

    F: q -> q+1 mod 4.

Representer

    z = i^q.

Da:

    F:          z -> i z
    F^{-1}:     z -> -i z
    a<->b:      z -> -z
    m->1-m:     z -> i conjugate(z).

Og

    C_m F C_m = F^{-1}.

Den differensierte fire-syklusen bærer dermed nøyaktig:
- `Z4` rotasjon;
- dihedral `D4` refleksjonsstruktur;
- en diskret kompleks fase.

Dette utleder ikke kontinuerlig U(1). Det viser bare at kompleks fase **ikke trenger å innføres som første primitive språk** i denne minimale kandidaten.

Fil:
`experiments/eik/oriented_microevent_z4_phase.py`

Greg: PASS.

---

## 7. R16 — nettverket genererer en Z2-bevaring

Sett samme lokale gate på hver kant i en graf. Hver kant har egen mediator.

Én lokal hendelse:
- lar nodebitene være uendret; eller
- flipper begge endepunktene samtidig.

Dermed er

    Q_Z2 = XOR over alle nodebiter

eksakt bevart for **enhver graf og enhver hendelsesrekkefølge**.

Dette er ikke skrevet inn som separat konservasjonslov.

### Uttømte små systemer

Trekant, 3 noder / 3 kanter, 64 fulltilstander:
- 18 orbits;
- 16 fikspunkter;
- 2 orbits av størrelse 24;
- eneste ikke-trivielle lineære GF(2)-invariant: global node-XOR.

4-ring, 4 noder / 4 kanter, 256 tilstander:
- 35 orbits;
- 32 fikspunkter;
- 2×64 + 1×96;
- samme eneste lineære invariant.

4-sti, 4 noder / 3 kanter, 128 tilstander:
- 19 orbits;
- 16 fikspunkter;
- 2×32 + 1×48;
- samme eneste lineære invariant.

Alle uniforme nodekonfigurasjoner er frosne uansett mediatorverdier.

**Ikke identifiser denne Z2-bevaringen med elektrisk ladning, fermionparitet eller noe observert felt ennå.**

---

## 8. R16 — lokal ordensalgebra uten global klokke

På 4-stien:

### Disjunkte hendelser

Kant 01 og kant 23 deler ingen deltagere.

Eksakt:

    G01 G23 = G23 G01

for alle 128 fulltilstander.

### Nabo-hendelser

Kant 01 og kant 12 deler node 1.

De kommuterer bare for

    72 / 128

tilstander.

Det finnes derfor konkret fysisk order-sensitivitet.

### Ingen gratis braid-integrabilitet

Test:

    G01 G12 G01
      ?=
    G12 G01 G12.

Likhet bare på

    48 / 128.

Yang–Baxter/braid-relasjonen er ikke en identitet.

Dermed gir den lokale kandidaten:
- eksakt uavhengighet for disjunkte hendelser;
- virksom rekkefølge for overlappende hendelser;
- ingen påtvunget global samtidig oppdatering.

Dette er en konkret bro til GTRCMs «tid som ordnet konsekvens».

Fil:
`experiments/eik/oriented_microevent_graph_dynamics.py`

Greg: PASS.

---

## 9. Hva R13–R16 faktisk har endret

Før:
> mikrohendelsesregelen er helt åpen.

Etter:
> én svært liten, eksplisitt og fullstendig enumerert grammatikk har en unik unoriented lokal lov under C1–C7; loven bærer diskret orientert fase, lokal causal noncommutation og en emergent Z2-bevaring.

Det er et reelt fremskritt.

Men det er **ikke full GEN**, fordi vi fremdeles mangler:

1. hvorfor virkeligheten skal realisere akkurat denne trebitsgrammatikken;
2. hvorfor C4/C6/C7 er fysisk nødvendige;
3. hvordan kontakt/kanter selv oppstår;
4. hvilken lokal hendelse som faktisk skjer neste gang;
5. sannsynlighet / historiesrespons / Born;
6. kontinuerlig fase;
7. kobling til R10–R12s CFS-lignende Hilbert/operatorstruktur;
8. 3+1 og metrikk;
9. empirisk holdout.

## 10. Neste port

Den umiddelbare neste satsen må handle om **ordenen selv**:

> Kan en historie av lokale R14-hendelser kvotienteres etter bytte av disjunkte hendelser slik at det som står igjen er en fysisk kausal delorden, ikke en ekstern global eventindeks?

Hvis ja, får vi en konstruktiv bro:

    lokal forskjellshendelse
      -> uavhengighetsrelasjon
      -> causal partial order
      -> mulig causal-set / metric fixed point.

Samtidig må vi teste hvor mye av denne historien faktisk kan rekonstrueres fra nåværende fysisk tilstand. P7 tillater ikke en gratis analytikertape.

**Bevar pilene.**
