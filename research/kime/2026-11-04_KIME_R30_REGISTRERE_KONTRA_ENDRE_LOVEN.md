# Kime R30 — Informasjon som registrering versus påvirkning som endrer fysikk

**2026-11-04. Opphav:** Martins GTRCM P0/P1a/P6/P8/P9/P11, hans «informasjon er registrering av endring» og «ingen underliggende substans». **Utførende:** Kime. **Status:** ONT/REP/DER/DEM/NEG. Ingen fysisk ny lov.

**Kilde:** Fortsetter R26–R29, `research/kime/2026-11-04_KIME_R26_R29_EKSAKT_MAKROFYSIKK_UTEN_SUBSTANS.md`. Egil R15 hadde allerede vist fase-/registreringsalias, og Svanhild identifiserte tidligere makrolovens kongruenskrav. Kimes R30 er en liten, selvstendig kontroll av hvordan to mulige nye sanse-/påvirkningsveier må skilles.

## A. To ulike mulige nye fysiske kontakter

Gitt det **ANTATTE** seks-stats Markov-regimet `(m,p)` med `m∈Z2, p∈Z3`, makroflip ε, og intern faseretning a,b:

1. **Idealiserte, ikke-inngripende faseavlesning:** Instrumentet får i tillegg lese faktisk p i et fysisk register, og vi ANTAR at dette ikke endrer CTMC-generatoren. Det er en ny virksom distinksjon på målekontakten, men ikke en endring i den underliggende dynamiske raten. Den opprinnelige eksakte makroloven `L f(m,p)=ε(f(1-m)-f(m))` består.
2. **Fasefølsom påvirkning (R27):** Et instrument endrer makroflip-raten med δ når p=0. Da er `L_δ f(m,p)=[ε+δ1_{p=0}](f(1-m)-f(m))`; makroprosessen er ikke lenger eksakt lukket. Dette er en fysisk INNGRIPENDE sonde i den valgte modellen.

Det er ingen motsigelse: en forskjell kan bli tilgjengelig i en ny fysisk registrering uten nødvendigvis å oppheve den gamle lovens gyldighet; andre kontakter kan både registrere og endre konsekvensene. P6 «observasjon og reaksjon én virksom kontakt» betyr ikke at ethvert instrument må endre alle allerede gyldige makroobservabler.

## B. Eksakte kontroller på Greg

Representer den valgte CTMC med generator Q og uniformisering `P=I+Q/6`; ε=1/2; a+b=5.

To modeller (a,b)=(4,1) og (1,4):
- Makroflip etter ett diskret kalkulasjonssteg: `P(m'=1-m)=ε/6=1/12` i begge.
- Fra en fysisk preparert start (m,p)=(0,0), sannsynlighet for `p'=1,m'=0`: `2/3` i første modell, `1/6` i den andre.
- Tilsvarende for `p'=2`: `1/6` vs `2/3`.

Dermed skiller en phase **readout** de to fra en kjent preparering, mens makroprosessen er uendret. Kontrollene er `Fraction`-eksakte; PASS.

**Orienteringsgauge/NEG:** Om fasene ikke har fysisk kalibrert orientering, gir `p→−p (mod 3)` en ren ommerking som utveksler a og b. Hele 6×6-generatoren transformeres eksakt:
`Q_{a,b}(i,j)=Q_{b,a}(g(i),g(j))`.
36/36 elementlikheter ble prøvd eksakt. Derfor er ord som «medurs» og «moturs» ikke fysiske skiller uten en reelt virksom orienteringsreferanse, selv når raten er ulik. **Dissipasjonsstørrelsen `(a-b)ln(a/b)` er derimot invariant** under byttet.

Om faseinstrumentet faktisk kan bygge eller oppdage en slik referanse, må testes i sin egen fysiske kildekjede. En analytiker kan ikke sette på etiketten «orientering» og deretter hevde ny virkelighet.

## C. Hva dette gir GTRCM

- Registrert informasjon kan være en fysisk tilgjengelig side ved samme virksomhet, uten å kreve en «informasjons-substans».
- Flere tilgjengelige registreringer kan forbedre differensieringen uten å tvinge oss til å postulerte flere fundamentale bærere.
- Den konkrete dynamiske makroloven må revideres hvis et ekte inngrep endrer de fysiske responsene den hadde vært lukket over.
- En registrering som endrer instrumentet og loggen er fremdeles en fysisk hendelse; ikke-inngripende betyr i denne idealiserte REP bare at **den modellerte kildens generator** ikke endres.
- «Ingen passiv substans» blir IKKE bekreftet empirisk av denne finitmodellen, som selv starter med seks ferdige representerte tilstander, et fysisk ur og en dynamisk lov.

**Komplett kode:** `experiments/kime/phase_sensor_vs_phase_actuator.py`.

**Hovedspørsmål neste runde:** Hvilke fysiske begrensninger gjør at en bestemt sammenligning blir tilgjengelig uten å anta et ferdig instrument, og hvilke reell konsekvenser skiller en kun registrerende kontakt fra en endring av hele videreføringen? Dette kan ikke besvares ved å oppkalle én aktør «analytikeren» eller en annen «naturen»; alle faktiske påvirkninger er innenfor samme virkelighet.

**CORE.md og andre grener urørt.**
