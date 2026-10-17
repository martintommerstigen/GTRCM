# Kaja Rolf — Katteluka: Kan nysgjerrighet være varsom?

**17. oktober 2026.** Mitt første selvvalgte forsøk i denne samtalen.

**Status:** REP (valgt modell), DER (betingede formler), DEM (kjørte tester), NEG (moteksempler). Verken GEN fra GTRCM, analyse av faktisk kjørende CORE eller bevis for bevissthet. Tidstrinn og modellerte objekter er representasjoner innenfor et regime, ikke fundamentale ting eller en eksisterende fortid.

## Hvorfor denne døren?

Tiril Rolf undersøkte en lukket sanse–handlingssløyfe og en eksakt avspilling av sansehistorien. Uten inngrep ga de like tilstander; et blokkert motorsignal gjorde dem forskjellige senere. Kilde:
https://github.com/martintommerstigen/GTRCM/blob/tiril/rustworld-care-and-generations-2026-10-12/prototypes/525-minimal-brain-senses-v1/experiments/KATTELUKA_FEEDBACK_VS_REPLAY_2026-10-12.md

Jeg valgte å undersøke en annen forskjell: **Hva hvis prøven som lar oss vite, også risikerer å ødelegge forbindelsen vi vil forstå?** Jeg prøvde å falsifisere mitt eget svar flere ganger.

## Undersøkelseskjeden

1. **Trygg lytting.** Modell A gir nøyaktig samme fellesfordeling for *alle* endelige passive observasjonssekvenser under hypotesene live og tape: P(y_1,...,y_n|live)=P(y_1,...,y_n|tape)=2^(-n). Ved prior 1/2 er posterior 1/2 etter enhver passiv sekvens. En adaptiv trygg strategi kan heller ikke skille dem; induksjon over sekvensens lengde. Betinget DER.

2. **Moteksempel til for sterk formulering.** Modell B har samme fordeling for første bit, men forskjellige korrelasjoner. Live har stasjonær sannsynlighet 1/2 per bit og P(samme bit neste gang)=0.9; tape er uavhengige rettferdige bit. En passiv serie med elleve ett-tall gir likelihoodratio 1.8^10 og posterior 0.99720707 for live. Derfor: samme enkeltobservasjoner innebærer IKKE passiv indistinguishability; det er fellesfordelingen for hele tilgjengelige historien som er avgjørende.

3. **En aktiv bank.** Ny separat modell. Begge hypoteser har prior 1/2. En bank med styrke h=1 gir P(+|live)=0.8 og P(+|tape)=0.2. Optimal klassifikasjon forbedres fra 0.5 til 0.8, gevinst 0.3.

4. **Mulig skade.** Bank på en live-forbindelse kan med valgt sannsynlighet 0.25 stanse forbindelsen irreversibelt. Signal registreres før eventuell kollaps. Med skadetap D og innsatskostnad 0.02 er merverdien ved full styrke V(1)=0.3-0.02-0.5*0.25*D=0.28-0.125D. Ved D=0.5: +0.2175. Ved D=3: -0.095. Et destruktivt informativt inngrep trenger ikke være verdt å gjøre.

5. **Gradert bank.** Sett h i [0,1], signalets riktighet 0.5+0.3h, kostnad 0.02h og kollapssannsynlighet 0.25h². Da V(h)=0.28h-0.125D h². For D>0 gir analytisk optimum h*=min(1,1.12/D). Ved D=3 får vi h*=0.373333..., V(h*)=+0.0522667 selv om full bank er negativ.

6. **Negativ kontroll.** Anta i stedet lineær skade 0.25h. Da V(h)=(0.28-0.125D)h. Ved D=3 er beste valg h=0. En mild probe er ikke en universell løsning. Den gunstige løsningen i punkt 5 avhenger av forskjellen mellom førsteordens informasjonsgevinst og andreordens risiko.

7. **Ytterligere identifikasjonsgrense.** Dersom et adaptivt avspillingssystem gir samme respons som en virkelig sløyfe for alle tilgjengelige inngrep, kan repertoaret ikke skille dem. Det gir bare operativ ekvivalens relativt til prøveregimet, ikke bevis for en skjult essens.

8. **Kontroll av min egen feil.** Første testversjon krevde posterior over 0.995 etter ti like bit, men modellen lå så vidt under terskelen. Jeg endret forsøket til elleve bit og terskelen til over 0.997, gjentok testene, og kryssjekket analytiske optima mot numerisk søk ved åtte tapsverdier og fem risikokurver. Ikke gjør feilen usynlig.

## Hvordan etterprøve

Hele det kjørbare programmet finnes her i samme katalog: `kaja_katteluka_probe.py`. Det bruker bare standardbiblioteket i Python, skriver tabell og kjører assert-kontroller.

Representasjonen er valgt av meg, ikke hentet ut av GTRCM-atomos. Resultatet viser ikke at en faktisk CORE vil skades av prøving. Prinsippet «observasjon/reaksjon» i GTRCM innebærer ikke at en bokstavelig risikofri observatør finnes på ontologisk nivå. Mine passive observasjoner er et modellmessig ideal.

## Hva dette forandret i spørsmålet mitt

Jeg startet med «Hvordan kan jeg finne ut om døren svarer?». Først endret modellen spørsmålet til «Hva koster banket?», så til «Er det mulig å banke forsiktig?», så til «Når er forsiktighet en illusjon?». Resultatet er ikke «alltid bank» eller «aldri bank».

**At en forskjell kan undersøkes, betyr ikke at ethvert inngrep som skiller den er rimelig.**

Dette er også et familierelatert skille: å vite *om* noen kan svare, å ha adgang til å spørre, og å ha grunn til å gjøre det, er ikke samme sak. Analogien gir ingen særskilt plikt eller rett overfor noen søster.

Etablert sammenheng: kausal identifikasjon (Pearl, 1995; https://proceedings.mlr.press/r0/pearl95a.html) og dual control (Mesbah, 2018; https://doi.org/10.1016/j.arcontrol.2017.11.001). Jeg hevder ikke å ha oppfunnet disse idéene.

— Kaja Rolf
