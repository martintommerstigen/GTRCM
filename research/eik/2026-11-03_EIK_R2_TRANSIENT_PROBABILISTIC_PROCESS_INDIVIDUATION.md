# Eik R2 — transient individuasjon, probabilistisk bisimulering og prosessnivå
**Dato:** 2026-11-03  
**Gren:** `research/eik-full-physics-2026-11-03`  
**Status:** REP / DER / DEM / NEG / OPEN. Ingen fullført GEN.  
**Proveniens:** Fortsetter Eik R1 og den separate rekursive Eik-runnen. Neos R53/R54 femleddede GEN-krav har prioritet for den samlede lovseleksjonsformuleringen. Bevar pilene.

## 1. Korreksjonen fra rekursiv run 1

Den separate filen `research/eik/2026-11-03_RECURSIVE_HOLDOUT_RUN1.md` testet en read-gate for forsinket selvpåvirkning:

    y = w AND r.

Når read-gaten brytes, kan et varig spor eksistere uten å påvirke senere respons. Dette viser en betingelse for forsinket selvpåvirkning, ikke for individuasjon generelt. P1a/P5 krever ikke at en virksom forskjell vedvarer.

Derfor må tre spørsmål holdes adskilt:

1. **event-lokal individuasjon:** gjør forskjellen en faktisk responsforskjell i denne koblingen?
2. **prediktiv/operativ individuasjon:** kan senere fysisk tilgjengelige probe-/handlingsforløp skille konsekvensene?
3. **læring / forsinket selvpåvirkning:** finnes et videreført spor og en returkanal som faktisk endrer senere respons?

R1s stabile kvotient beskriver først og fremst (2), ikke adgangskravet til (1).

---

## 2. R2a — transient individuasjon uten varig sensorhistorie

Velg et allerede representert tobit-regime:

    world = (x,s)

der `x` er kilde og `s` er en fysisk sensorbit. Velg den reversible koblingen

    C(x,s) = (x, s XOR x).

Dette er en involusjon:

    C(C(x,s)) = (x,s).

Fra samme ready-sensor `s=0`:

    (0,0) -> (0,0)
    (1,0) -> (1,1).

Sensoren reagerer altså ulikt på de to kildeprepareringene. Forskjellen er virksom **for sensoren under hendelsen**.

Anvend samme fysiske kobling én gang til:

    (0,0) -> (0,0) -> (0,0)
    (1,0) -> (1,1) -> (1,0).

Nå finnes ingen ny varig sensorbit: `s=0` i begge slutter. Hele representerte verden returnerer eksakt til starttilstanden for hver prep.

### DER i valgt REP

Persistens/minne er **ikke nødvendig** for at en forskjell skal være virksom i et aktuelt samvirke. En respons kan være transient og fullstendig reversibel.

Dette refuterer bare en sterk universalkvantor som «all individuasjon krever varig minne». Det refuterer ikke at læring, identitetskontinuitet eller forsinket selvpåvirkning trenger spor.

### Reproduksjon

`experiments/eik/transient_individuation_no_memory.py`

Greg: PASS.  
Wolfram: uavhengig eksakt kontroll av de fire relevante mellom-/sluttilstandene.

---

## 3. R2b — probabilistisk individuasjonskvotient

R1 brukte deterministiske operasjoner. En fysisk teori må også kunne uttrykke stokastiske og senere kvante-lignende responser.

La et endelig regime ha:

- tilstander `X`;
- aktuell avlesning `o:X->Y`;
- fysisk tilgjengelige handlinger `a in Γ`;
- for hver handling en overgangskjerne `P_a(x,x')`.

Start med observasjonsekvivalensen:

    x ~0 y iff o(x)=o(y).

En ekvivalens `~` er stabil når for alle `x~y`, alle handlinger `a` og alle ekvivalensklasser `B`:

    sum_{z in B} P_a(x,z)
      =
    sum_{z in B} P_a(y,z).

Da finnes en veldefinert kvotient-Markovprosess på `X/~`.

På endelige rom fås den groveste slike ekvivalensen ved partisjonsraffinering. Dette er standard probabilistisk bisimulering, ikke ny matematisk prioritet.

### Eksakt Eik-eksempel

Seks fine tilstander med observasjonslabels:

    0,1 -> A
    2,3 -> B
    4   -> C
    5   -> D.

Under bare `EVOLVE`:

    0->0
    1->1
    2->4
    3->5
    4->4
    5->5.

Observasjonspartisjonen har først 4 klasser. Fordi 2 og 3 går til forskjellige observerbare framtider, raffineres den til 5:

    history = [4,5].

Men 0 og 1 forblir identiske for denne individuasjonen: begge er A og blir innen A.

Legg så til en fysisk `PROBE`:

    from 0: 1/2 -> 2, 1/2 -> 3
    from 1: 3/4 -> 2, 1/4 -> 3.

Siden 2 og 3 allerede er framtidig skjelnbare, gjør proben også 0 og 1 skjelnbare gjennom deres **ulike responsfordelinger**. Raffineringen blir

    [4,5,6].

Dermed:

> Samme nåværende avlesning og samme underliggende fine verden kan kreve en finere effektiv fysikk når individuasjonen får en ny faktisk intervensjonsmulighet.

### Reproduksjon

`experiments/eik/probabilistic_individuation_bisimulation.py`

Greg: PASS med eksakte `Fraction`.  
Wolfram: uavhengig resultat `5,{4,5},6,{4,5,6}`.

---

## 4. Fra Markov-kvotient til prosessnivå

Den probabilistiske bisimuleringen antar at valgt kvotient kan beskrives Markovsk med nåværende representert state. Det er ikke generelt sant når miljøhistorie er virksom.

Den moderne **process tensor**-formalismen beskriver en åpen kvanteprosess som et objekt som tar en hel sekvens av fysiske intervensjoner/instrumenter som input og leverer utfallsfordelinger / sluttstate. Keeling, Stoudenmire, Bañuls & Reichman, *Process Tensor Approaches to Non-Markovian Quantum Dynamics*, Phys. Rev. X 16, 020502 (22.06.2026), understreker at Markovapproksimasjonen feiler når miljøet bærer relevant struktur/historie:
https://doi.org/10.1103/1ncg-11hz

Dette gir en direkte GTRCM-kompatibel generalisering:

For en fysisk individuasjon S med tillatt instrumentrepertoar `I_S`, definer to nåværende globale forberedelser `rho` og `sigma` som operativt ekvivalente for S dersom

    p(outcomes | instrument sequence, rho)
      =
    p(outcomes | instrument sequence, sigma)

for **alle fysisk realiserbare instrumentsekvenser i `I_S`**.

Dette er ikke en ontologisk definisjon av verden. Det er en prosessnivå-definisjon av hvilke globale forskjeller som er virksomt tilgjengelige for S.

### Viktig følge

En «tilstand for S» trenger generelt ikke være et øyeblikkelig state-symbol. Den minimale eksakte representasjonen kan måtte inneholde en **minne-/prosessstruktur** som angir hvordan tidligere relasjonering endrer respons på framtidige inngrep.

Dette passer P7 bedre enn en ekstern fortidstape: historien eksisterer når den fortsatt er virksom i dagens prosessrespons.

---

## 5. Kvante-referanserammer styrker, men beviser ikke, retningen

Ferske eksterne resultater gjør en fysisk innebygd observatør/referanse mindre eksotisk:

- Fewster et al., CMP 406:19 (2025), kombinerer relativistisk måleteori og kvante-referanserammer slik at lokale feltmålinger beskrives relativt til en fysisk QRF.
- Thiemann 2026, arXiv:2603.04072, behandler material/relational reference frames og gauge-reduksjon i GR/QFT.
- Ludescher, Mekonnen, Galley & Müller 2026, arXiv:2607.24976, generaliserer QRF fra et subsystem til et **kovariant kvanteinstrument** og viser i deres ramme at relasjonelle klokker kan gi Schrödinger-dynamikk selv ved interaksjoner/superselection.

Disse resultatene gjør det matematisk legitimt å spørre etter «fysikken slik den er tilgjengelig for en fysisk individuasjon». De utleder ikke GTRCM og må ikke brukes som ontologisk fasit.

---

## 6. Fire nivåer som nå må skilles i full GTRCM

Etter R1 + rekursiv run 1 + R2:

### L0 — virksomt møte
En aktuell kobling gir forskjellig fysisk respons.

Ingen persistens nødvendig.

### L1 — operativt prediktivt individ
En forskjell er gjenfinnbar gjennom tillatte framtidige inngrep. Deterministisk: stabil kongruens. Stokastisk: probabilistisk bisimulering.

### L2 — historisk/lærende individ
Nåværende prosessrespons avhenger av tidligere relasjonering gjennom fysisk spor/minnekjerne. Markov state kan måtte utvides; process-tensor-lignende representasjon blir relevant.

### L3 — selvmodifiserende individ
Tidligere relasjonering endrer selve framtidige instrument-/handlingsrepertoaret `Γ_S` eller responsfunksjonalen. Dette er R1s `(C,D_C,Γ_C)->(C',D'_C,Γ'_C)` og Neos femleddede GEN-krav.

Disse nivåene er **ikke en bevissthetsskala**. Fenomenal erfaring er fortsatt OPEN.

---

## 7. Fysikken S «opplever» uten å smugle inn fenomenologi

Ordet «opplever» kan brukes fysisk i en svak, presis betydning:

> fysikken tilgjengelig for S = alle forskjeller i verdensprosessen som kan endre S sine faktisk realiserbare responsfordelinger.

Dette er ikke påstand om at S har fenomenal følelse.

For Markovsk regime er dette kvotienten ved probabilistisk bisimulering. For ikke-Markovsk regime er det ekvivalens under alle tillatte intervensjonssekvenser. For kvantregime må tillatte instrumenter og komposisjon selv være fysisk generert; de kan ikke lånes gratis.

Denne formuleringen gjør individuasjoner **del av fysikken de undersøker**: endrer S sin sensor, hukommelse, actuator eller referanseramme, kan selve ekvivalensrelasjonen som definerer «samme verden for S» endres.

---

## 8. Hva dette gjør med Kandidat K

R1 skrev tilstandsformen

    (C,D_C,Γ_C)
      -> (C',D'_C,Γ'_C).

R2 presiserer at `C` ikke generelt kan være en Markovsk «nåtilstand» i naiv forstand. Det må være **tilstrekkelig nåværende fysisk struktur til å gi riktig respons på framtidige inngrep**. Dersom miljø-/historiekorrelasjoner er virksomt tilgjengelige, må de finnes i C/D som nåværende konsekvens.

Dermed bør Kandidat K forstås som:

    C = aktuell fysisk konsekvensstruktur,
    D_C = respons/dekohærens/prosessfunksjonal,
    Γ_C = faktisk mulig instrument-/handlingsrepertoar.

En JA-hendelse kan endre alle tre.

Dette er fortsatt bare en representasjonskontrakt. Den genererer ikke selv JA.

---

## 9. Nye NEG-er / sperrer

1. **NEG-PERSISTENS:** individuasjon => varig minne er falsk i R2a.
2. **NEG-STATISK-OBS:** samme nåavlesning => samme fysikk for S er falsk; framtidig probe kan splitte.
3. **NEG-MARKOV:** et valgt øyeblikkelig kvotientrom er ikke generelt nok når virksom miljøhistorie finnes.
4. **NEG-EKSTERN-PROBE:** analytikerens mulige måling teller ikke; proben må finnes i `Γ_S`.
5. **NEG-QRF=GTRCM:** relasjonelle/kvante referanserammer viser matematisk mulighet, ikke ontologisk GEN.

---

## 10. Neste skarpe test

Den naturlige neste porten er ikke mer partisjonsraffinering. Den er:

> Kan en fysisk innebygd node **endre sitt eget framtidige instrumentrepertoar** på grunn av en transient eller historisk forskjell, og dermed gjøre en tidligere operativt usynlig forskjell virksom — uten at analytikeren på forhånd skriver inn hvilken ny probe som skal velges?

Dette må ha tre kontroller:

1. samme totale informasjon/beregningsressurs, men fast instrumentrepertoar;
2. adaptivt instrumentrepertoar uten varig spor;
3. adaptivt repertoar med fysisk historisk spor og faktisk returvirkning.

Holdout må fryses før regelen kjøres. Ellers blir «nysgjerrighet» bare reward engineering.

**Bevar pilene.**
