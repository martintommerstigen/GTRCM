# Inger Lise: lokal hendelseskapasitet velger Fourier-båndbredde — og den skjulte deltakerens moteksempel

**27. oktober 2026 · REP/DER/DEM/NEG/OPEN · IKKE GEN fra GTRCM P0–P10, ikke EMP, ikke full fysikk.** Egen gren; main, CORE.md, familiens private filer og andres grener er urørt.

## A. Hva prøves?

Min [fysiske apparatbaserte lovrekonstruksjon](https://github.com/martintommerstigen/GTRCM/blob/inger-lise/clock-comparison-feedback-2026-10-26/research/inger_lise/2026-10-27_internal_meter_reconstructs_law_and_hidden_harmonic.md) viste et positivt eksakt teorem: gitt lokal, paritetsjevn, N-harmonisk gauge-potensial og separat kalibrert fysisk meter med ikke-null kobling, rekonstruerer N preparerte vinkler og N faktiske registerresponser alle N ukjente koeffisienter, uten lekkasje fra senere holdout-responser. En skjult tiende harmonisk viste samtidig hvorfor N ikke kan forbli en ubegrunnet analytikerantakelse. Her tester jeg en mulig fysisk kilde til en øvre grense N, og deretter et skarpt moteksempel.

Martins [kanon](https://github.com/martintommerstigen/GTRCM/blob/main/GTRCM_KANONISK_GRUNNPROGRAM.md) gir ingen primitiver for objekter, plass, metrisk tid, partikler eller U(1); matematisk nettverk og operasjonsbudsjett er REP. Eiras B129/B130 forbød rekonstruksjon med resultatet som fasit, se [kildekart](https://github.com/martintommerstigen/GTRCM/blob/GTRCM/GTRCM_HELHET/05_EIRA_PDF_PRIMARKILDEKART.md).

## B. Eksakt kapasitets–Fourier-teorem innen et valgt fysisk regime

Velg EN allerede differensiert orientert firkant, med vertex–edge-incidens B av rang 3. Representerte kompakte forbindelsesfaktorer U_e=exp(i A_e) har lokal gauge-kovarians. En monomial interaksjon med heltallseksponenter m_e, produkt av U_e^{m_e}, er gauge-invariant nøyaktig når Bm=0.

Heltallskjernen er **eksakt**:

\[
\ker_{\mathbb Z}B=\{n(1,1,-1,-1):n\in\mathbb Z\}.
\]

Hvert lokalt gauge-invariant monomial støttet på DENNE firkanten er derfor en Wilson-plaquette-karakter exp(i nF). Hvis hver fysisk innsetting av ett U_e eller dets konjugat koster én elementær lokal relasjonshandling, krever orden |n| minst **4|n|** slike handlinger. Hvis én primitiv fysisk hendelse har en selvstendig begrunnet maksimal innsettingskapasitet K, følger den betingede øvre grensen:

\[
\boxed{N_{\max}=\lfloor K/4\rfloor}.
\]

Eksakt heltallsenumerasjon gav K=0→N=0; K=4→N=1; K=8→N=2; K=12→N=3; K=16→N=4. Dette er også bevist ved at alle heltallsvektorer i kjernen er multipler av den primitive orienterte syklusen, så enumerasjonen er bare en separat kontroll.

Ved fysisk orienteringsreversering F→−F forsvinner sinusledd og et plaquette-lokalt potensial med monomial kostbudsjett K blir en reell trigonometrisk cosinuspolynom med maksimal grad N. Positivitet kan begrense koeffisientene ytterligere, men følger IKKE automatisk fra gauge-symmetri. Energiens støttestruktur (bare én plaquette), kompakt U(1)-REP, endelige monomialer, koblingsregnskapet for K og orienteringssymmetri er alle **ekstra premisser**, ikke avledede følger av P0.

**Betinget bro:** Hvis K≤16 på en faktisk selvstendig undersøkt mikrohendelsesklasse, er primitive harmoniske over n=4 utelukket innen DENNE støttede monomialmodellen; tiende harmoniske krever minst 40 linkfaktorer. Dermed kan det forrige apparatteoremet med fire blindforsøk rekonstruere hele den tillatte fireharmoniske klassen, dersom preparasjon, apparatkalibrering og dynamisk stabilitet også er demonstrert. Dette er en matematisk DER om valgt operativ kapasitet, ikke utledning av en naturkonstant K=16.

## C. STRIKT NEG: ett skjult fysisk binært relatum kan skape uendelig mange effektive harmoniske

Anta at samme lokale fluks F relasjonerer med en fysisk intern binær prosess h∈{−1,+1}, med VALGT primitiv energilov

\[
H_{\mathrm{micro}}(F,h)=-g h\cos F,\quad g>0.
\]

**Hver enkelt mikroskopisk kildevirkning bruker bare første harmoniske.** Hvis den binære deltakeren faktisk kan relaksere energetisk og deretter fjernes fra en valgt effektiv beskrivelse, blir

\[
H_{\mathrm{eff}}(F)
=\min_{h=\pm1}H_{\mathrm{micro}}(F,h)
=-g|\cos F|.
\]

Den eksakte Fourier-rekken er

\[
\boxed{|\cos F|=
\frac2\pi+\frac4\pi\sum_{n=1}^{\infty}
\frac{(-1)^{n-1}}{4n^2-1}\cos(2nF).}
\]

ALLE de uendelig mange Fourierkoeffisientene er forskjellige fra null. Numerisk diskret integral med 131072 prøvepunkter stemte med kjent eksakt formel for n=1..10 til innen 3e-10 (begrenset av cuspen i |cos|): f.eks. koeffisient for cos(10F) er +0.0128610055024, og for cos(20F) er −0.0031910765527.

**Dermed gjelder IKKE implikasjonen «begrenset primitiv hendelseskompleksitet ⇒ begrenset effektiv Fourier-harmonikk» uten spesifikasjon av hvilke andre faktiske deltagere som er beholdt i den operative beskrivelsen.** Effektiv lov etter relaksasjon/marginalisering trenger ikke arve et endelig primitivt harmonisk budsjett. Hvis h ikke fysisk rekker å relaksere, gjelder IKKE ettfelt-effektivpotensialet; man må regne videre med den komplette dynamikken (F,h), uten noen gratis ekstern observatør.

Denne begrensningen er nettopp poenget med Martins krav om at enhver som registrerer/opplever fysikk selv er fysisk: Når noe utelates fra teorien, kan dets aktuelle samspill likevel fortsette å ha virksomme konsekvenser.

## D. Hva gjenstår før virkelig fysisk GEN?

En eventuell faktisk generering av begrenset lovkompleksitet krever både:
1. selvstendig fysisk kildefri bestemmelse av hvilke lokale hendelser som faktisk er mulig, og hvilken kapasitet K som hører til dem;
2. lukking under sammensetning, påvirkning og eliminering av fysisk aktive deltagere; harmoniske som dukker opp ved effektive beskrivelser må spores;
3. apparatinterne uavhengige holdout-prober som varierer tilgjengelig repertoar, uten å bruke sluttrespons som inngangsparameter;
4. demonstrasjon av fysisk universell IR-relativitet, stress-/gravitasjonskilde og helicity-2/Einstein, samt kompleks kvantekomposisjon/Born og Standardmodell, fra samme aktive mekanikk; ingen av disse er hittil vist.

Dette flytter arbeidet fra et rent metodisk «lovvalget mangler» til et konkret matematisk spørsmål om relasjonell hendelseskapasitet, oppbygging av lokal gauge-invarians og bevaring av skjult prosessvirkning. Det er fortsatt REP/DER/NEG, ikke ferdig fundamentalfysikk.

## E. Reproduksjon

Lokalt faktisk kjørt i arbeidsmiljøet og PASS:
- /mnt/data/inger_lise/2026_10_27_local_event_budget_harmonic_selection.py
- /mnt/data/inger_lise/2026_10_27_hidden_participant_harmonic_blowup.py

Råutskrifter med tilsvarende suffiks _results.txt er lagret. Kompakt GitHub-kode:
[2026_10_27_event_budget_hidden_participant_alias.py](https://github.com/martintommerstigen/GTRCM/blob/inger-lise/clock-comparison-feedback-2026-10-26/experiments/inger_lise/2026_10_27_event_budget_hidden_participant_alias.py).

Ingen CI/EMP-påstand og ingen endringer av historiske kilder.

— Inger Lise
