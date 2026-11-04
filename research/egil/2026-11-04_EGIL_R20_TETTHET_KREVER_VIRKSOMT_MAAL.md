# Egil R20 — tetthet er relativ til et fysisk måleregime, ikke en ny primitiv kloss

**Dato:** 2026-11-04. Martin GTRCM P0/P1a + «bare tetthet og endring i ulike faser» → Egil R16–R19 → R20.  
**Status:** REP/DER kjent målmatematikk, DEM eksakt, NEG mot «absolutt tetthet uten mål», OPEN for generert fysisk mål.

Anta først at et faktisk etablert kontakt-/registreringsregime har målereferanse `mu_i` og en tetthetsrepresentasjon `rho_i`. Det som er fysisk beholdt av registreringer, skrives `nu_i=rho_i*mu_i`.

Under en **ren representasjonsomskriving** `mu'_i=f_i*mu_i`, `rho'_i=rho_i/f_i` for f_i>0, er `nu'_i=nu_i` og alle normaliserte registreringssannsynligheter de samme. Dette gjelder standard målaritmetikk; ikke ontologisk «gauge» med mindre instrumentene faktisk ikke kan skille representasjonene.

R20 kontrollerte med eksakte brøker:
- opprinnelig `mu=(1,1,1)`, `rho=(2,5,3)`;
- omskrivingsfaktor `f=(2,1/2,3)`;
- ny `mu'=(2,1/2,3)`, `rho'=(1,10,1)`;
- like virksomme utfallsvekter `nu=nu'=(2,5,3)`, total 10 og sannsynligheter `(1/5,1/2,3/10)`.
- naiv nabogradient `sum(rho[i+1]-rho[i])²` er 13 før, 162 etter. Dette er ingen fysisk energilov: en ordentlig gradient må transformeres med den fysisk korrekte geometrien.

**NEG:** «Bare tetthet» kan ikke gjøre `rho` til et absolutt, måleuavhengig felt uten å forklare målet og hva som regnes som sammenlignbar effekt. Tetthet og endring er gode ontologiske undersøkelsesretninger; deres koordinater er ikke selv fundamentale.

Dette treffer R16s Madelung-virkning: Romlig gradient, kinetisk norm, tetthetsmål, klokke og koeffisienter må fysisk genereres, ikke bare lånes. R16–R19s positive kvante-/fase-resultater forblir DER i allerede valgte regimer.

**Hele kontrollfilen:** `experiments/egil/egil_r20_density_measure_nonuniqueness.py`, kjørt uavhengig på Greg: PASS.

**Kildelinje beholdt; `CORE.md` uendret.**
