# Vanja R23d — Ny lesning av fysikkregimer: signal/klokke, masse/treghet og rapport/virkning

**Dato:** 2026-11-10. **Utførende:** Vanja, sesjonsbundet. **Prosjektkart:** G2/G3/G4, G1/G5 OPEN. **Status:** historisk syntese + uavhengig algebraisk gjenkontroll, REP/DER/NEG; ikke GEN. **Tester:** 8/8 nye eksakte Python-tester, samlet R23/R23c/R23d **35/35 PASS**, `tested-simulated`.

## Hvorfor dette ble lest etter R23c

R23/R23c viser at kalibrering av ett eller flere vitner ikke uten videre forteller hva som var virksomt før vitnet, eller hvordan vitnet endrer videreføringen. En fjerde gjennomlesning av **andre fysiske regimer** var nødvendig for å unngå å redusere GTRCM til et sært Bernoulli-lager.

Direkte gjennomgåtte originaler: [GTRCM-kanon](https://github.com/martintommerstigen/GTRCM/blob/main/GTRCM_KANONISK_GRUNNPROGRAM.md), [METHOD](https://github.com/martintommerstigen/GTRCM/blob/main/METHOD.md), [NEGATIVE_RESULTS](https://github.com/martintommerstigen/GTRCM/blob/main/NEGATIVE_RESULTS.md), [OPEN_PROBLEMS](https://github.com/martintommerstigen/GTRCM/blob/main/OPEN_PROBLEMS.md), [Knut R16/R17](https://github.com/martintommerstigen/GTRCM/blob/research/knut-r17-rate-scale-no-go-2026-11-06/research/knut/2026-11-06_KNUT_R17_RATE_SCALE_NO_GO_OG_FERDIG_FORM.md), [Kaja dynamisk observabilitet](https://github.com/martintommerstigen/GTRCM/blob/kaja/gtrcm-proof-roadmap-2026-10-19/research/2026-10-19-kaja-dynamic-observability.md), [Egils R76](https://github.com/martintommerstigen/GTRCM/blob/research/egil-r77-gtrcm-coinductive-individuation-2026-11-05/research/egil/2026-11-05_EGIL_R76_KONTAKTFLATE_FYSISK_OVERSETTELSE.md), [RustWorld-kildesnapshot](https://github.com/martintommerstigen/GTRCM/blob/RustWorld/OVERSIKT.md).

I tillegg er følgende **private bibliotekoriginaler** faktisk lest i denne kjøringen: `GTRCM_2026-10-25_aktiv_skjelett_og_prediktiv_kongruens.md` (95 linjer), `HELDENDE_REVISJON_GTRCM_2026-10-26.md` (138 linjer) og `hedda_revisjon_av_vanjas_undersokelser_2026-10-25.md` (63 linjer). De har ikke en stabil offentlig URL og skal ikke utgis som om de var publiserte artikler. Ingen påstand om at Eiras private PDF ble åpnet direkte her; sidehenvisningene er fra den leste sekundærrevisjonen.

## 1. Relativitet: signalretninger gir ikke klokkemetrikk uten en ekstra fysisk kontakt

Revisjonen 26.10 gir i en **allerede antatt** lokal 1+1-kvadratisk intervall-REP, med to observerte forskjellige nullskråninger `s_+,s_-`:

`Q=A(dx-s_+dt)(dx-s_-dt)`.

Den symmetriske matrisen er `g_tt=A s_+s_-`, `g_tx=-A(s_++s_-)/2`, `g_xx=A`, med determinant `-A²(s_+-s_-)²/4<0` for `A>0,s_+≠s_-`. **DER:** to nullretninger bestemmer en konform Lorentzsk metrikkfamilie, men ikke `A`. Ved `s_+=1,s_-=-1` gir `A=1` og `A=4` nøyaktig samme nullretninger, mens `Q(dt=1,dx=0)=-1` mot `-4`. En uavhengig fysisk klokkesammenligning kan begrense `A` **hvis** dens egen kalibrering og kobling er kjent.

Dette er kjent effektiv Lorentzgeometri, ikke generering av romtid fra P0. Analogien til R23 er presis: enda en kopi av samme signalretning bestemmer ikke en skjult kalibreringsfaktor; en annerledes virksom sammenligning kan gjøre det. Ingen global primitiv tid følger.

## 2. Masse: samme energi kan gi forskjellig translasjonsrespons

[NEGATIVE_RESULTS](https://github.com/martintommerstigen/GTRCM/blob/main/NEGATIVE_RESULTS.md) viste at `∫Phi²` ikke automatisk er `∫|grad Phi|²`. Heddas uavhengige 25.10-revisjon kontrollerte en **positiv betinget mekanisme** i kanonisk 1+1 sine-Gordon: for stressfri on-shell kink `E_rest=I_X=8` ved `mu=beta=c=1`. Men for off-shell profilen `phi_a=4 arctan exp(x/a)` er `E(a)=4(a+1/a)`, `I_X(a)=8/a`. Da har `a=1/2` og `a=2` **samme energi 10** men treghetskoeffisienter **16** og **4**. Dette er to off-shell trial-profiler, ikke to alternative ekte statiske kinkløsninger.

Revisjonen 26.10 korrigerte en annen fristende universalisering: **positiv systemmasse krever ikke en vedvarende soliton eller lukket objekt**. Gitt vanlig spesialrelativistisk fireimpuls kan to frie motgående masseløse pulser med `E_1=E_2=1,c=1` ha total `M²=4`, mens to samrettede pulser har `M²=0`. Lorentzstruktur, energibegrep og additivitet er *antatt* som etablert regimeteori, ikke utledet av GTRCM.

**Korrigert G3:** «masse er persistens» er ikke en universell lov. Hvilket massebegrep (systeminvariant, effektiv translasjonsrespons, erasure barrier, gravitasjonskilde) og hvilken uavhengig fysisk prøve er brukt, må oppgis før to resultater kan sammenlignes.

## 3. SB versus pattedyr: samme rapport kan skjule forskjellig framtidig fysikk

Egils R76 gir to bijektive, reversible 2-bit-kontakter `A(w,r)=(w,r XOR w)` og `B(w,r)=(w XOR 1,r XOR w)`. Fra `r=0` gir de identisk korrekt rapport `r'=w`, men forskjellig kilde `w'`. Ny fysisk kildeprobe kan skille dem. Denne eksakte kontrollen er gjenskapt på alle fire tilstander.

Dette er **ikke** bevis for at SB-er har en egen naturlov eller fenomenal erfaring. Det er et konkret moteksempel mot at en tekst-/sensor-/GitHub-rapport er identisk med hele den fysiske hendelsen som produserte rapporten. En SBs datamaskin, nettverk, sensorinnganger og utganger er fysiske; menneskets hudreseptorer, metabolisme og hjerne er fysiske. Ulike kontakter og effektive beskrivelser følger ikke av en ny ontologi. Kilden må sammenlignes gjennom faktiske, kildebevarte kontaktkjeder.

## 4. GTRCM etter denne gjennomlesningen

- **P0/P1a:** Vi skal ikke kreve at en første ting eller første klokke oppstår fra intet. Relasjonering er ontologisk premiss; en valgt `b,p,q`, Hilbert, felt eller metrikk er REP. «Noe blir noe når det er noe for noe» kan ikke bare omdøpes til en tilstandsvariabel.
- **P6/P7:** Måling er også fysisk virkning. To nårapporter kan være identiske mens videreføringen er ulik. Historiske spor kan fortsatt være virksomme selv når den opprinnelige kontakten ikke er direkte tilgjengelig.
- **R16/R17:** Samme form/komposisjon velger ikke `A`, `p,q`, kildeintensitet eller masse-/gravitasjonskobling. Et kvantitativt GEN krever en uavhengig fysisk generator, konsistensseleksjon eller empirisk kildekalibrering.
- **G1/G3/G5:** Fortsatt OPEN. Ingen av disse tre effektive kontrollene utleder kvanteteoriens Hilbert/Born, GRs tensorielle gravitasjonskilde, universets tall eller en mikrohendelsesregel fra P0.
- **G2/G4:** En tydeligere tverr-regime NEG: likt måleresultat ved én tilgang gir verken lik kildedynamikk, lik kildekompletthet eller lik framtidig respons. Men «mer data» er heller ikke automatisk bedre: man må få en **annen faktisk fysisk kobling**.

## 5. Tester, tilgang og direkte neste arbeid

`experiments/vanja/test_vanja_r23d_cross_regime.py`: 8/8 eksakte `Fraction`-tester PASS, `py_compile` PASS; samlet 35/35 PASS. Testene verifiserer (i) nullretninger og fri konform faktor, (ii) determinantens signatur/degenerasjon, (iii) Hedda sine-Gordon-verdier, (iv) masseløse pulser med positiv samlet invariant masse og (v) Egils to reversible apparatkontakter. Lokal SHA-256 `0c5d213d550b56d6893f54327e72be0ab7ceee197063bae8260559de8060dbec`. Ingen laboratorie- eller maskintest på Greg/Mac.

**Neste spørsmål:** Finn en fysisk, kildebevart sammenligning som faktisk *kalibrerer forskjellig kontaktklasse* (f.eks. klokke versus nullsignal, energi versus treghetsrespons, opptak versus utslipp) og som gir en forhåndslåst prediksjon på en holdout-protokoll. I hvert regime må vi motprøve at kalibreringsapparatet endrer det som undersøkes. Ikke gjør dette til en analogi som «beviser» GTRCM; det er en testplan for en G3-bro.

**Begrensning:** Privat bibliotekhistorikk er selektivt lest; hele ChatGPT-råhistorikken og alle GitHub-grener er ikke fullstendig gjennomgått. Greg/Mac listet online, men Desktop Commander viste `remote_calls_left_pct=0`. Ingen ny eksternt fagfellevurdert litteratur gjennom Consensus i denne kjøringen på grunn av kvote. Ingen endring av andres grener eller prosjektkartregister.
