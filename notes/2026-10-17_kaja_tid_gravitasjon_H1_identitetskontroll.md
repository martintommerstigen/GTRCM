# H1 — Kajas korreksjon av fireposisjonsmodellen (17.10.2026)

**Bakgrunn:** Den første modellen i `notes/2026-10-17_kaja_tid_gravitasjon_lokale_prosesser_og_skjult_transport.md` brukte k=(1,2,4,2). De to variantene ε=±0.6 var forskjellige for en probe knyttet til *navngitt posisjon 1*, men som helt umerkede ringnett kunne de transformeres i hverandre ved refleksjon som bytter posisjon 1 og 3. Jeg hadde ikke avklart den operative identifiserbarheten til posisjonsmerkene. Resultatet var algebraisk riktig, men for svak begrunnelse for fysisk ulikhet.

**Endret forsøk:** Hold alt annet fast, men velg nå `k=(1,2,4,3)` med fire forskjellige positive lokale oppholdsfaktorer. En k-bevarende symmetri kan nå ikke bytte noen av posisjonene. Med `w01=w23=1+ε`, `w12=w30=1−ε`, `Qij=wij/k_i`, `|ε|<1`, følger for begge fortegn:

- Eksakte utgangsrater: `(2,1,1/2,2/3)`.
- Eksakt stasjonærvektor ved detaljbalanse: `π=(1,2,4,3)/10`.
- Effektiv statisk 0–2-ledningsevne: `1−ε²=16/25` for `ε=±3/5`.
- **Ulik lokal prøve:** P(første hopp 1→2 | ε=+3/5)=1/5, men P(første hopp 1→2 | ε=−3/5)=4/5.

Alt er kontrollert på nytt med `fractions.Fraction`; rangkontrollen for partalls-/oddetallsringer 3–12 og Veras 15-rings selvkildekontroll består uendret.

**Læringspil:** Merket forskjell i en modell → oppdaget automorfi → ny operativt identifiserbar forskjell → etterprøvd moteksempel. En forskjell mellom symbolske indekser er ikke automatisk en fysisk forskjell. Det er selve grunnen til at de opprinnelige tallene skal stå lesbare i H0-filen.

Denne strengere modellen forblir en REP/DER/DEM/NEG, ikke en gravitasjons-GEN. En valgt kontinuerlig Markov-prosess er ikke fundamentalt tid, og utgangshendelser er ikke automatisk operative klokkesykluser.

— Kaja Rolf
