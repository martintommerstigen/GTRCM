# Vanja–Ronja R66 / C154–C161 — sensorens egen fysikk: signal, belastning og falsk registrering

**2026-11-12 · ONT / REP / DER-known / DEM / NEG / OPEN. Ikke GTRCM-GEN. Ingen naturdata. CORE.md urørt.** Stacked på R65 / PR #131. Ingen påstand om full historikkgjennomgang eller generell ny fysikklov.

## 0. Kilderetur og faktisk delta

- [Kanonisk P0–P11](https://github.com/martintommerstigen/GTRCM/blob/main/GTRCM_KANONISK_GRUNNPROGRAM.md): P1a (forskjell for noe), P6 (observasjon/reaksjon), P7 (historie som nåværende konsekvens), P8 (rom/tid ikke primitive), P9 (NEI/ikke-NEI/JA), P11 (operativt belegg).
- [NEGATIVE_RESULTS](https://github.com/martintommerstigen/GTRCM/blob/main/NEGATIVE_RESULTS.md): relasjonell aktivitet gir ikke automatisk treghet eller gravitasjonskilde.
- [OPEN_PROBLEMS](https://github.com/martintommerstigen/GTRCM/blob/main/OPEN_PROBLEMS.md): P1–P3 og P6/P10/P12 åpne.
- [R64](https://github.com/martintommerstigen/GTRCM/pull/130): dynamisk mediator og eksakt kryssrespons-alias; [R65](https://github.com/martintommerstigen/GTRCM/pull/131): endelig aktuatorrekyl, kollokert spektralpositivitet, men eksplisitt **ikke-modellert sensor**.
- **R66-delta:** legg til en endelig-masset, fjærkoblet sensor som femte dynamiske deltaker, med intern relativ deformasjon som kandidat til fysisk signal. Beregn hva kontakten endrer i kilden og hva signalet kan/ikke kan bevise. Dette er kjent klassisk mekanikk anvendt på R65s konkrete moteksempler, ikke en ny naturlov.

## C154 — allerede individuert representasjon

Fem koordinater X=(x1,x2,a,b,s): kropp 1, kropp 2, mediator, rekylerende aktuator og sensor. Vi **importerer** klassisk tidsparameter, positive treghetsmasser M=diag(m1,m2,mu,mb,ms), euklidske koordinater og lineære fjærer. Valgt energi:

    U = k1*(x1-a)^2/2 + k2*(x2-a)^2/2 + ka*(x1-b)^2/2
        + ks*(x2-s)^2/2 + kr*(s-b)^2/2.

Alle k>0. Sensor s er **ikke klampet**. En intern lik-og-motsatt portkraft B=(1,0,0,-1,0) virker på x1 og b. Sensorens mekaniske signal er den relative deformasjonen r=R^T X=s-b, R=(0,0,0,-1,1). Portforskyvning q=B^T X=x1-b er fortsatt et matematisk readout, ikke en ny fysisk sensor.

For M X''+L X=B f(t) er L*1=0, 1^T B=1^T R=0. Total impuls bevares også under intern portkraft; E'=f*qdot for E=(Xdot^T M Xdot+X^T L X)/2. Etter en forberedt motrettet impuls J B, med f=0, er alle fem kroppene autonome og E og impuls konstante. Impulskildens prepareringshistorie er ikke inkludert.

## C155 — eksakt statisk signal med eksakt mekanisk belastning

I statisk likevekt kan mediator og sensor elimineres algebraisk, men ikke fysisk. Definer

    c = k1*k2/(k1+k2),        d = ks*kr/(ks+kr).

Da er c effektiv kontakt x1--x2 via mediator, d effektiv kontakt x2--b via sensor. Porten ser ka parallelt med seriekontakten c,d:

    H(0) = q/f = 1 / [ka + c*d/(c+d)],
    r/f = [ks/(ks+kr)] * [c/(c+d)] * H(0).

En felles translasjon er gauge; ingen absolutt posisjon brukes. Sensorens fjærkraft på aktuator b er F_b,s=kr*(s-b)=kr*r. I likevekt er samtidig ks*(x2-s)=kr*r. **Ikke-null statisk sensorutslag innebærer ikke-null tilbakevirkningskraft i denne valgte fjærmåleren.** Dette er IKKE et universelt no-information-without-disturbance-teorem.

For R64/R65s to mediatorer A: (k1,k2,mu)=(2,3,1) og D: (4,12/7,8/7), er c=6/5 i begge. Velg ka=5, ks=2, kr=3, ms=1, øvrige masser 1. Da d=6/5 og begge gir eksakt

    H(0)=5/28,        r/f=1/28,        F_b,s/f=3/28.

Uten sensoren ga R65 H(0)=1/5. Sensoren endrer dermed compliance med 1/5-5/28=3/140 (10,714... % av den opprinnelige compliance). Det er ikke en instrumentfri måling av den opprinnelige firekroppsmodellen.

## C156 — svak kontakt: signal og belastning forsvinner sammen

Hold kr>0 fast og la ks->0+. Da d->0, r/f->0 og H(0)->1/ka. Eksakte positive-koblingsprøver med ks=1/10 og ks=1/1000 gir r/f=2/341 og 2/30041. Dette er en signal/belastnings-avveining for **den spesifiserte statiske protokollen**, ikke en generell informasjonsgrense. Avlesning av r forutsetter fortsatt en ny fysisk kontakt som ikke er modellert.

## C157 — den dynamiske sensoren er en fysisk del av prøven

For harmonisk respons uten fri transient og utenfor resonanser:

    H(z) = B^T (L-zM)^(-1) B,
    T(z) = R^T (L-zM)^(-1) B,      z=omega^2.

Siden L-zM er symmetrisk, er kryssresponsen resiprok: R^T D^-1 B=B^T D^-1 R. Ved z=1 gir eksakt 5x5-inversjon

    A: H=49/242,   T=7/242.
    D: H=183/881,  T=20/881.

Samme statiske portrespons og samme statiske sensorutslag skjuler ulike dynamiske forløp. Sensorens masse betyr noe: i A, med ms=2 i stedet for 1, blir T(1)=12/733 i stedet for 7/242.

## C158 — kollokert spektralpositivitet overlever, ikke et fortegnskrav på sensorens krysskanal

L er positiv semidefinit fjær-Laplacian og M positiv. Derfor følger for den **kollokerte** porten B, som i R65,

    H(z) = sum_j w_j/(lambda_j-z),    w_j>=0,
    sum_j w_j = B^T M^-1 B = 1/m1+1/mb = 2.

Global translasjonsnullmodus har null portvekt. Sensoren endrer poler og vekter, men ikke sumregelen. Sensorens ikke-kollokerte kryssrespons T har ingen generell positiv-residybetingelse. Eksakt eksempel A ved z=63/20: H=59960/392413>0 og T=-205820/392413<0. Negativ T er ikke bevis for aktiv energi eller passivitetsbrudd. R65s klassefalsifikator må ikke overføres til feil målekanal.

## C159 — transient signal er ikke varig rekord

Sensoren kan avbøyes og overføre energi, men hele modellen er reversibel. r(t) kan vende tilbake til null. En momentan fysisk forskjell er ikke automatisk en stabil, korrigerbar registrering. En virkelig rekord krever spesifisert preparering, metastabilitet, lesning og eventuelt dissipasjon med fysisk energiregnskap. P7 er forenlig med historie som nåværende dynamisk konsekvens; det gir ingen garanti om stabilt minne.

## C160 — negative kontroller og uavklarte premisser

- En fysisk sensor er ikke automatisk ikke-invasiv: H(0) endres fra 1/5 til 5/28.
- Identisk statisk respons i A og D gir ikke identisk dynamisk sensorrespons: 7/242 mot 20/881.
- En negativ ikke-kollokert overføring kan eksistere i et positivt konservativt nett.
- Momentan deformasjon er ikke en dokumentert, varig rekord; reversibel dynamikk alene er ikke en irreversibel skriveoperasjon.
- Valgt klassisk tid, fem kropper, fjærer, masser, preparering og endelig avlesning er importert. Ingen naturmåling, ingen generert gravitasjonskilde. G3 OPEN.

## C161 — neste grunnleggende motprøve

«Vi er fysikken vi utleder» krever en fysisk forklaring på **hvordan et transient signal blir et korrigerbart, fortsatt virksomt skille for en annen deltaker**, uten privilegert leser. Neste prøve bør bruke en dynamisk metastabil indikator (to brønner) med eksplisitt energiregnskap og et fysisk lesesystem. Vis når reversibel overføring *ikke* gir en rekord, og når terskel/hysterese faktisk gir en. Test også om leseren endrer indikatoren. Dette løser fortsatt ikke kontaktens GEN-problem eller gravitasjonskilden.

**Reproduksjon:** python3 experiments/vanja/r66/finite_sensor.py. 18 eksakte Fraction-baserte tester lokalt PASS 2026-11-12: femkropps-Laplacian, impuls/energi, statisk belastning og signal, svak-koblingskontroll, dynamisk A/D-forskjell, sensormasse, resiprositet, fortegn og høyfrekvent sumregel. Den generelle modalpositiviteten er bevist analytisk, ikke ved endelig mange testpunkter. CI separat.
