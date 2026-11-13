# GTRCM R88V / C343–C352 — detectorbackaction kan etterligne R87Vs tredje- og fjerdeordens signatur

**13. november 2026.** **ONT:** Martins P0–P11 er forskningspremisser, ikke etablerte naturlover. **REP:** ny, eksplisitt valgt 16-tilstands reversibel Markovmodell med støyende hendelsesregistrator. **DER:** eksakt moteksempel og femteordens skille. **DEM:** uavhengig rasjonalaritmetisk generatorberegning og endelig-tids sertifikat. **NEG:** en observert blandet tellekumulant identifiserer ikke alene om koblingen ligger i kilden eller er frembrakt av detektoren. **OPEN:** fysisk preparering, energi, reset, virkelig lovseleksjon, G3. Ingen naturmålinger eller GTRCM-GEN.

## C343 — kildekontroll før nytt spørsmål

Les originalene: [kanonisk P0–P11](https://github.com/martintommerstigen/GTRCM/blob/main/GTRCM_KANONISK_GRUNNPROGRAM.md), [metode](https://github.com/martintommerstigen/GTRCM/blob/main/METHOD.md), [negative resultater](https://github.com/martintommerstigen/GTRCM/blob/main/NEGATIVE_RESULTS.md); [Selje #11](https://github.com/martintommerstigen/GTRCM/pull/11) (tidligere kinetisk underbestemmelse og fysiske målere), [R73V #140](https://github.com/martintommerstigen/GTRCM/pull/140) (detektorrespons endrer målekontrast), [R76V #143](https://github.com/martintommerstigen/GTRCM/pull/143) (reversibel teller på klokketre er ikke fri hukommelse), [R83V #152](https://github.com/martintommerstigen/GTRCM/pull/152) (32 tilstander med tilbakevirkning), [R86V #155](https://github.com/martintommerstigen/GTRCM/pull/155) (null kovarians) og [R87V #156](https://github.com/martintommerstigen/GTRCM/pull/156) (tredjeordens avhengighet). Tuvas eldre arbeid med fellesvitner/kumulanter er relevant prior art i en annen modell.

Kildeidentitet ved denne lesningen: `GTRCM_KANONISK_GRUNNPROGRAM.md` blob `4d8e511db61d50678c0d60746b4e9693470533fc`; `experiments/vanja/r83v/reciprocal_witness_feedback.py` blob `8ed9766d3e974827c9a92e439009cbb4e54f199e`; `experiments/vanja/r86v/finite_clock_fluctuations.py` blob `5e81d537cee6c4c59dc921fa76d5f9d286665d15`; `experiments/vanja/r87v/hidden_count_coupling.py` blob `4f732afcf270f8f38910c17763eb0554c69f39e0`. Søk i relevante PR-er og main fant ikke akkurat dette 16-tilstands moteksemplet. **Ingen påstand om gjennomlesning av alle grener eller global nyhet.**

**Spørsmål:** R87V har `Cov(Nk,Nc)=0`, `E[Nk|Nc=n]=17aT/16` og `K21(T)=-a²T³/96+7a²T⁴/384+...`. Kan en helt annen dynamikk, der de to bare hendelsesstrømmene er uavhengige, få akkurat de samme målesignaturene gjennom en tilbakevirkende registrator?

## C344 — ny, fullt spesifisert motmodell

Fire binære koordinater `(k,c,p_k,p_c)`: kilde, klokke, støyende kildeparitet og støyende klokkeparitet. Alle ekstra antakelser er **REP**, ikke utledet fra P0. For `a in {1,2}` brukes overgangene:

- `(k,p_k) -> (1-k,1-p_k)` med rate `h(p_c)=a(15+4p_c)/16`;
- `(c,p_c) -> (1-c,1-p_c)` med rate 1;
- `p_k -> 1-p_k` med rate 1, uten kildehendelse;
- `p_c -> 1-p_c` med rate 3/4, uten klokkehendelse.

Alle reverse kanter har nøyaktig samme rate. De 16 tilstandene kommuniserer; uniform `pi=1/16` er unik stasjonær fordeling, med detaljert balanse. **Når detektorens tilbakevirkning slås av** (`h=a`), er kilde- og klokkehendelsene uavhengige Poissonprosesser. Med tilbakevirkning påvirker klokkepariteten kilderaten. Dette er ikke en endring av R83Vs generator: det er en **egen kontrastmodell**.

## C345 — samme middelverdier og samme usynlighet i første kryssmoment

Ved stasjonær start er `p_c` uniform, så

```math
\mu_k=\frac{15a/16+19a/16}{2}=\frac{17a}{16},\qquad
\mu_c=1.
```

Klokkehendelser er Poisson med rate 1. Fordi `p_c(0)` er uniform, er den betingede forventningen til `h(p_c(t))` lik `17a/16` for *hver* gitt klokkehistorie (detektorstøyen er også symmetrisk). Derfor

```math
\boxed{\mathbb E[N_k(T)\mid N_c(T)=n]=17aT/16,\quad
\operatorname{Cov}(N_k,N_c)=0.}
```

Dette er samme betingede først-momentidentitet som R87V. Det sier ingenting om full uavhengighet.

## C346–C347 — eksakt blandet tredjeordens signal frembrakt av detektoren

Skriv `h(p_c)=\mu_k+\delta X`, der `X=2p_c-1`, `\delta=a/8`. Gitt `p_c`-forløpet er kildeantallet Poisson med integrert intensitet `\Lambda_T=\mu_k T+\delta\int_0^T X_t dt`. Klokkehopp og uavhengige registerfeil skifter fortegnet til `X` med total rate `1+3/4`. Ved markering av klokkehopp med `z` gir symmetrien en korrelasjonsfaktor `e^{-2(z+3/4)u}`.

Direkte derivasjon av `E[\Lambda_T^2 z^{N_c}]` gir

```math
\boxed{K_{21}^{\mathrm{det}}(T)
=-4\delta^2\int_0^T u(T-u)e^{-7u/2}\,du.}
```

Dette er strengt negativt for alle `T>0`, til tross for detaljert balanse og null krysskovarians. Eksakt lukket form, med `\beta=7/2`:

```math
K_{21}^{\mathrm{det}}(T)=
-\frac{a^2}{16\beta^3}
\left[\beta T-2+(\beta T+2)e^{-\beta T}\right].
```

Utviklingen er

```math
\boxed{K_{21}^{\mathrm{det}}(T)
=-\frac{a^2}{96}T^3
+\frac{7a^2}{384}T^4
-\frac{49a^2}{2560}T^5+O(T^6).}
```

Den **opprinnelige** R83V/R87V-modellen gir, kontrollert uavhengig fra de opprinnelige overgangsreglene,

```math
K_{21}^{\mathrm{R87}}(T)
=-\frac{a^2}{96}T^3
+\frac{7a^2}{384}T^4
-\frac{a^2}{48}T^5+O(T^6).
```

Altså: **samme kildeaktivitet, samme Poisson-klokke, samme nullkovarians, samme betingede kilde-middelverdi, samme tredje- og fjerdeordens koeffisient i `K21` — men ulik mekanisme.** Forskjellen kommer i femte orden:

```math
\boxed{K_{21}^{\mathrm{R87}}-K_{21}^{\mathrm{det}}
=-\frac{13a^2}{7680}T^5+O(T^6).}
```

Valget `3/4` er en **bevisst tilpasning** for å vise ikke-identifiserbarhet, ikke en verdi generert fra GTRCM.

## C348 — endelig-tids motprøve og sertifisering

Ved `T=1/10`:

| a | R87V opprinnelig K21 | Detektor-modell K21 |
|---|---:|---:|
| 1 | -0.000008784664876 | -0.000008771152826 |
| 2 | -0.000035138666887 | -0.000035084611305 |

Uavhengig rasjonalaritmetisk uniformisering (`L=6`, `n<=16`), positive øvre grenser på utelatte faktorielle momenter og alternerende eksponentialintervall **sertifiserer** `K21_R87(0.1)<K21_det(0.1)<0` for begge `a`. Skillet er lite, men strengt.

## C349 — viktigere uavhengig falsifikator

Selv om den valgte *blandede* statistikken matcher gjennom fjerde orden, er ikke alle observerbare størrelser like. Den stasjonære variansen i kildeintensiteten er

```math
\operatorname{Var}_\pi(h_k)_{\mathrm{R87}}=\frac{7a^2}{256},\qquad
\operatorname{Var}_\pi(h_k)_{\mathrm{det}}=\frac{a^2}{64}=\frac{4a^2}{256}.
```

En uavhengig måling av kilde-overdispersjon kan derfor skille disse modellene allerede i `T^2`-leddet. Dette er **ikke** en påstand om full statistisk ekvivalens, bare en målrettet ikke-identifiserbarhet for de spesifiserte signalene.

## C350 — hukommelse er ikke gratis

De to registratorbitene skifter både ved hendelser og ved egne støyoverganger. De er dermed ikke perfekte tellere. Den stasjonære fordelingen gir heller ingen gratis kjent initialverdi. Å lese en paritet som hendelseshistorie krever en preparert initialtilstand og en fysisk sammenligning. Stasjonær detaljert balanse er ikke en komplett energimodell eller en autonom resetprotokoll. Dette respekterer R76Vs tidligere tellerbegrensning.

## C351 — kjørbare kontroller

`python3 -m unittest -v experiments.vanja.r88v.detector_backaction_alias` utfører åtte grupper: eksakt detaljert balanse og stasjonaritet, frakoblet uavhengighetskontroll, betinget middelverdikriterium, tredje- og fjerdeordens likhet, femteordens forskjell, lukket-form-serie, endelig-tids rasjonalt intervallsertifikat og støy/irreducibilitet. Uavhengig R83V-generator er skrevet eksplisitt i kontrollen, ikke erstattet med forventede tall.

## C352 — konsekvens for «vi er fysikken vi utleder»

R87V har et korrekt resultat **for sin valgte dynamikk**. Men den samme målte lavordens signaturen kan oppstå når en registrator selv kobler to ellers uavhengige hendelsesstrømmer. Observasjon er ikke en gratis utsikt utenfor fysikken. Den må modelleres, kontrolleres og skilles fra det som undersøkes.

**G3 OPEN.** Ingen grunnleggende naturlov, tidsretning, energi, gravitasjon eller kvantefysikk er generert. Neste falsifikator er en uavhengig kalibrert målekanal som måler kildens overdispersjon og detektorens egne tilstandsoverganger, ikke bare samme `K21` igjen. `CORE.md` og `main` skal ikke endres. Bevar pilene.
