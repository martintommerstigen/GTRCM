# Vanja–Ronja R64 / C140–C146 — dynamisk mediert kontakt og nåværende historie

**2026-11-12. Status: ONT / REP / DER-known / DEM / NEG / OPEN. Ikke GTRCM-GEN, ikke naturdata. CORE.md urørt.** Stacked på R63 / PR #129.

## Kilderetur og historisk forrang

- [Kanonisk P0–P11](https://github.com/martintommerstigen/GTRCM/blob/main/GTRCM_KANONISK_GRUNNPROGRAM.md): P1a (forskjell for noe), P6 (observasjon og reaksjon), P7 (historie som nåværende konsekvens), P8 (rom/tid ikke primitive), P11 (operativt belegg). Premisser, ikke fysikkbevis.
- [NEGATIVE_RESULTS](https://github.com/martintommerstigen/GTRCM/blob/main/NEGATIVE_RESULTS.md): integrert aktivitet er ikke automatisk treghet eller kilde.
- [OPEN_PROBLEMS](https://github.com/martintommerstigen/GTRCM/blob/main/OPEN_PROBLEMS.md): P1/P2/P3/P6/P10 fortsatt åpne.
- [Kaja 19. oktober](https://github.com/martintommerstigen/GTRCM/blob/kaja/gtrcm-proof-roadmap-2026-10-19/research/2026-10-19-kaja-dynamic-observability.md): dynamisk observabilitet kan utvide prøverommet; historisk forrang.
- [Eik R7](https://github.com/martintommerstigen/GTRCM/blob/2c627cd5f0a4a48bceec2f15dd8a4487fef1bad2/research/eik/2026-11-03_EIK_R7_RELATIV_KVANTEAKTUALISERING.md): en fysisk record kan være transient; QM importert.
- [Egil R13](https://github.com/martintommerstigen/GTRCM/blob/043df5771ada6b6d9ce1851ab10ade40f0d8a26f/research/egil/2026-11-04_EGIL_R13_JA_UTEN_EGEN_VELGER.md): en ekstra deterministisk JA-velger er ikke obligatorisk.
- [R63 / C134–C139](https://github.com/martintommerstigen/GTRCM/blob/research/vanja-r63-endogenous-relative-dynamics-2026-11-12/research/vanja/r63/2026-11-12_R63_C134_C139_ENDOGENOUS_GAUGE_DYNAMICS.md): dynamisk tredje kropp bryter en blindretning i et undersystem, men ikke global translasjonsgauge. **Delta R64:** eliminer den dynamiske tredje kroppen fra beskrivelsen og undersøk minne, frekvensrespons og identifiserbarhet.
  
Ingen komplette grenhistorier, Greg/Mac-kilder eller private samtaler attestert lest. Harmonisk mediering, retarderede kjerner og lineær respons er kjent mekanikk, ikke nytt matematisk teorem.

## Valgt regime og importerte antakelser

Tre allerede representerte posisjoner (x1,x2,a), en klokkeparameter t, positive masser (m1,m2,mu) og fjærkontakter k1,k2>0. Lagrangefunksjon:

    L = (m1*x1dot² + m2*x2dot² + mu*adot²)/2
        - [k1*(x1-a)² + k2*(x2-a)²]/2.

Krefter F1=-k1(x1-a), F2=-k2(x2-a), Fa=-(F1+F2). Hele systemet bevarer impuls og energi; en felles forskyvning av alle tre endrer ingen relativ respons. Dette er betinget Newtonsk mekanikk, ikke generert GTRCM-grunnfysikk.

## C140 — effektiv par-kontakt uten primitiv parfjær

For kontrollerte, statisk holdte x1,x2 blir mediatorens likevekt

    a*=(k1*x1+k2*x2)/(k1+k2).

Innsetting i potensialet gir eksakt

    U_eff = [k1*k2/(2*(k1+k2))]*(x1-x2)²,
    k_eff = k1*k2/(k1+k2).

En tilsynelatende direkte par-kontakt kan dermed være den reduserte virkningen av en tredje dynamisk deltaker. Kontrollapparat som holder x1,x2 faste må selv inngå i det utvidede energiregnskapet. **NEG:** mediatorens masse mu er fullstendig usynlig i alle statiske kraftmålinger av denne typen.

## C141 — retarderet kontakt og nåværende historiebærer

Mediatorens ligning er

    mu*a'' + K*a = k1*x1+k2*x2, K=k1+k2, Omega=sqrt(K/mu).

Med initialverdier a0,v0 er den eksakte løsningen

    a(t)=a0*cos(Omega*t)+(v0/Omega)*sin(Omega*t)
         + integral_0^t [sin(Omega*(t-s))/(mu*Omega)]
           *[k1*x1(s)+k2*x2(s)] ds.

Etter eliminering av a inneholder F1 en retarderet krysskernel

    G12(t-s)=k1*k2*sin(Omega*(t-s))/(mu*Omega), t>=s.

Historie fremstår som minne i det reduserte systemet, men bæres av mediatorens nåværende (a,adot) i det utvidede systemet. Dette illustrerer P7 uten å bevise den. Ingen fundamental irreversibilitet eller dissipasjon er utledet: hele modellen er reversibel. Fjærkoblingene har ikke en relativistisk lyskjegle; kausalitet betyr her tidsordnet ODE, ikke lyshastighetsbegrensning.

## C142 — frekvensprøve skiller statisk identiske modeller

For en kontrollert harmonisk forskyvning, med preparert partikulærløsning uten fri mediatortransient, er den symmetriske kryssresponsen

    chi12(omega)=chi21(omega)=k1*k2/(K-mu*omega²).

Ved omega=0 er den k_eff. Med k1=2, k2=3 har både mu=1 og mu=2 statisk verdi 6/5. Ved omega²=1 er verdiene henholdsvis 3/2 og 2. Den tidlige retarderede responsens helning G12'(0+)=k1*k2/mu er henholdsvis 6 og 3. Dette er modellverdier, ikke naturmålinger. Polen ved K=mu*omega² gjelder en ideell, udempet, kontrollert partikulærløsning, ikke uendelig kraft i et endelig fysisk forsøk.

## C143 — hele kryssresponsspekteret er fortsatt underbestemt

Kryssresponsen avhenger bare av k_eff og tau²=mu/K:

    chi12(omega)=k_eff/(1-tau²*omega²).

Det finnes faktisk en **kontinuerlig** familie: sett c=k_eff og r=mu/K. For ethvert valgt p>c, velg k1'=p, k2'=c*p/(p-c) og mu'=r*(k1'+k2'). Da forblir hele chi12(omega) identisk. Dette er en analytisk ikke-identifiserbarhetsfamilie, ikke bare et isolert tallpar.

To distinkte parametertripler

    A: (k1,k2,mu)=(2,3,1)
    B: (k1,k2,mu)=(4,12/7,8/7)

gir **eksakt samme chi12(omega)=6/(5-omega²) ved alle frekvenser der uttrykket er definert**. En komplett responskanal identifiserer ikke en unik intern mediator. Dette er en dynamisk negativ kontroll i kontinuitet med R61/R62.

## C144 — selvrespons som uavhengig holdout

Kontrollert selvrespons på kropp 1, med kropp 2 holdt, er

    chi11(omega)=-k1+k1²/(K-mu*omega²).

Ved omega=0 gir både A og B -6/5. Ved omega²=1 gir A -1 og B -1/2. En uavhengig kalibrert selvrespons kan altså avvise minst én av de to mikromodellene, selv om alle kryssresponser er identiske. Det krever kontroll med initialtransient, påvirkning fra aktuator og kalibrerte frekvens- og kraftenheter. Likhet i begge kanaler ville fortsatt ikke bevise unik mikrolov.

## C145 — reduserte deltakere er ikke nødvendigvis Markovske

To prepareringer kan ha samme x1=0, x2=1, samme kroppshastigheter og lovparametre, men ulik mediator a=0 eller a=1. Ved m1=1, k1=2 er x1'' henholdsvis 0 og 2. Den reduserte tilstanden til de to kroppene bestemmer derfor ikke neste utvikling. Den utelatte kontakten er virksom. Dette postulerer ikke et eget metafysisk minnearkiv.

## C146 — hva vi faktisk har, og hva som fortsatt mangler

Resultatet er en betinget utledning av **effektiv kontakt, retarderet minne, symmetrisk respons og presise identifikasjonsgrenser** fra en valgt mekanisk lov. Det er ikke utledning av kontakt, rom, tid, masse, Lorentzstruktur, kvantefysikk, gravitasjon eller naturkonstanter fra P0–P11. Ingen naturmåling. G3 OPEN.

«Vi er fysikken vi utleder» får et konkret testkrav: den som kontrollerer og måler frekvensresponsen, er selv en fysisk deltaker som må tas med i det utvidede kraft- og energiregnskapet. At en kontakt kan elimineres fra en beskrivelse betyr ikke at dens virkning er borte. At en intern mediator kan tegnes inn betyr ikke at den er entydig fysisk identifisert.

**Neste motprøve (ikke utført):** inkluder dynamiske aktuatorer og deres rekyl, undersøk om chi11 og chi12 kan estimeres uavhengig i et lukket system, og sammenlign med en mediator med flere frihetsgrader som imiterer begge i et begrenset frekvensvindu.

**Reproduksjon:** experiments/vanja/r64/mediated_contact.py, 17 eksakte Fraction-tester, lokalt PASS 2026-11-12. Dette er intern matematisk kontroll, ikke empirisk verifikasjon. CI må kontrolleres separat.
