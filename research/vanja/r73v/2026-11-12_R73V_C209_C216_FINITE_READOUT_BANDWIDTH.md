# Vanja–Ronja R73V / C209–C216 — målebåndbredde kan snu en fysisk lovkontrast

**2026-11-12 · ONT/REP/DER-known/DEM/NEG/OPEN; ikke GTRCM-GEN.** Stacked på [R72V / PR #138](https://github.com/martintommerstigen/GTRCM/pull/138). Ingen naturmålinger, ingen endring i `CORE.md` eller `main`.

## C209 — kilderetur før ny påstand

[Kanonisk P0–P11](https://github.com/martintommerstigen/GTRCM/blob/main/GTRCM_KANONISK_GRUNNPROGRAM.md) sier at P1a ikke forutsetter minne, P6 forbyr en privilegert ekstern observatør, P7 beskriver historie som nåværende konsekvens, P8 krever lokal klokkekontakt, P9 skiller NEI/ikke-NEI/JA og P11 krever operativt belegg.

**Historisk forrang:** [Selje PR #11](https://github.com/martintommerstigen/GTRCM/pull/11) etablerte allerede en sterkere kinetisk lovunderbestemmelse, fysisk måler, intern klokke og en valgt vinner-latch. [R71V / PR #137](https://github.com/martintommerstigen/GTRCM/pull/137) hadde en uavhengig referanse; [R72V / PR #138](https://github.com/martintommerstigen/GTRCM/pull/138) gjorde register og klokke toveis kinetisk koblet, men stoppet ved en matematisk *første terskel*-regel uten endelig detektorrespons. [Repetisjonskartet](https://github.com/martintommerstigen/GTRCM/blob/audit/test-coverage-index-2026-11-10/research/audit/2026-11-10_REPEATED_QUESTION_MAP.md) viser at lovvalg, observatør og klokke er undersøkt mange ganger.

**Avgrenset spørsmål:** Holder R72Vs A/B-rangering når deteksjon tar endelig tid og den underliggende prosessen kan forlate terskelen før registrering? Svaret er nei, for en eksplisitt valgt protokoll. Dette er et nytt eksakt *eksempel i R72V-linjen*, ikke et universelt teorem om naturens detektorer.

## C210 — én valgt kilde, klokke og måleport

Behold R72Vs 15-state kontinuerlige Markovkjede med `k=0..4`, `c=0..2`, preparering `(0,0)`, registerlovene

- A: `a=(1,1,1,1)`;
- B: `a=(2,10/13,1,1)`.

Kantene er `(k,c)->(k+1,c)` med rate `(4-k)a[k]g_c`, tilbake med `(k+1)a[k]g_c`; klokkekanter har rater `(2-c)h_k` og `(c+1)h_k`. Velg `g=2,h=1`. Det er R72Vs toveis *mulige* koblingsstruktur, men ved akkurat `h=1` er registerets tilbakevirkning på klokkens rate numerisk nøytral; ikke kall dette en demonstrert ikke-triviell toveis påvirkning ved denne parameterverdien.

Legg til en registreringsvariabel `w in {0,R,C}`. Så lenge `w=0`, fortsetter `(k,c)` å utvikle seg. En registerport fyrer med rate `epsilon*ar` bare når `k>=2`, og en klokkeport med `epsilon*ac` bare når `c>=2`. Første fyring setter `w=R` eller `w=C` og avslutter protokollen. `epsilon>0` er valgt detektorhastighet; `ar,ac>0` er valgte følsomheter.

Dette kan representeres som en **45-state kjede med absorberende vinnerregistre**, men programmet løser kun den eksakte 15-state *ulåste* delmatrisen. Den absorberende protokollen er ikke en lukket, reversibel, endelig-energi fysisk latch. Reset, lesning, energikost og eventuell tilbakevirkning fra porten på kilde/klokke er fortsatt importert/utelatt. Det er viktig for P6.

## C211 — eksakt løsing uten en første-hendelses-orakelregel

La `Q` være R72Vs 15×15 generator, `r_i=epsilon*ar*1[k_i>=2]` og `c_i=epsilon*ac*1[c_i>=2]`. For sannsynligheten `u_i` for at *registerporten faktisk registrerer først*, gir den kontinuerlige kjedens backward-ligning

```
[diag(r+c)-Q] u = r
P_R = u_(0,0).
```

Alle koeffisienter er rasjonale ved rasjonale parametere. Den kjørbare kontrollen bruker bare `fractions.Fraction` og eksakt Gauss-eliminasjon. Dette er vanlig Markov-/absorpsjonsmatematikk anvendt på R72V, ikke ny matematikk eller GTRCM-GEN.

## C212 — resultatet: endelig målehastighet snur fortegnet

Med `g=2,h=1,ar=ac=1`:

| Detektorhastighet epsilon | P_A(registrert R først) | P_B(registrert R først) | B-A |
|---:|---:|---:|---:|
| 0.01 | 0.734288128 | 0.734303795 | +0.000015667 |
| 1 | 0.790956547 | 0.791596438 | **+0.000639891** |
| 10 | 0.854981884 | 0.855446968 | +0.000465084 |
| 68 | 0.869482224 | 0.869483576 | +0.000001352 |
| 69 | 0.869526498 | 0.869525532 | **−0.000000966** |
| 100 | 0.870476693 | 0.870424182 | **−0.000052511** |

Tallene i tabellen er avrundinger av eksakte rasjonale løsninger. Fortegnene og de fire store brøkene ved epsilon=1,100 testes **eksakt**. Siden den rasjonale funksjonen `P_B(epsilon)-P_A(epsilon)` er kontinuerlig for `epsilon>0`, finnes minst én likhetsverdi **mellom 68 og 69**. Ingen global entydighet for roten er påstått.

**Uavhengig toveis kontroll, h=11/10:** Hovedtabellen ved h=1 er bevisst en enklere, enveis-effektiv kontroll (g=2, men h=1 gir ingen faktisk rateendring fra register til klokke). Vi testet derfor også **g=2, h=11/10**, hvor begge retninger endrer overgangsrater. Eksakt rasjonalregning gir ved epsilon=1: `P_A≈0.787800`, `P_B≈0.787904`, altså `B-A≈+0.000103794`. Ved epsilon=10: `P_A≈0.848102`, `P_B≈0.846937`, altså `B-A≈−0.001164922`. Fortegnet snur også i en ikke-trivielt toveis kinetisk koblet modell. Testen verifiserer de fire **eksakte brøkene** og begge påvirkningsretninger. Dette er fremdeles ikke en autonom energibalanse for detektoren.

**NEG:** Den samme kilde-/klokkeprepareringen og de samme to alternative ratelovene kan gi motsatt A/B-kontrast når bare detektorhastigheten endres. R72Vs idealiserte terskelhendelse er ikke automatisk identisk med en endelig fysisk avlesning.

## C213 — to kontroller som binder fortolkningen

**Rask detektor.** Når `epsilon -> infinity`, vil første opphold ved `k>=2` eller `c>=2` registreres før retur med sannsynlighet som går mot 1. Dermed nærmer `P_R` seg R72Vs *første terskel*-sannsynlighet. Ved `h=1` er disse `P_A=48/55` og `P_B=197760/226649`, altså **B<A**. Den eksakte kontrollen bruker epsilon=100000 og verifiserer tilnærmingen.

**Langsom detektor.** Før måling har begge lovene samme irreduktible, detaljert balanserte fordeling `pi(k,c)=C(4,k)C(2,c)/64`. Sett `r=epsilon*r0, c=epsilon*c0`. Fra `(epsilon*D-Q)u=epsilon*r0` følger `Qu->0` når epsilon går mot null, så `u` blir konstant. Multipliser med `pi` og bruk `pi Q=0`:

```
lim_(epsilon->0) P_R = pi(r0)/pi(r0+c0)
                       = 11*ar / (11*ar + 4*ac).
```

Ved like portfølsomheter er grensen **11/15**, uavhengig av A/B. Ved `ar=2,ac=1` er den **11/13**. Dette er et betinget ergodisk resultat: En treg registrator gjennomsnittsberegner de samme likevektsoppholdene og mister den kinetiske forskjellen, selv om ratelovene er ulike. Fysisk ressursbruk ved ekstremt lang observasjon er ikke modellert.

## C214 — hva som faktisk er skilt

En *terskelpassering* er ikke en *registrert hendelse*. En *registrert hendelse* er heller ikke automatisk et varig, fysisk lesbart minne. I modellen kan terskelen forlates før porten reagerer; etter at porten har reagert, antas en absorberende slutt uten fysisk reset. En virkelig port kan endre kilde/klokke allerede før fyring. Dermed er dette en **måleprotokollbetinget forskjell**, ikke en universell detektorlov.

En operativ falsifikator for akkurat denne valgte modellen ville være å holde preparering, `g,h`, register-/klokkeprosess og portfølsomheter kalibrert og variere kun detektorhastigheten. Dersom de relative frekvensene ikke følger den forhåndsbestemte kurven, er modellen avvist i dette regimet. En slik naturmåling er ikke gjennomført.

## C215 — reproduserbarhet

Kjør `python3 experiments/vanja/r73v/finite_detector_latency.py`. Syv `unittest`-grupper, inkludert (1) felles 15-state detailed balance; (2) eksakte rasjonale sannsynligheter og motsatt fortegn; (3) eksakt fortegnsbrakett 68–69; (4) R72Vs idealgrense; (5) likevektsbasert treg detektor og asymmetrisk port; (6) eksakt toveis-koblet fortegnsreversering ved h=11/10; (7) ugyldige rater og variasjon av h. Standardbiblioteket er nok. Dette kontrollerer matematikk for en valgt modell, ikke naturfysikk.

## C216 — GTRCM-konsekvens og neste grense

**P6/P11:** En måleprotokolls *dynamiske følsomhet* kan være avgjørende for hva som faktisk blir virksom forskjell for en annen deltaker. Men en absorberende avlesningsregel er fortsatt en representert protokoll, ikke en utledet ontologisk hendelse. Dette resultatet må ikke kalles «observatøren fullt innlemmet» eller «ny naturlov».

**Åpent G3:** Kilde, tilstander, positive rater, klokke, preparering, port, irreversibel latch, reset, temperatur, energikost, kvantemåling, romtid og lovseleksjon er ikke generert fra P0–P11. Seljes tidligere fysiske latch og hans underbestemmelsesresultat har kildeforrang. Neste egentlige fysikkproblem er å modellere en *endelig reversibel detektor med fysisk tilbakevirkning og ressursregnskap*, og å undersøke om den målbare kontrasten overlever uten en ekstern absorpsjonsregel. Enda viktigere er fortsatt hvorfor naturen realiserer akkurat én lovfamilie.

**Status: DER-known/DEM/NEG/OPEN, ikke GEN. CORE.md urørt.**
