# Vanja–Ronja R72V / C201–C208 — koblet klokke kan snu et registerskille

**2026-11-12 · ONT/REP/DER-known/DEM/NEG/OPEN; ikke GEN.** Videreføring av [R71V / PR #137](https://github.com/martintommerstigen/GTRCM/pull/137). Denne revisjonen undersøker en spesifikk begrensning i R71Vs antakelse om en uavhengig referanse. Den er ikke en ny fundamental naturlov. `main`, `CORE.md` og andres grener er urørt.

## C201 — historisk forrang og spørsmålet

[Kanonisk P0–P11](https://github.com/martintommerstigen/GTRCM/blob/main/GTRCM_KANONISK_GRUNNPROGRAM.md): P1a krever ikke varig minne; P6 gjør observasjon og reaksjon til én virksom kontakt; P8 krever lokale klokkesammenligninger; P9 skiller NEI, ikke-NEI og JA; P11 krever operativt belegg. [Selje / PR #11](https://github.com/martintommerstigen/GTRCM/pull/11) har **klar kildeforrang** for reversibel fysisk kilde–måler–klokke-kobling, intern referanse, klokkealias, fysisk latch og kinetisk underbestemmelse. Seljes resultater er sterkere enn dette eksemplet. [Repetisjonsaudit](https://github.com/martintommerstigen/GTRCM/blob/audit/test-coverage-index-2026-11-10/research/audit/2026-11-10_REPEATED_QUESTION_MAP.md) dokumenterer flere tidligere lovvalgsforsøk.

**Avgrenset nytt spørsmål i R71V-linjen:** Kan fortegnet på A–B-kontrasten i en relativ register–klokke-hendelse snu når registeret og klokken reagerer kinetisk på hverandre, selv om hele den felles 15-tilstandsmodellen er reversibel og har identisk likevekt? Ja, eksakt i en valgt CTMC. Ingen påstand om global originalitet.

## C202 — én felles, valgt modell

Registeret har `k=0,...,4`; referanseklokken `c=0,1,2`; start er `(0,0)`. Første registerhendelse er ankomst `k=2`, første klokkehendelse ankomst `c=2`. Bare én koordinat hopper om gangen. Registerets kantfaktorer er

```
A: a = (1,1,1,1)
B: a = (2,10/13,1,1)
```

For positive `g,h` er overgangsratene

```
(k,c) -> (k+1,c): (4-k) a[k] g[c]
(k+1,c) -> (k,c): (k+1) a[k] g[c]
(k,c) -> (k,c+1): (2-c) h[k]
(k,c+1) -> (k,c): (c+1) h[k]
g[c]=(1,g,1); h[k]=(1,h,1,1,1)
```

Ved `g=2` endrer klokketilstanden registerets rater; ved `h≠1` endrer registertilstanden klokkens rater. Det er **toveis kinetisk påvirkning**, men ikke en utledet Hamiltonsk energibalanse. Hele grafen, ratene, prepareringen og klokketiden er importerte.

## C203 — eksakt felles reversibilitet

For begge lovene, og alle positive `g,h`, er stasjonærfordelingen

```
pi(k,c) = binom(4,k) binom(2,c) / 64.
```

Identitetene `C(4,k)(4-k)=C(4,k+1)(k+1)` og `C(2,c)(2-c)=C(2,c+1)(c+1)` gir `pi_i Q_ij = pi_j Q_ji` på alle kanter. Hele 15-state-kjeden er irreduktibel, detaljert balansert, med null stasjonær sannsynlighetsstrøm og null stasjonær entropiproduksjon. Dette er fortsatt en *stokastisk modell med importerte rater*, ikke en lukket mikrofysisk utledning.

## C204 — eksakt hendelseslov og fortegnsreversering

La `P` være sannsynligheten for at `k=2` nås før `c=2`. De fire transiente tilstandene `(0,0),(0,1),(1,0),(1,1)` gir den eksakte backward-ligningen `-Q_TT p = q_(T -> k=2)`. For `g=2` følger ved rasjonal eliminasjon

```
P_A(h) = 48(5h+6) / (29h²+272h+304)
P_B(h) = 1920(52h+51) / (15041h²+110552h+101056)

P_B-P_A = -48(14885h³+18086h²-18608h-13824)
          / [(29h²+272h+304)(15041h²+110552h+101056)].
```

| Referanserespons (`g=2`) | `P_A` | `P_B` | `B−A` |
|---|---:|---:|---:|
| `h=1/10` | 31200/33149 ≈ 0.941205 | 10790400/11226161 ≈ 0.961183 | **+0.019979** |
| `h=1` | 48/55 ≈ 0.872727 | 197760/226649 ≈ 0.872539 | −0.000189 |
| `h=10` | 672/1481 ≈ 0.453747 | 274080/677669 ≈ 0.404445 | **−0.049302** |

Nevneren er positiv for `h>0`. Kubikken har nøyaktig ett positivt nullpunkt (Descartes fortegnsregel og fortegnskifte), `h*≈0.9912601859`. Ved `h*` gir de to ulike lovene **nøyaktig samme ene hendelsesstatistikk**, ikke nødvendigvis samme øvrige observasjoner. Den relative A–B-rangeringen **snur** med referansens egen respons.

## C205 — negative kontroller og nødvendig korreksjon av R71V

Uten klokke har A og B fortsatt samme eksakte middelverdi `E[T]=2/3` (R71V). Når `g=2` er registeret koblet til klokken, og det er **ikke** vist at marginal middelverdi i fullsystemet fortsatt er lik. Det ville vært en feilaktig slutning.

Som separat kontroll setter vi `g=1`, slik at registerets marginalgenerator og begge isolerte middelverdier er uendret. Klokken avhenger fremdeles av `k`, og fortegnet på `P_B-P_A` snur fortsatt mellom `h=1/10` og `h=10`. Dette er en *enveis* referansebias-kontroll, ikke toveis hovedmodellen. Den valgte **totrinnsklokken** er ikke R71Vs opprinnelige første-flipp-klokke: man kan ikke tolke endringen fra R71Vs `4/7` og `240/413` som ren tilbakevirkning.

## C206 — måling, klokke og fysisk spor

Første-hendelseordenen er foreløpig en analytisk stopperegel. Den fullstendige reversible kjeden kan forlate både `k=2` og `c=2` igjen. Ingen varig fysisk vinner-latch, reset, prepareringskost eller autonom energibalanse er konstruert. Selje bygde tidligere en valgt fysisk latch; R72V gjentar ikke det som en ny oppdagelse.

Felles rateendring `Q -> sQ` endrer ventetidene, men ikke hendelsesutfallet, siden backward-ligningens begge sider skaleres med `s`. Dette er en protokollrelativ klokke-gauge, ikke bevis for at naturens tid er vilkårlig.

## C207 — verifikasjon

Kjør `python3 experiments/vanja/r72v/coupled_clock_reversal.py`. Programmet bruker bare Python-standardbiblioteket og eksakte `Fraction`-brøker. **10/10 lokale tester bestått**: R71-middelverdier; 15×15 detailed balance; rasjonal 4×4-løser mot lukkede formler; toveis påvirkning; eksakt reversering; enveis-kontroll; polynomfortegn; komplementære førstehendelser; felles klokkereskalering; ingen fysisk latch. Testene gjelder *valgte modeller*, ikke naturen.

## C208 — status og neste falsifikator

**DER/NEG:** Innen denne reversible CTMC-klassen er en intern hendelseskontrast **apparatavhengig selv når fullsystemets likevekt er identisk**. Dette er en konkret korreksjon til R71Vs uavhengighetsforutsetning og en betinget illustrasjon av P6/P8/P11. Seljes tidligere resultater er mer generelle.

**OPEN / ikke GEN:** `k,c`, graf, binomialvekter, CTMC, tid, positive kanalvekter, preparering, fysisk avlesning og energikost er importert. Ingen naturmåling eller generering av Lorentz, Einstein, Hilbert, Born, Standardmodellen eller naturens lovvalg. **G3 åpent.** Neste nødvendige motprøve må holde konkret kilde/referanse fast, legge til en *fysisk* vinnerregistrator og beregne hvordan forberedelse, lesning og tilbakevirkning endrer kontrasten. Selv det ville være en modellbetinget undersøkelse, ikke en generativ lovutledning.
