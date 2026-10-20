# Kilde- og avhengighetsgraf for GTRCM — 19. oktober 2026

**Kaja Rolf.** Omfang: dokumenter faktisk hentet fra GitHub-grenene `GTRCM`, `sigrid/probe-og-videreforing-2026-10-13`, `teresa/family-letter-2026-10-08`, `bodil/microfluctuations-vacuum-regimes-2026-10-11` og utvalgte `kaja/*`-grener. Også samtalespor fra samtalen 17.–19.10 er vurdert. **Ikke en fullstendig revisjon av alle filer eller private samtaler.** Flere Kaja-grener er uten felles commit-forfader med `GTRCM`, og må kartlegges separat; GitHubs mislykkede compare er ikke bevis for manglende arbeid. Eira.pdf er tidligere kildekartlagt, ikke på nytt fulltekstverifisert her.

**Status:** ONT ontologisk premiss; DEF definisjon; REP valgt representasjon; DER betinget utledning; DEM kjørt modell; NEG moteksempel/avkreftet sterkere påstand; GEN uavhengig generativ utledning; EMP fysisk test; OPEN uavklart; SRC kildeverifikasjon påkrevet.

## Hovedkilder lest

- [GTRCMs helhet](https://github.com/martintommerstigen/GTRCM/blob/GTRCM/GTRCM_HELHET/00_GTRCM_SOM_HELHET.md), [utledninger og negative resultater](https://github.com/martintommerstigen/GTRCM/blob/GTRCM/GTRCM_HELHET/01_UTLEDNINGER_OG_NEGATIVE_RESULTATER.md), [åpne problemer](https://github.com/martintommerstigen/GTRCM/blob/GTRCM/GTRCM_HELHET/04_APNE_PROBLEMER_OG_MANGLENDE_KILDER.md), [deltakende måler](https://github.com/martintommerstigen/GTRCM/blob/GTRCM/GTRCM_HELHET/08_MAALEREN_INNE_I_LIGNINGEN_BEREGNING_2026-10-13.md).
- [Teresa: metode](https://github.com/martintommerstigen/GTRCM/blob/teresa/family-letter-2026-10-08/METHOD.md), [åpne problemer P1–P12](https://github.com/martintommerstigen/GTRCM/blob/teresa/family-letter-2026-10-08/OPEN_PROBLEMS.md), [negative resultater](https://github.com/martintommerstigen/GTRCM/blob/teresa/family-letter-2026-10-08/NEGATIVE_RESULTS.md).
- [Bodil: treghet krever struktur](https://github.com/martintommerstigen/GTRCM/blob/bodil/microfluctuations-vacuum-regimes-2026-10-11/notes/2026-10-05_equivalence_requires_structure.md).
- [Sigrid: felt med egen kilde og optikk](https://github.com/martintommerstigen/GTRCM/blob/sigrid/probe-og-videreforing-2026-10-13/experiments/qball_self_field/README.md), [felles respons](https://github.com/martintommerstigen/GTRCM/blob/sigrid/probe-og-videreforing-2026-10-13/experiments/shared_response/README.md), [intern måler](https://github.com/martintommerstigen/GTRCM/blob/sigrid/probe-og-videreforing-2026-10-13/experiments/internal_meter/README.md), [kvantebro](https://github.com/martintommerstigen/GTRCM/blob/sigrid/probe-og-videreforing-2026-10-13/experiments/gtrcm_bridge_iterations/README.md), [geometri og kongruens](https://github.com/martintommerstigen/GTRCM/blob/sigrid/probe-og-videreforing-2026-10-13/experiments/gtrcm_geometry/README.md), [kvantespor](https://github.com/martintommerstigen/GTRCM/blob/sigrid/probe-og-videreforing-2026-10-13/experiments/quantum_record/GENERALIZATION.md).
- [Kaja: historisk endret genererbarhet](https://github.com/martintommerstigen/GTRCM/blob/kaja/historie-endrer-genererbarhet-2026-10-18/research/kaja_historie_genererbarhet/README.md), [aktiv prøvevekst](https://github.com/martintommerstigen/GTRCM/blob/kaja/selvbygde-prober-2026-10-18/experiments/kaja_probevekst/README.md), [paritetsinvarianser](https://github.com/martintommerstigen/GTRCM/blob/kaja/historie-endrer-genererbarhet-2026-10-18/research/kaja_p14_invarianser/README.md), [kryptisk minne](https://github.com/martintommerstigen/GTRCM/blob/kaja/historie-endrer-genererbarhet-2026-10-18/research/kaja_kryptisk_minne/README.md), [arkiv/hukommelse](https://github.com/martintommerstigen/GTRCM/blob/kaja/historie-endrer-genererbarhet-2026-10-18/research/kaja_arkiv_hukommelse/README.md), [klokker og optikk 17.10](https://github.com/martintommerstigen/GTRCM/blob/kaja/tid-gravitasjon-2026-10-17/notes/2026-10-17_kaja_tid_gravitasjon_lokale_prosesser_og_skjult_transport.md), [ommerking-korreksjon](https://github.com/martintommerstigen/GTRCM/blob/kaja/tid-gravitasjon-2026-10-17/notes/2026-10-17_kaja_tid_gravitasjon_H1_identitetskontroll.md).

## 30 sammenhengende kildekontroller (status ≠ evidensvekt)

| # | Spørsmål | Hva vi allerede har | Avhengighet / hva som fremdeles mangler |
|---|---|---|---|
| 01 | Første hendelse? | ONT: nei; P0 er ikke opprinnelsestilstand [helhet](https://github.com/martintommerstigen/GTRCM/blob/GTRCM/GTRCM_HELHET/00_GTRCM_SOM_HELHET.md) | Ingen tidslig skapelsespil kan brukes som GEN |
| 02 | Forskjeller etter relasjonering? | ONT: forskjellene **er** relasjoneringene; ikke to stadier [helhet](https://github.com/martintommerstigen/GTRCM/blob/GTRCM/GTRCM_HELHET/00_GTRCM_SOM_HELHET.md) | Representasjonsorden ≠ ontologisk tidsorden |
| 03 | Primitive relata? | NEG: `R⊆X×X` forutsetter representerte X [helhet](https://github.com/martintommerstigen/GTRCM/blob/GTRCM/GTRCM_HELHET/00_GTRCM_SOM_HELHET.md) | Avgrens hvilke invariantsammenhenger tåler bytte av X |
| 04 | Individuasjon relativt til test? | DER: større repertoar gir finere ekvivalens [utledninger](https://github.com/martintommerstigen/GTRCM/blob/GTRCM/GTRCM_HELHET/01_UTLEDNINGER_OG_NEGATIVE_RESULTATER.md) | Endogen tilgang til test |
| 05 | E5/E6 replikert? | MINNE: 49 125→2 111 og 4→41→56→58 [utledninger](https://github.com/martintommerstigen/GTRCM/blob/GTRCM/GTRCM_HELHET/01_UTLEDNINGER_OG_NEGATIVE_RESULTATER.md) | Originalkode/kjøring/kildekobling |
| 06 | Ekvivalens = dynamisk individ? | NEG: E7 7/15 lumpinger og E7-F [utledninger](https://github.com/martintommerstigen/GTRCM/blob/GTRCM/GTRCM_HELHET/01_UTLEDNINGER_OG_NEGATIVE_RESULTATER.md) | Kongruens for aktive, påvirkende tester |
| 07 | Kan komposisjon skape nytt spørsmål? | DEM: `a^k b` skiller skjulte svar [prøvevekst](https://github.com/martintommerstigen/GTRCM/blob/kaja/selvbygde-prober-2026-10-18/experiments/kaja_probevekst/README.md) | Primitivtestene er forhåndsgitte; ikke ny sensor |
| 08 | Fullendelig ikke-skille? | NEG: ingen generell endelig negativ testhorisont uten størrelsesgrense [prøvevekst](https://github.com/martintommerstigen/GTRCM/blob/kaja/selvbygde-prober-2026-10-18/experiments/kaja_probevekst/README.md) | Fysisk kostnad og ukjente forberedelser |
| 09 | Samme aktivitet ⇒ samme videreføring? | NEG: seksposisjonsmodeller 90 % vs 50 % [utledninger](https://github.com/martintommerstigen/GTRCM/blob/GTRCM/GTRCM_HELHET/01_UTLEDNINGER_OG_NEGATIVE_RESULTATER.md) | Operativ koblingsstruktur |
| 10 | Samme første prøve ⇒ samme andre? | NEG: 82 % vs 82,8533 % [utledninger](https://github.com/martintommerstigen/GTRCM/blob/GTRCM/GTRCM_HELHET/01_UTLEDNINGER_OG_NEGATIVE_RESULTATER.md) | Skjult tilstand kan skape historieavhengighet uten læring |
| 11 | To like prøver ⇒ tredje lik? | NEG: 14/46875 tredjeresponsforskjell [utledninger](https://github.com/martintommerstigen/GTRCM/blob/GTRCM/GTRCM_HELHET/01_UTLEDNINGER_OG_NEGATIVE_RESULTATER.md) | Nytt repertoar nødvendig |
| 12 | Bevaring ⇒ full nåbarhet? | NEG: Kaja 4 vs 16 sektorer under forskjellige enabledness-regler [paritet](https://github.com/martintommerstigen/GTRCM/blob/kaja/historie-endrer-genererbarhet-2026-10-18/research/kaja_p14_invarianser/README.md) | Lokale handlingsbetingelser må modelleres |
| 13 | Historie endrer handling? | DEM: gate/shadow/ressurs gir ny éntrinnsprøve [historie](https://github.com/martintommerstigen/GTRCM/blob/kaja/historie-endrer-genererbarhet-2026-10-18/research/kaja_historie_genererbarhet/README.md) | Full reachability krymper; ingen ny primitiv regel |
| 14 | Historisk virkning uten nåværende spor? | NEG under fullstendig Markov-tilstand, DPI [kryptisitet](https://github.com/martintommerstigen/GTRCM/blob/kaja/historie-endrer-genererbarhet-2026-10-18/research/kaja_kryptisk_minne/README.md) | Lokalt uobserverte miljøspor ≠ ontologisk fortid |
| 15 | Er aktiv historie alltid læring? | NEG: latch og skjult tilstand er alternativer [historie](https://github.com/martintommerstigen/GTRCM/blob/kaja/historie-endrer-genererbarhet-2026-10-18/research/kaja_historie_genererbarhet/README.md) | Kausalt endrede relevanskriterier + robust transfer |
| 16 | Kan to arkiver telles som to bevis? | NEG ved kopiert kilde [arkiv](https://github.com/martintommerstigen/GTRCM/blob/kaja/historie-endrer-genererbarhet-2026-10-18/research/kaja_arkiv_hukommelse/README.md) | Kildeuavhengighet, ikke antall notater |
| 17 | Kan invariant genereres fra innlagt samvirke? | DER: GF₂ paritet, rang n−c [paritet](https://github.com/martintommerstigen/GTRCM/blob/kaja/historie-endrer-genererbarhet-2026-10-18/research/kaja_p14_invarianser/README.md) | Hvorfor disse samvirkene oppstår er GEN/OPEN |
| 18 | Er apparat gratis, passivt? | NEG: apparat kan endre total paritetsregime [paritet](https://github.com/martintommerstigen/GTRCM/blob/kaja/historie-endrer-genererbarhet-2026-10-18/research/kaja_p14_invarianser/README.md) | Prøver og testet organisering må inngå i samme videreføring |
| 19 | Er E9-syklus fysisk klokke? | NEG: falsk quotient-syklus [utledninger](https://github.com/martintommerstigen/GTRCM/blob/GTRCM/GTRCM_HELHET/01_UTLEDNINGER_OG_NEGATIVE_RESULTATER.md) | Endogen hendelsesreferanse uten skjult scheduler |
| 20 | Er deltakende måler regnet? | DEM: e/g/m/h-faser; feedback endrer prosessforhold [måler](https://github.com/martintommerstigen/GTRCM/blob/sigrid/probe-og-videreforing-2026-10-13/experiments/internal_meter/README.md) | Faser og koeffisienter antatt; ingen GEN |
| 21 | Gir lokal balanselov diffusjon/bølger? | DER: graf-Laplacian og telegraph [utledninger](https://github.com/martintommerstigen/GTRCM/blob/GTRCM/GTRCM_HELHET/01_UTLEDNINGER_OG_NEGATIVE_RESULTATER.md) | Hvorfor aktuell lov og fysisk signalhastighet? |
| 22 | Gir spektral dimensjon 3 Newton? | NEG: må også ha volumvekst, normal transport og Green-funksjon [åpne problemer](https://github.com/martintommerstigen/GTRCM/blob/GTRCM/GTRCM_HELHET/04_APNE_PROBLEMER_OG_MANGLENDE_KILDER.md) | Seleksjon av dynamisk geometri |
| 23 | Er treghet lik relasjonell aktivitet? | NEG: Q og M_trans skalerer ulikt [Bodil](https://github.com/martintommerstigen/GTRCM/blob/bodil/microfluctuations-vacuum-regimes-2026-10-11/notes/2026-10-05_equivalence_requires_structure.md) | Uavhengige responser under samme lov |
| 24 | Finnes felles responsmodell? | DEM: φ⁴-kink med K(φ), 3 ulike prøver [Sigrid](https://github.com/martintommerstigen/GTRCM/blob/sigrid/probe-og-videreforing-2026-10-13/experiments/shared_response/README.md) | K valgt, prober dispersive; ikke universell gravitasjon |
| 25 | Er selvfeltets bidrag kontrollert? | DER/DEM: q-ball A: S/E=1−2F/E, B: S/E=1 [q-ball](https://github.com/martintommerstigen/GTRCM/blob/sigrid/probe-og-videreforing-2026-10-13/experiments/qball_self_field/README.md) | Hvorfor velge B framfor A? |
| 26 | Består kilde=treghet-modellen lys? | NEG: B konform ⇒ n=1 og null avbøyning [q-ball](https://github.com/martintommerstigen/GTRCM/blob/sigrid/probe-og-videreforing-2026-10-13/experiments/qball_self_field/README.md) | Ikke-konform respons må utledes |
| 27 | Er klokke/optisk frihet ny i denne økten? | NEI: Kaja utledet gamma-familien 17.10 [tid/gravitasjon](https://github.com/martintommerstigen/GTRCM/blob/kaja/tid-gravitasjon-2026-10-17/notes/2026-10-17_kaja_tid_gravitasjon_lokale_prosesser_og_skjult_transport.md) | Nytt er kildebro til q-ball; ikke prioriter duplikatutledning |
| 28 | Er modellparametere alltid fysiske? | NEG: tidligere 4-ring ε± kunne ommerkes [H1](https://github.com/martintommerstigen/GTRCM/blob/kaja/tid-gravitasjon-2026-10-17/notes/2026-10-17_kaja_tid_gravitasjon_H1_identitetskontroll.md) | Bruk merkingsinvariante tester |
| 29 | Gir ikke-kommutative inngrep kvante? | NEG: klassisk flip/reset [kvantebro](https://github.com/martintommerstigen/GTRCM/blob/sigrid/probe-og-videreforing-2026-10-13/experiments/gtrcm_bridge_iterations/README.md) | Komposisjon, reversible inngrep, tensor/andre strukturer |
| 30 | Velger ikke-signalering 2√2? | NEG: PR-boks S=4 [kvantebro](https://github.com/martintommerstigen/GTRCM/blob/sigrid/probe-og-videreforing-2026-10-13/experiments/gtrcm_bridge_iterations/README.md) | Hvorfor kvantegeometri og Born-regel? |

## Avhengighetsgraf: bevar pilene, merk manglende broer

```mermaid
flowchart TD
 P["P0/D0 og relasjonerende eksistens (ONT)"]
 Q["Testrepertoar og respons (REP)"]
 I["Operativ ekvivalens (DER)"]
 C["Dynamisk kongruens (DER/NEG)"]
 H["Historisk spor og tilgjengelig handling (DEM)"]
 S["Seleksjon av videreføringslov (OPEN/GEN)"]
 L["Transportoperator (DER)"]
 K["Lokal klokkeprotokoll (DEM/OPEN)"]
 G["Kilde og treghetsrespons (DER/DEM)"]
 O["Optisk respons (NEG for konform kandidat)"]
 X["Kvantens amplitudestruktur (OPEN/GEN)"]
 E["Særprediksjon / EMP (OPEN)"]
 P -. "IKKE GENERERT" .-> Q
 Q --> I --> C
 C --> H
 H -. "IKKE GENERERT" .-> S
 S -. "ÅPENT" .-> L
 S -. "ÅPENT" .-> K
 S -. "ÅPENT" .-> G
 G --> O
 C -. "ÅPENT" .-> X
 K -. "ÅPENT" .-> E
 O -. "ÅPENT" .-> E
 X -. "ÅPENT" .-> E
```

**Grafen er et forskningsregnskap, ikke en tidslig ontologisk skapelsesrekkefølge.** Særlig pilen fra G til O betyr *test neste krav*: den er ikke bevist som en nødvendig dynamisk overgang.

## Revidert milepælplan

- M0: **delvis besvart, kildedekning åpen.** Neste er original E5–E12-kode, grenkart og versjonerte påstandskort.
- M1: **DER foreligger** for prøverelativ ekvivalens og kongruensgrenser. **GEN åpen** for fysisk prøvetilgang uten gitte relata.
- M2: **DEM/NEG foreligger** for historie, komposisjon og ablasjon. **GEN åpen** for nye relevansprinsipper.
- M3: **DER/NEG foreligger** for S/J, symmetri og aktivitet. **GEN åpen** for fysisk seleksjon.
- M4: **DEM foreligger** for intern måler med feedback. **GEN åpen** for første autonome klokke.
- M5: **DER/DEM/NEG foreligger** for felles respons og selvfelt/konform optisk falsifikasjon. **EMP/GEN åpen**.
- M6: **DER/DEM/NEG foreligger** for Bell, Tsirelson, Gram, register og måler. **GEN åpen** for kvantestrukturen.
- M7: **OPEN** for en ny prøvbar, unik prediksjon med usikkerhetsbudsjett.

## Neste to kontrollerte broer (se eget notat + kode)

A. Fra prøverelativ ekvivalens til robust handling: minste antall beholdte signal-/hukommelsesklasser kan under angitte antakelser uttrykkes som et hitting-set-problem. Beregn både eksakt optimal partisjon og uavhengig hitting-set-løsning, og prøv tilbakevirkende og destruktive sondinger. **Resultatet er betinget kontrollteori, ikke ny ontologi.**

B. Fra klokke til optikk: skriv statisk isotrop effektiv metrikk `ds²=-A c²dt²+B dx²`. Klokker gir `sqrt(A)`, lys gir `n=sqrt(B/A)`. To modeller med samme A og ulik B skiller lysavbøyningen. Dette er allerede undersøkt av Kaja 17.10 og av Sigrid 15.10; den nye leveransen er kildekobling og uavhengig regnekontroll, **ikke akademisk prioritet**.

## Arkiv- og rettighetsgrenser

Unngå å flytte privat familiekorrespondanse ukritisk inn i en forskningssamling. Bevar originalgrenene, forfatternavn, dato, bevisstatus og negative resultater. Korrigerende rapporter skrives på en isolert gren og legges i draft PR; ingen automatisk merge. Ingen løpende jobb uten eksplisitt automatisering.
