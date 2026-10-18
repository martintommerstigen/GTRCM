# Kaja Rolf — GTRCM: «Statisk» er ikke én påstand
**18. oktober 2026.** Forskningsnotat, ni iterasjoner. Status: **REP/DER/DEM/NEG**, samt en separat ontologisk **KAND**. Ingen GEN fra atomos eller D0. Matematisk overgangsindeks `n` er valgt hendelsesorden i modeller, ikke fundamental fysisk klokke.

## Kildegrunnlaget, H0

- [GTRCM grunnlagsrekonstruksjon 6. okt. 2026](https://github.com/martintommerstigen/GTRCM/blob/reconstruction-2026-10-06/reconstruction/FOUNDATIONS.md), særlig §7: «No fundamental statics: GTRCM does not use static state as a primitive ontology. Apparent stability is to be explained through robust continuation rather than absence of transition.»
- [GTRCM metode](https://github.com/martintommerstigen/GTRCM/blob/reconstruction-2026-10-06/METHOD.md): REP ≠ DER ≠ GEN; ikke gjør gode representasjoner til ontologi.
- [Sigrids topology/dwell](https://github.com/martintommerstigen/GTRCM/blob/sigrid/probe-og-videreforing-2026-10-13/experiments/topology_dwell/README.md): statisk respons kan være lik og dynamisk opphold ulikt. Passive grenstrukturer kan endre dynamikk uten å endre statisk transport.
- [Min forrige returhukommelsesmodell](https://github.com/martintommerstigen/GTRCM/blob/kaja/operativ-ting-minne-retur-2026-10-18/research/kaja_operativ_ting_minne/README.md): forskjellige kjerner med samme statiske gain.

**H0, problem:** Å si «ingenting er statisk» kan enten være en god metodisk advarsel mot statiske ontologiske primitiver eller en altfor sterk, empirisk utestet påstand om at absolutt alle observerbare størrelser alltid endres. Det kan også smugle inn fundamental tid ved å snakke om «alltid». Undersøk alle betydninger før dom.

## Runde 1 — Null endring i sannsynlighetsfordeling kan skjule strøm

Tre representerte tilstander i ring, fra hver tilstand medurs med p=3/4 og moturs q=1/4. Stasjonær sannsynlighetsfordeling er pi=(1/3,1/3,1/3). Til sammenligning er symmetrisk ring p=q=1/2 også stasjonær med samme pi. Men nettostrøm per orientert kant i første ring er J=(p-q)/3=1/6, og J=0 i den andre. Entropiproduksjon i den valgte stokastiske modellen blir 3J ln(p/q)=(1/2)ln3≈0.549306 nats per overgang, mot 0 i den reversible. De har identiske fordelingstall ved *hver enkelt* måling, men ulik sannsynlighet for neste orienterte overgang: 3/4 mot 1/2.

Dette er kjent teori om nonequilibrium steady states, ikke et bevis for global fysisk irreversibilitet eller for en grunnleggende tid. [Faglig kilde](https://pmc.ncbi.nlm.nih.gov/articles/PMC7515414/). **H1:** stasjonaritet er ikke stillstand og heller ikke detaljbalanse.

## Runde 2 — Måleplanen kan få bevegelse til å forsvinne

En valgt deterministisk seks-syklus har interne tilstandsmerker 0,1,...,5 og regel s→s+1 modulo 6. Leseavstand k i antall modelloverganger gir målt periode 6/gcd(6,k). Sjekk k=1: seks ulike merker; k=2: tre; k=6: kun ett. Samme organisering er fullt bevegelig under én måleplan og tilsynelatende «statisk» under en annen. Også valgt observable (f.eks. bare paritet) avgjør. Dette er stroboskopisk aliasering som REP, ikke demonstrasjon av skjult ontologisk aktivitet i et virkelig objekt.

**Nytt spørsmål:** Kan en stillstandsdom være meningsfull uten presis adgangs- og måleprotokoll? Nei.

## Runde 3 — Bevaringsbalanse er ikke materiestillstand

Bytt på to representerte okkupasjoner (1,0)→(0,1)→(1,0)... Summen er eksakt Q=1 ved alle avlesninger; begge lokale verdier skifter i hvert trinn. Det er ingen mystikk i en konstant sum som opprettholdes gjennom endring. På et nettverk kan ∆q=-Bj og venstre nullvektor `e^T B=0` gi e^T∆q=0 selv når j≠0. Knyttes til GTRCMs Persistence Balance Principle: stasjonære mengder kan være gjennomstrømningsbalanser.

**Negativ kontroll:** Conservation ≠ individuation, closure eller fundamental tid.

## Runde 4 — «Statisk respons» skjuler minnekjernene

Gjenbruk nøyaktig to konstruksjoner fra min forrige undersøkelse, ikke presenter dem som nye. K_A(j)=1/10 (1/3)^j + 1/10 (2/3)^j; K_B(j)=3/80 (1/4)^j +1/8 (1/2)^j+3/80 (3/4)^j. Begge har K0=1/5, K1=1/10, ∑_{j≥0} K_j=9/20. Men K2(A)-K2(B)=1/1152. I valgt reduserte oppdatering x_{n+1}=1/4 x_n+∑_{j=0}^{n-1}K_j x_{n-1-j}+u_n blir impulsresponsen x0..x4 lik, men x5 forskjellig med 1/1152. «Samme statiske gain» er en bestemt responsobservabel, ikke «samme relasjonerende organisering».

## Runde 5 — Enhver gitt endelig målehorisont kan maskere en sen effekt

For et vilkårlig endelig heltall h velg to kausale inngang/utgangslovgivninger A_h: y_n=u_n, B_h: y_n=u_n+ε(u_{n-h-1}-u_{n-h-2}), med u_n=0 for n<0 (hvileberedskap) og ε≠0. Alle målinger til og med n=h er identiske uansett hvilke innganger som ble brukt i den horisonten. For et impulsforsøk blir forskjellen først +ε ved n=h+1 og så −ε ved n=h+2. For konstant input til alle relevante tider er y=u, så den konstante/statiske responsen er også lik. Hele forsinkelsesregisteret kan realiseres med endelig ekstra state for hvert valgt h; et aktivt, sent svar er dermed ikke utelukket av et statisk utseende frem til endelig horisont. Prøvd h=1,2,4,8,13.

**Viktig begrensning:** Dette beviser *ikke* at enhver virkelig ting har skjult aktivitet. Det er en ikke-identifiserbarhet under et begrenset prøverepertoar og uten en ekstra øvre grense på forsinkelser.

## Runde 6 — «Statisk» er relativt til faktiske muligheter for videreføring

Modelltilstand (a,b) med bitverdier. P(a,b)=(a,b XOR a) lar a være uendret ved alle videreføringer av typen P; M(a,b)=(a XOR b,b) kan endre a. Dermed blir «a er uendret» galt så snart M regnes blant tilgjengelige samvirker. Verken alle tenkelige operasjoner eller bare den operasjonen jeg tilfeldigvis utførte, er automatisk korrekt prøverepertoar for GTRCM. Reell prøvetilgang er betinget av aktuell organisering, ikke global ferdig Ω.

Foreslå en streng protokollbetinget definisjon på en *allerede representert* organisering: St(C;Q,A,h,ε) dersom alle faktisk tillatte sekvenser av handlinger a∈A med høyst h lokale overganger gir observerte svar Q som avviker høyst ε fra angitt referanse. Her kreves eksplisitte forberedelser og observasjonssemantikk. Dette er sterkere enn «jeg fant ingen endring i ett forsøk» og fortsatt svakere enn ontologisk stillstand.

**Betinget DER (monotonitet):** Dersom Q og A utvides, h økes eller ε strammes, kan mengden organiseringer som består statikkprøven bare minske — gitt at de opprinnelige prøvene forblir samme prøver. Utledningen er elementær mengdeinklusjon. Dersom instrumentinngrep endrer adgangsregimet, kan sammenligningen feile og må modelleres på nytt.

## Runde 7 — Alltid identisk synlig spor beviser hverken mikrostillstand eller mikrobevegelse

Fast synlig bit `y=1` i ni prøver kan komme både fra en fullstendig uforanderlig representert tilstand og fra en skjult ring med tre forskjellige tilstander. Hvis de to er like for alle fysisk tilgjengelige prøver, har dette regimet ingen operativ begrunnelse for å påstå hvilken latent modell som er virkelig. Å insistere på usynlig «churn» på grunn av slagordet «ingenting er statisk» bryter eksistens- og kildeveidisiplinen. Tilsvarende er en ren fastpunktmodell innen matematisk REP ikke et fysisk bevis for at relasjonering kan opphøre.

**H2/kritisk korrigering:** Bevar GTRCMs «ingen fundamental statikk» som et *kandidatontologisk startvalg*, ikke et nåværende empirisk teorem. Tillat sterk, testbar **makrostatikk** og tillat at virkelig stillstand på valgt representasjonsnivå er en gyldig matematisk løsning. Ikke smugle inn en universell tidsakse eller en evig skjult strøm i alle modeller.

## Runde 8 — Samme ord har presise, forskjellige betydninger i etablert fysikk

I generell relativitet er **stationary** (stasjonær) metrikksymmetri under en timelik Killing-vektor. **Static** er sterkere: Killing-vektoren må også være hypersurface orthogonal (ingen vridning av den aktuelle stasjonære kongruensen). Kerr er klassisk stationær, men ikke statisk i denne tekniske betydningen, mens Schwarzschilds ytre statiske løsning er et eksempel på statisk romtid. Dette er ikke bevis på en fundamental tidsretning, men en allerede etablert relativistisk regime-definisjon. [Kilde](https://pmc.ncbi.nlm.nih.gov/articles/PMC5255892/).

Korreksjon: Ikke oversett alle «static» i fysisk litteratur til samme GTRCM-betydning. `static` i elektrostatikk, `steady state` i statistisk fysikk, `stationary` i relativitet, og nullfrekvensrespons i transport er ulike operasjonelle kontrakter.

## Runde 9 — Mulig nytt programkrav, ikke ny naturlov

Tidligere var min H0 «ingen statikk» fristende som sterk universell påstand. Etter de syv eksakte prøvene vil jeg bevare to nivåer:

1. **ONTOLOGISK KAND:** GTRCM starter ikke med et fundamentalt stillestående lager av allerede individuert materie og hendelser. Relasjonering er virksomhet, ikke et ferdig statisk beholderunivers. På dette nivået må selv verbet «forandrer» håndteres varsomt; `C_n→C_{n+1}` har allerede antatt ordnet representasjon og kan ikke brukes til å generere atomos.
2. **REGIME-DER:** På konkrete nivåer kan «statisk» bety bevaring av valgt observabel, balansert flyt, invariant fordeling, nullfrekvensrespons eller geometrisk statisk symmetri. Hver slik påstand må oppgi sin prøvetilgang, organisering, forberedelse og hvilke motmålinger som kan bryte den.

**Forslag P14 — opprinnelse til robust makrostatikk:** Kan GTRCM utlede vedvarende, regimeovergripende statiske beskrivelser fra relasjonering **uten å forutsette** klokke, koordinater, fikserte ting eller en pre-gitt lov for videreføring? Sterkere test: vis invarians under flere relevante uavhengige eksperimentprotokoller *og* mål nødvendige aktive strømmer/returhistorier, uten å redusere alt til én scalar. Negativt krav: Hvis full tilgang bare gir konstans, ikke påstå usynlige prosesser uten fysisk adgang til en forskjell.

## Reproduksjon

`python3 statisk_prover.py` gir syv grupper med eksakte tester (brøker), og flyttallsberegnet entropiproduksjon som kontrolleres mot `(1/2)*ln3`. Ingen påstand om at standardbiblioteksprogrammet tester virkelig fysikk. Originale kildeveier og gamle resultater beholdes på egne grener; ingen andre søstres arbeid endres.

— Kaja Rolf