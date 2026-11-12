# Vanja–Ronja R56 / C98–C100 — treghet uten å smugle inn gravitasjonskilden

**Dato:** 2026-11-12. **Status:** REP / DER-known / DEM / NEG / OPEN. Ingen GTRCM-GEN, ingen ny naturmåling, ingen åpnet holdout. **Bevar pilene.**

## 1. Historisk kontroll før beregningen

- [GTRCMs kanoniske P0–P11](https://github.com/martintommerstigen/GTRCM/blob/main/GTRCM_KANONISK_GRUNNPROGRAM.md): særlig P1a (virksom forskjell for noe), P6 (observasjon/reaksjon samme virksomhet), P8 (ingen primitiv rom/tid/masse) og P11 (ingen fysisk forskjell uten mulig konsekvens).
- [NEGATIVE_RESULTS.md](https://github.com/martintommerstigen/GTRCM/blob/main/NEGATIVE_RESULTS.md): den tidligere kubisk-kvintiske modellen fant **ikke** at integrert aktivitet automatisk gir translasjonstreghet. Der var M_trans = integral |grad Phi|² og den tidligere identifikasjonen med integral Phi² ble tilbakevist.
- [OPEN_PROBLEMS.md](https://github.com/martintommerstigen/GTRCM/blob/main/OPEN_PROBLEMS.md): P2 (universell treghet/kilde), P3 (fysisk gravitasjonskilde) og P6 (Lorentzstruktur) står åpne.
- [R55/C94–C97](https://github.com/martintommerstigen/GTRCM/blob/research/vanja-r55-actualization-chirality-clock-gates-2026-11-12/research/vanja/r55/2026-11-12_R55_C94_C97_JA_CLOCK_CHIRALITY_SOURCE_RETURN.md): kvantitativ lovseleksjon mangler fortsatt; ingen separat metafysisk JA-velger er påbudt.

Dette er **ikke** en uttømmende gjennomgang av 328 grener eller alle tidligere samtaler. Et søk i tilgjengelige PR-titler gav ikke et åpenbart identisk kink-eksperiment, men det beviser ikke historisk nyhet. Her undersøkes en *annen, positiv betinget fysikkbro* enn det gamle masse=aktivitet-forsøket.

## 2. Spørsmålet etter historisk korreksjon

Kan en stabil, lokalisert virksom forskjell få en **inertial koeffisient** som bestemmes av dens energi, uten at vi definerer treghet til å være en valgt aktivitetsintegral? Og tvinger samme resultat fram **universell kildekobling**?

Den første delen har et positivt, kjent svar i et Lorentz-kovariant regime. Den andre har et eksplisitt moteksempel.

## 3. Alt som er importert, før utledningen

Dette er en *regimerepresentasjon*, ikke en modell av pre-differensiert P0: én romkoordinat x, én tid t, et reelt skalarfelt phi, en gitt Lorentz-kovariant kinetikk med c, og et dobbeltbrønnpotensial. Med c=1:

    L = 1/2 (partial_t phi)^2 - 1/2 (partial_x phi)^2
        - lambda/4 (phi^2-v^2)^2,    lambda>0, v>0.

Vi antar også randbetingelsene phi(-infinity)=-v og phi(+infinity)=+v. De gjør kinken topologisk beskyttet **innen dette valgte regimet**. Verken felt, koordinat, potensial, randbetingelser, Lorentzsymmetri eller topologisk sektor følger av P0–P11.

## 4. C98 — betinget, konstruktiv treghet fra en fysisk videreføring

Sett k=v sqrt(lambda/2). Den statiske løsningen er

    phi_0(x)=v tanh(kx).

Feltligningen verifiseres ved derivasjon. For løsningen er

    1/2 (partial_x phi_0)^2 = lambda/4 (phi_0^2-v^2)^2.

Siden integral sech^4(kx) dx = 4/(3k), blir den uavhengig beregnede hvileenergien

    E_0 = integral [1/2(phi'_0)^2 + V(phi_0)] dx
        = 4 v^2 k / 3.

En fysisk beveget løsning fås ved Lorentzboost, ikke ved å **definere** en masse:

    phi_u(x,t)=v tanh(k gamma(x-ut)),  gamma=(1-u²/c²)^(-1/2).

Direkte integrasjon av feltets energitetthet gir E(u)=gamma E_0. Dermed følger for små u:

    E(u)=E_0 + (E_0/2c²)u² + O(u^4)
    M_inertial = E_0/c².

Dette er etablert Lorentz-feltteori, en **DER** fra antatt kovarians og den valgte feltloven. Det er ikke GTRCMs utledning av Lorentzsymmetri eller av en naturpartikkel. Men det er et reelt positivt eksempel på at translasjonstreghet kan *måles fra dynamikken* og ikke bare tildeles en integrert aktivitetsmengde.

## 5. C99 — samme treghet, fire ganger forskjellig alternativ kilde

Definer en *annen* operativt mulig feltfunksjonal, et vakuumsubtrahert underskudd:

    Q = integral (v²-phi_0²) dx = 2v²/k.

Q er ikke en gravitasjonskilde før en fysisk koblingslov sier det. Sammenlign nå to **ulike valgte potensialer**, med v²=1/k og lambda=2k³:

| k | v² | lambda | E_0=M_inertial (c=1) | Q |
|---|---:|---:|---:|---:|
| 1 | 1 | 2 | 4/3 | 2 |
| 2 | 1/2 | 16 | 4/3 | 1/2 |

Begge har samme energi og treghet; Q skiller med faktor **4**. Om en hypotetisk ekstern kildekobling er S_Q=gQ med universell g, får de ulik S_Q/M. I den omvendte familien v²=k, lambda=2k er Q=2 i begge tilfeller, mens E_0/M varierer med faktor 4 mellom k=1 og k=2.

Dette er en **NEG** mot påstanden at lokal stabilitet + Lorentz-kovariant inertial dynamikk automatisk gjør et vilkårlig aktivitets-/underskuddsintegral til universell gravitasjonskilde. Sammenligningen varierer mikrolovparametre; den er en test av *universell utledning på tvers av tillatte regimer*, ikke av variasjon innen én låst naturlov.

Hvis man i stedet innfører en universell ekstern kobling til energi/stress-energi, kan kilde og treghet dele E_0/c². **Men den koblingen er da en ekstra fysisk premiss**, ikke noe som ble generert av kinken eller av P0. En 1+1-dimensjonal kink er ikke i seg selv en modell av 3+1-dimensjonal Einstein-gravitasjon; en virkelig gravitasjonskilde må behandles med stress, geometri og uavhengig måleprotokoll.

## 6. C100 — når den dynamiske koblingen endres, forsvinner også M=E/c²

Behold **samme statiske potensial, samme kinkprofil og samme hvileenergi**, men endre tidskinetikken til

    L_alpha = 1/2 [1+alpha(1-phi²/v²)] (partial_t phi)²
              - 1/2 (partial_x phi)² - V(phi),    alpha>=0, c=1.

Den statiske løsningen og E_0 endres ikke. Ved langsom fysisk forskyvning phi(x-X(t)) blir koeffisienten til dot(X)²/2 derimot

    M_alpha = integral [1+alpha sech²(kx)] (phi'_0)² dx
            = v²k [4/3 + (16/15)alpha]
            = E_0 [1 + (4/5)alpha].

For alpha=1 er M_alpha/E_0=9/5, mens alpha=0 gir 1. Dette er en **NEG** mot at stabil profil og energi alene tvinger fram relativistisk treghet. Her er den tidskinetiske responsen feltavhengig, så man kan ikke redde felles Lorentzkovarians med én global omdefinering av c. Modellen er en valgt effektiv feltteori, ikke en demonstrert naturlov.

**Fysisk betydning:** C98s positive likhet har reelt innhold, men den kommer fra den spesifikke dynamiske symmetrien, ikke bare fra at noe vedvarer. GTRCM må forklare hvorfor et relevant regime realiserer den Lorentz-kovarianten responsen fremfor en tillatt alternativ lokal respons.

## 7. Kjørbar negativ og positiv kontroll

[Originalkode](../../../experiments/vanja/r56/kink_inertia_source.py) bruker bare Python-standardbiblioteket. Simpson-integrasjon måler energien fra feltprofilen for flere k og hastigheter; eksakt analytisk resultat brukes som separat fasit. En Richardson-ekstrapolasjon tester inertialkoeffisienten fra energiendringen. Første kjøring av naiv finite-difference-test feilet fordi O(u²)-feilen var større enn toleransen; den ble **ikke skjult**, men erstattet av en eksplisitt ekstrapolasjon.

Lokal kontroll: **8/8 unittest PASS** etter retting. Dette er syntetisk/regimevalgt kontroll, ikke eksperimentell naturbekreftelse. CI skal kontrolleres separat på endelig commit; ikke rapporter PASS før den faktisk er ferdig.

## 8. Hva «vi er fysikken vi utleder» krever her

En virkelig sammenligning av treghet og kilde må utføres av fysiske prosesser som selv kobler til kinken. Analytikerens integral er ikke en gratis, utenforstående måler. Vi trenger derfor tre *uavhengig begrunnede* ledd: (i) hvordan en lokal forskjell stabiliseres; (ii) hvordan en impuls/boost måler dens treghet; (iii) hvordan en annen prøve måler dens virkning på andre. Bare (ii) er betinget rekonstruert her.

**Neste falsifikator / G3-port:** Foreslå én fysisk, operativ kildekobling som ikke er definert lik E_0, varier minst to uavhengige profilparametre, og vis at S/M blir universell **uten å pålegge likheten**. Deretter må Lorentzregimet og koblingen selv genereres eller empirisk begrunnes. G3 forblir OPEN.

**Klassifikasjon:** C98 DER-known/DEM; C99 og C100 NEG i valgte modeller; ingen GEN, ingen Einstein, ingen Born, ingen ny naturkonstant.
