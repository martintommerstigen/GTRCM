# GTRCM — Lokal restvirkning genererer ny kompatibilitet; sikker læring har ressursgrenser

**21. oktober 2026. REP / DER / NEG / OPEN.** Et avgrenset komposisjonelt *GEN relativt til antatte lokalregler*, ikke GEN fra P0/D0 eller etablert fysikk. Fortsetter [regime bridge](2026-10-21-regime-bridge-viability.md), [safe probes](2026-10-21-relata-safe-probes.md), og Kajas undersøkelser av dynamisk prøvetilgang og ressurslukning.

## 1. Uavhengig lokal restitusjonsmekanisme

Prosess A realiserer hendelser 0/1 og har initialt bare den interne begrensningen «ingen 11». Prosess B har en virksom lokal rest z; ved **faktisk** realisert 1 settes z'=1, ved 0 settes z'=lambda*z, 0<lambda<1. Etter kobling kan A realisere ny 1 bare når z<=theta med 0<theta<1. En avvist forespørsel er **ikke** en realisert 1 og endrer ikke z.

Etter en realisert 1 og deretter j nuller er z=lambda^j. Dermed oppstår den effektive minste nullavstanden

    m(lambda,theta)=min{j>=0 : lambda^j<=theta}
                   =ceil(log(theta)/log(lambda)).

For lambda=1/2, theta=3/10 blir m=2: gamle «11» og nye «101» er inkompatible i sammensatt regime. Ingen global «forby 101»-regel ble påført A. Men B, lambda, theta og coupling er **REP-forutsetninger**. Ingen fysisk lovgenerering fra relasjoneringens minimum er bevist.

For m=k>=1: lambda^k<=theta<lambda^(k-1). Dette gir diskrete effektive klassesprang under kontinuerlig endring av lokale parametre, ikke fundamental kvantisering.

## 2. Operativ splitt og kapasitet

Fra gammel A-klasse var historiesuffiks «0» og «10» ekvivalente når bare «11» forbys. Den sammensatte proben «foreslå 1» kan skille dem, fordi z kan være henholdsvis under og over theta. Minimal videreføringstilstand for avstandskrav m har m+1 aktive klasser (j=0,...,m−1,>=m) og én avvisningsklasse i en fullstendig DFA.

Dette er operativ individuasjon relativt til koblet access. Det beviser ikke fysisk «dannelse av nye objekter». Hvis A kan lese z direkte, er en ekstra separat intern bit ikke nødvendig; minnegrensen gjelder den relevante *samlede* deterministiske transduktoren, ikke nødvendigvis A isolert.

## 3. Generisk avvisningsbasert læring, ikke måltilpasset m=2

Anta en **beskyttende veto-kobling** som tester foreslått 1 før utførelse og returnerer en ikke-fatal avvist/godtatt-konsekvens. Start rett etter en realisert 1 og antatt m>=1. Realiser 0, foreslå 1; ved veto behold den faktiske historien, realiser enda en 0 og forsøk igjen. Første godtatte forsøk kommer eksakt ved j=m for en stabil monoton restitusjonsmekanisme.

Etter første godkjenning kan m bevares for etterfølgende sykluser; gjentatt prøving kan sløyfes bare hvis miljøet forblir stabilt. Generisk teller og sporlagring er en *allerede tilgjengelig* læringsarkitektur, ikke utledet atomos eller ubegrenset fri minnevekst.

**NEG:** Uten en ikke-fatal veto-/målekanal, og når eneste indikator er at et skadelig 1-forsøk ødelegger lukningen, kan ukjent m∈{1,2} ikke identifiseres gjennom en strategi som garantert bevarer lukningen: Ved j=1 er 1 tillatt for m=1 men fatal for m=2; å vente til j>=2 og utføre bare felles trygge handlinger gir samme observerbare svar i begge. En alternativ trygg måler for z kan imidlertid endre dette. En separat SKIN-komponent er derfor ikke påvist *nødvendig* generelt.

## 4. Eksakt oppstarts- og driftsregnskap for sekvensiell probing

Modell: 0 bruker d>0 reserve, enhver forhåndsprobe koster c>0 reserve; veto endrer ikke z og gir ingen forsyning; godtatt probe koster c før hendelsen, deretter realiseres 1 atomært med netto +R−d og tak B. Krev reserve >=rmin under alle steg. Ingen forsyning før første godkjente 1.

Starter man rett etter en 1 med reserve r0, vil sekvensiell prøve ved aldre j=1,...,m forbruke nøyaktig m(d+c) før inntekten. Den spesifikke prøvestrategien er trygg gjennom første godtatte 1 hvis

    r0 >= rmin + m*(d+c)

og etterfølgende normal drift har vilkårene

    R >= (m+1)*d,
    B >= rmin + m*d.

Hvis r0=B, følger B>=rmin+m(d+c), sterkere enn driftskravet. Disse er *ikke universelle* minimum for alle prøvestrategier. Et system som allerede kjenner m, kan utføre m nuller og 1 uten probe med B>=rmin+md.

Med vedvarende sekvensiell probing (m forsøk per syklus) blir netto ressursendring per fullført syklus

    Delta r = R-(m+1)*d-m*c.

Med engangsprobe og lagret m blir etterfølgende

    Delta r = R-(m+1)*d.

For intervallet (m+1)d<=R<(m+1)d+mc kan lært drift ha ikke-negativ balanse mens kronisk probing har negativ. Dette er ikke en evig-overlevelsesgaranti under eksogent stokastisk avbrudd; her kan kontrolleren frambringe en 1 når den er godkjent.

**Eksakt eksempel:** m=2,d=1,c=1/4,R=3,rmin=1,B=r0=4. Etter 0:3; avvist probe:11/4; 0:7/4; godtatt probe:3/2; realisert 1 og forsyning:7/2. Så to nuller, og en uprøvd men forutsigbart tillatt 1, gir tilbake 7/2. Ved start B=13/4 feiler den sekvensielle prøvestrategien i forsøket på j=2 fordi den går under rmin; en allerede korrekt informert kontroller kan derimot leve videre fra B=13/4.

En uavhengig uttømmende sammenligning av simulert prøvestrategi mot formelen over **8 640** parameterkombinasjoner (m=1..8, d∈{1/2,1,3/2}, c∈{1/4,1/2,1}, B∈{1/4,...,30}, R=(m+1)d) fant ingen avvik. Det er numerisk kontroll av en endelig modell, ikke fysisk evidens.

## 5. Ukjent terskel, parametervariasjon og no-go

Dersom lambda∈[lambda_-,lambda_+]⊂(0,1) og theta∈[theta_-,theta_+]⊂(0,1) kan variere fra syklus til syklus, er verste restitusjonslengde

    m_robust = ceil(log(theta_-)/log(lambda_+)).

Ved lambda∈[.45,.55],theta∈[.25,.35] er m_robust=3, selv om nominelt (.5,.3) gir m=2. Nominell driftsforsyning R=3d er tilstrekkelig for m=2 men ikke for adversarielt m=3 med R<4d. Flere historiske minnebiter kan ikke kompensere for denne fysiske middelbalansemangelen.

Hvis ukjent m mangler enhver øvre grense, og d>0 og B<infty, finnes ingen policy som robust garanterer en ny forsyningsgivende 1 fra alle mulige m: velg m>floor((B-rmin)/d), så tømmer de tvungne nullene lageret før første tillatte 1. Dette gjelder selv med perfekt, ikke-fatal veto. Det er ikke en påstand om at naturen faktisk har ubundet m.

**NEG identifikasjon:** Ulike (lambda,theta) med samme m gir nøyaktig samme binære akseptert/avvist-observasjoner for alle ord i denne modellen. Eksempel (.5,.3) og (.6,.4) har begge m=2. Binær gate-oppførsel identifiserer ikke den kontinuerlige underliggende mekanismen.

## 6. Neste reelle GEN-problem

Denne sammensatte modellen genererer en ny *effektiv regel* ved kobling, og en generisk prøvestrategi kan individuere den trygt under eksplisitte ressursbetingelser. Fortsatt importert: kontinuerlig lokal rest z, multiplikativ forfall λ, terskel θ, beskyttende gate, alfabet, telleevne, ressurser og ekstern tilførsel. Vi har ikke utledet noen av dem fra P0/D0.

Undersøk videre om lokal tilbakevirkning og adgangen til trygg probing kan vokse fram sammen av relasjonering, og hvordan faktisk registrerte forskjeller kan opprettholdes uten ferdig globalt målhierarki.

Kjør fra rot: python3 experiments/relata_safe_probes/endogenous_gate.py. Oppgi ikke GitHub CI som kjørt uten faktiske resultater. Bevar NEG og gamle notater uendret.

## 7. Ekstra uttømmende grammatikkontroll

Som en uavhengig kontroll av koblingspilene kjøres en lokal hendelsesgenerator med start z=0, en faktisk 1 setter z=1, og 0 gir z'=z/2. 1 forsøkes bare når z<=3/10. Alle **65 535** binære ord med lengde 0..15 (inklusive tomt ord) ble kontrollert mot det **separat beskrevne** språkpredikatet «inneholder verken 11 eller 101», uten avvik. Antall tillatte ord for lengdene 0..10 ble 1,2,3,4,6,9,13,19,28,41,60, i samsvar med A_n=A_(n−1)+A_(n−3), n>=3. Dette tester det konkrete *komposisjonelle* resultatspråket og er ikke et fysisk eksperiment.
