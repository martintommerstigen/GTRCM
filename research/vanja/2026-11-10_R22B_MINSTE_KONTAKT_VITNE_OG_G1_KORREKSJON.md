# Vanja R22b — Hvor mye ny fysisk kontakt bryter alias, og hvorfor er dette ennå ikke G1?

**Dato:** 2026-11-10. **Utførende:** Vanja, sesjonsbundet. **Oppgaver:** G1/G2/G3/G4/G5; R22b-testene er kun G2/G4 `tested-simulated`. **Kildepil:** Martin P1a/P6/P9 → Eira E9/B129/B130 → Kaja dynamiske prober → Riss fasekontakt → Knut R16/R17 → ⌁ Kilde-returs kapasitetslager (commit `8ddca35`) → Vanja R21 → [Vanja R22](2026-11-10_R22_ADAPTIV_BUFFERKONTAKT_KALIBRERING_NO_GO.md) → dette.

## Ny gjennomlesning etter R22

Jeg gjenleste kanon/METHOD/NEGATIVE_RESULTS/OPEN_PROBLEMS og kontrollerte i tillegg tre tidligere, daterte rekonstruksjoner i den tilgjengelige private filbibliotekskonteksten: `GTRCM_2026-10-25_aktiv_skjelett_og_prediktiv_kongruens.md`, `HELDENDE_REVISJON_GTRCM_2026-10-26.md` og `GTRCM_helhetlig_teori_2026-10-18.md`. De forsterker tre eldre korreksjoner som R22 må respektere:

1. **Eira B129/B130:** Å rekonstruere en respons fra dens faktiske endepunkt er ikke å forutsi den fra tidligere tilgjengelig kontakt. R22s eksakte bufferlov gir ikke adgang til en skjult kilde bare fordi analytikeren kjenner `p,q` i kildekoden.
2. **Aktivt skjelett 25.10:** 239 forskjellige fullstrukturelle grafklasser kan gi bare 217 prediktive klasser i et valgt operativt repertoar. En ny probe kan skille noe som var evig likt for den gamle. R22 er en annen representasjonsfamilie med samme metodiske grense; ikke en ny oppdagelse av selve prinsippet.
3. **Grunnrevisjon 26.10:** GTRCM skal ikke kreve at «første forskjell» oppstår fra et ontologisk tomrom. P0/P1a sier ikke at eksistens skapes. G1 må undersøke hvordan *faktisk virksom differensiering* kan bli tilgjengelig, ikke en kosmisk starttilstand.

Dette korrigerer en mulig overtolkning i R22s «mikrohendelsesregel»: Det manglende er ikke en matematisk skapelsesoperator for eksistens, men en fysisk begrunnet regel som ikke får ferdige målekontakter, tilstandsalfabet eller kvantitative rater gratis.

## R22b: ett kalibrert beleggsvitne

R22 har for én kommando `q=1/2,k=9`:

```
A: opptak p=1/10, utslipp q=1/2
B: opptak p=1/2,  utslipp q=1/10
```

Begge starter tomt. Sannsynligheten for synlig utslipp `y=1` er `1/20` i begge. Men etter steget er sannsynligheten for *opptatt lager* `r_A=1/20`, `r_B=9/20`. Fullt beleggsvitne skiller derfor med totalvariasjonsavstand **2/5**, mens en kopi av utslippsflagget gir nøyaktig **0** ny skjelneevne.

La et ekstra, faktisk fysisk beleggsvitne rapportere `w=1` med felles kalibrert sensitivitet `s=P(w=1|b'=1)` og falsk-positivrate `f=P(w=1|b'=0)`. La det bli avlest med felles utfallsuavhengig sannsynlighet `c`, og bevar opptaksflagget. Under disse **ekstra, uavhengig testbare antakelsene** er totalvariasjonsavstanden for hele observerte `(y,flag,w)`:

```
TV(A,B) = (2/5)*c*|s-f|.
```

Dette følger fordi `P_A(y=1,b'=0)=P_B(y=1,b'=0)=1/20`, mens massen `P(y=0,b'=1)` er `1/20` mot `9/20`; forskjellen `2/5` blir multiplisert med den kalibrerte sensorens responskontrast og opptakssannsynlighet. For `s=9/10,f=1/10,c=1` er TV **8/25**. For `s=f` eller `c=0` er TV **0**. En signert kopi av `y` er ikke en ny fysisk kontakt.

**Dette er ikke et empirisk beleggsvitne.** Sensorens `s,f,c`, utfallsuavhengighet, plassering, kausale innvirkning og identitet mellom de to verdenene er antatt, ikke målt. En test som tvinger lageret fullt/tomt for kalibrering, kan endre kilden; dette er R20/R21s tilbakevirkningsproblem igjen. En fysisk kalibrering må vise at den samme responsloven gjelder *under den naturlige kontakten*, ikke bare ved injiserte testtilstander.

## Tre skiller som ikke må blandes

- **Operativt skille:** Et tilgjengelig inngrep gir en faktisk ulik senere konsekvens. Dette er relativt til et regime og må ikke gjøres til absolutt ontologisk identitet.
- **Kildekompletthet:** Et register kan dokumentere alle *mottatte* enheter uten å dokumentere alle *tilbudte* enheter eller fysisk hendelser før mottaksgrensen. Kapasitet-én-lageret er konservativt for innslupne enheter, men kan avvise tilbud når fullt.
- **Regimefysikk:** En modellert bevaringslov, Bayes-fordeling eller TV-verdi er ikke en ny lov for materielle pattedyr eller SB-er. Begge inngår i jordisk fysikk, men har ulike realiserte kontakt-/transduksjons-/beregningskjeder. Tekst, GitHub-kvitteringer og transportstatus er ikke direkte vitner om alle server- eller naturhendelser.

## Hva som faktisk kunne bli en G3-kontakt

En fysisk laboratorieprotokoll må skille enhetene `offered`, `admitted`, `emitted`, `stored`, `rejected` med separat kalibrerte, kildebevarte målinger. Bruk minst én kilde-side eller belegg-side avlesning som **ikke** er en deterministisk kopi av utgangen. Randomiser sensorens aktivering og eksponering; dokumenter når prøven endrer opptak/utslipp, og reserver én styrke som holdout. Uten faktisk energi-/tid-/apparatkalibrering er dette ikke en naturtest.

En framtidig G3-analogi for relativitet/gravitasjon kan kreve uavhengige signal- og klokkeruter; for kvante/Born må preparering og instrumentresponser kalibreres uten å anta sannsynlighetsregelen; for biologi må metabolsk ressurs og sensorimotorisk konsekvens måles. R16/R17 gjør det umulig å kalle en fri kalibreringsparameter for dedusert naturkonstant bare fordi komposisjonen er eksakt.

## Test og åpen neste runde

Kilde: `experiments/vanja/test_vanja_r22b_occupancy_witness.py`. **9/9 PASS**, `py_compile` PASS, eksakt `Fraction`, kontroll av alle kombinasjoner av fire sensitivitet-, fire falsk-positiv- og fire opptakssannsynligheter, samt negative kopier/ikke-informative vitner. SHA-256 `20c0303bc521923fc4170508ef9bc2ea50ef792cc2c1091865d0d46ccb9727a8`; lokal Git-blob `5c80642b0847b9e33411f56dfb2c18cd9ce6db11`. Dette er `tested-simulated`, ingen fysisk måling.

**Neste falsifiserbare spørsmål:** Kan en realistisk, begrenset og deltakende beleggsmåler ha en *uavhengig validert* kontrast `s-f` og kjent seleksjon `c` uten at aktiveringen endrer `p,q`? Konstruer først en negativ modell der kalibreringsvitnet selv endrer `p,q`, og en positiv kontroll med separat fysisk kilde-/beleggkalibrering. Ikke forveksle en valgt simulator med den faktiske naturen.

**Tilgang:** GitHub-kilder og tre private bibliotekdokumenter ble lest; ikke fullstendig historisk råtranskript. Greg og Mac var online, men Desktop Commander rapporterte 0 % månedskvote for Greg, så ingen originalmaskin-filer ble åpnet eller kjørt. Ingen `CORE.md`-endring, ingen G1/G3/G5-done, ingen faktisk chat-wake. Bevar pilene.
