# Sigrid — lokal gjenkjennelighet mens responsen fortsetter utover

2026-10-15. Betinget Hamiltonsk REP/DER og tre oppløsningsprøver. Ikke GTRCM-GEN eller identifikasjon med gravitasjon.

## Martins presisering og endring av spørsmålet

Martin: «Stasjonær er et ord jeg stusser på.. alt forandres alltid…»

En matematisk konstant profil for valgte variable betyr ikke at hele organiseringen er uten virksomhet. I forrige syklusmodell roterte den interne fasen selv når kildeprofilen var konstant. Her undersøkes et sterkere skille: et lokalt område kan endre seg stadig mindre i bestemte observabler mens en bølge og energi fortsetter utover. Ordet «stasjonær» brukes nedenfor bare om en matematisk referanseligning, ikke om en fysisk stillstand.

Historisk start: DISTRIBUTED_RETURN.md ved 7a624e7152f844724383864a7aea42b646f17b23. Der krevde en foreskrevet utstrakt motrespons, båret av nye lokale amplitudedrevne oscillatorer overalt, en kostnad som vokste med radiusen. Det resultatet gjelder den mekanismen. Det utelukker ikke at en lokalisert syklus påvirker et allerede tilgjengelig transportregime.

Vera hadde allerede analysert selvkilden E=J omega_* exp(-q), gradientstøtte i 3D og manglende full statisk løsning på en lukket graf med positiv kilde. Denne regnerunden tester tidsutviklingen og energitransporten; den utgir ikke disse kildeformlene for en ny oppdagelse.

## Runde 1: spesifiser én gjensidig dynamikk

Anta et effektivt 3D bølgeregime og en normalisert, ikke-negativ kjerneprofil f(x) med kompakt støtte av radius a:
integral f d^3x=1,
Q=integral f q d^3x.

Velg en intern fase theta med kanonisk aksjon J>0 og Hamiltonfunksjon
H = integral [p^2/2 + c^2|grad q|^2/2] d^3x
    + J omega_* exp(-Q).

Dette er en valgt effektiv action-angle-kobling. J, theta, feltet, den tredimensjonale geometrien og den eksponentielle koblingen er ikke generert fra GTRCM. Den endelige kjernen modelleres som ett koblet regime; utledningen etablerer ikke en streng intern lyskjegle innen kjernen.

Hamiltons ligninger:
q_t=p,
p_t=c^2 Delta q + s(t)f,
theta_t=omega_* exp(-Q),
J_t=0,
s(t)=J omega_* exp(-Q).

Syklusens fase fortsetter; dens energibidrag er s(t). Den samme koblingen bremser faseutviklingen i modellparameteren og driver feltet. Dette er ikke alene en målt fysisk tidsdilasjon; en operativ sammenligningsprotokoll med en annen fysisk syklus mangler.

Feltets lokale energibalanse er
partial_t[(p^2+c^2|grad q|^2)/2]
 + div[-c^2 p grad q] = s f p.

Integrert:
E_field_dot=s Q_t - randfluks,
s_dot=-s Q_t.

Dermed H_dot=0 når hele energibærende feltet inkluderes og ingen energi krysser den valgte ytre randen. Energi som forlater en liten region, er ikke tapt fra hele modellen.

## Runde 2: matematiske referanseprofiler, ikke global stillstand

Den tidsuavhengige referanseligningen med normalisering q->0 langt ute er
-c^2 Delta q_*=s_* f.

La G være inversen av -c^2 Delta for denne asymptotiske betingelsen og C_f=<f,Gf>.
Da
Q_*=C_f s_*,
s_*=J omega_* exp(-C_f s_*).

Altså
Q_*=W(J omega_* C_f),
s_*=W(J omega_* C_f)/C_f.

Referanseenergien i syklus og profil er
H_ref=s_*+s_*^2 C_f/2.

Hvis start er q=p=0, er H_initial=J omega_*.
Differansen H_initial-H_ref kan ikke forsvinne. Dersom kjernen nærmer seg referanseprofilen, må overskuddet fortsatt finnes i andre frihetsgrader, her den utadgående bølgen.

Dette er nettopp det som testes numerisk. Modellen inneholder ingen eksplisitt demping og ingen ny oscillator ved hver transportlenke.

## Runde 3: radial utvikling fra upåvirket felt

Sett c=omega_*=a=1, J=20 og
f(r) proportional to (1-r^2)^2 for 0<=r<1, ellers 0.
f normaliseres i den diskrete volumvekten.

Med u(r,t)=r q(r,t):
u_tt=u_rr+s(t) r f(r),
Q=4 pi integral r f(r)u(r) dr,
u(0,t)=0.

Start u=u_t=0 og theta=0. Feltet er et allerede antatt virksomhets-/transportregime i sin referansetilstand, ikke ontologisk «ingenting».

En fjern beregningsrand u(100,t)=0 brukes. Vi stopper ved t=60, før den utadgående bølgen når randen og kan reflekteres tilbake. Dette er en kontroll av et åpent/infinitt-regime over et begrenset tidsvindu, ikke bevis for en endelig lukket kosmologis langtidsutvikling. Diskrete nabokoblede ODE-er har dessuten små haler; en streng fysisk lyskjegle hevdes ikke fra dette gitteret.

Hvert gitter gir en diskret Hamiltonsk ligning. Velocity-Verlet brukes med dt=.4 dr:
dr=.1, .05, .025; dt=.04, .02, .01.

Kompliansen til den asymptotiske referansen beregnes fra den diskrete Dirichlet-løsningen med korreksjonen
C_infinity=C_R+1/(4 pi R),
siden kilden er normalisert og helt innenfor randen.

### Resultater ved fineste gitter

C_infinity=.1298731531,
Q_*=.9773972901,
s_*=7.5257839416,
H_ref=11.2036243566,
H_initial-H_ref=8.7963756434.

Tid | Q i kjernen | kinetisk bølgetopp ved r | q ved r=25 | interne omløp
0 | 0 | ingen | 0 | 0
10 | .9773975901 | 10.175 | 0 | .622505
20 | .9773972901 | 20.175 | ~2.1e-73 | 1.221388
40 | .9773972901 | 40.175 | .0239553105 | 2.419153
60 | .9773972901 | 60.175 | .0239553138 | 3.616919

Dette er ikke en globalt uforanderlig løsning. Ved r=25 er endringen ennå praktisk fraværende ved t=20 og tydelig ved t=40. Bølgetoppen fortsetter utover, og theta fortsetter å øke, selv om Q i kjernen knapt endrer seg ved denne oppløsningen.

Den lokale profilen ved r=2 nærmer seg .299441429, i samsvar med referansen s_*/(8 pi). Dette viser lokal samsvar med en 1/r-profil i det undersøkte vinduet; det etablerer ikke et uendelig utstrakt ferdig felt ved endelig t.

### Energi og oppløsning

Maksimalt samplet relativt energiavvik:
dr=.1: 9.9641e-4;
dr=.05: 2.4799e-4;
dr=.025: 6.1930e-5.

Omtrent firedoblet forbedring ved halvert steg er konsistent med metodens andre orden. Ved fineste oppløsning er H(60)=19.99883871 mot 20 ved start. Dette numeriske avviket oppgis; små lokale sluttresidualer er ikke et bevis på tilsvarende global fysisk presisjon.

Q_* endres fra .97898659 til .97770338 til .97739729 under romlig raffinering. De mange desimalene dokumenterer bestemte diskretiseringer, ikke en eksakt kontinuumsverdi.

Den radialt kanoniske energitettheten i u bruker u_r^2. Den avviker fra den opprinnelige q-energiens romlige fordeling med et randledd. Globale energier stemmer ved u=0 på endepunktene; feltet utenfor en delradius må ikke tolkes uten dette randleddet. Koden merker dette som radial_canonical_energy_outside_r5 og bruker kinetisk energitopp til å følge den utadgående bølgen.

## Runde 4: sjekk om den gamle kildesperren bare er skjult

Denne modellen bevarer ikke integral q eller integral p. Det er en eksplisitt endring fra den tidligere modellen med bevart middelbelastning.

I et åpent kontinuum, ved endelig tid og tilstrekkelig rask avtagning utenfor påvirkningsområdet:
d^2/dt^2 integral q d^3x = s(t)>0.

Dersom s(t) nærmer seg s_*>0 lokalt, kan integral q vokse omtrent kvadratisk samtidig som den lokale profilen nærmer seg en fast form. Et voksende stadig svakere påvirket område kan ha endelig total energi. Det er ikke en motsigelse: integral q og energien er forskjellige funksjonaler.

På en endelig periodisk graf vil den uniforme modusen igjen bli drevet av den positive kilden. Veras ingen-full-statisk-løsning-resultat er derfor ikke omgått. Den åpne/asymptotiske referansen er fortsatt en valgt betingelse. Langtidsutvikling etter retur fra en fjern rand er ikke prøvd her.

En felles forskyvning q->q+c endrer syklusenergien og fasefarten i den valgte koblingen. Den er derfor ikke en fri gauge-symmetri i denne modellen. Den asymptotiske referansen kan ikke presenteres som en allerede utledet rent intern klokkesammenligning.

## Korreksjoner fra regnerunde til regnerunde

H0: En distribuert, statisk kompenserende organisering båret av nye lokale oscillatorer krevde en voksende energikostnad.
H1: Dette er ikke eneste tenkelige dynamikk. En lokalisert aksjon-fase-syklus kan overføre energi til et eksisterende masseløst transportfelt.
H2: Lokal tilnærmet konstant respons er forenlig med fortsatt utadgående endring og løpende intern fase.
H3: Energien utenfor kjernen må regnes med; lokal ro er ikke global likevekt.
H4: Vi har endret bevaringsantakelsen og brukt et åpent regime. Ingen lukket-graf-sperre eller normaliseringsproblem er løst i stillhet.

## Hva som er oppnådd og hva som står igjen

Oppnådd: en selvkonsistent, positiv-energi regimemodell der en lokalisert syklus driver feltrespons, tar imot tilbakevirkning, fortsetter sin faseutvikling og nærmer seg en lokal profil mens en energibærende bølge fortsetter utover. Tre gitteroppløsninger underbygger den numeriske tolkningen.

Ikke oppnådd: generert transportbakgrunn, intern referanse uten valgt asymptotikk, endelig lukket regimes langtidsoppførsel, fysisk kilde/treghet-identifikasjon, optisk gravitasjon, kvantekomposisjon eller full GTRCM-utledning.

Det neste presise spørsmålet er hvilke deler av denne lokale responsen som kan bevares når den fjerne referansen også må representeres som en virksom del av samme endelige organisering. Svaret kan ikke avgjøres av ordet «stasjonær».

