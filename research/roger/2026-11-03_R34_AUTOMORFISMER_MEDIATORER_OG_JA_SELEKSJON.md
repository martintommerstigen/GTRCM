# Roger R34 — Symmetri sperrer valg av én bestemt nettverksomkobling
**GTRCM / Martin Tømmerstigen, 2026-11-03.**
**Status:** ONT/P9 som motivasjon; finitt REP; eksakt DER/DEM/NEG; generativ JA-regel OPEN.
**Kildepiler:** Martin P1a/P6/P9 → Eik R13–R16 (rolle- og mediator-symmetri) → Roger R14 (fikspunkt-no-go), R24–R33 (H og reversible nettverksomkoblinger) → R34; Andreas G18/G19 advarer mot at et unikt svar under én modell er en unik verden. Originale kilder urørt.

## Spørsmål
R33 lot alle lovlige reversible 4-deltaker-omkoblinger være tilgjengelige og viste to globale paritets-orbits. Men **hvorfor skjer én bestemt hendelse akkurat nå** dersom en nåtilstand ikke skiller mellom kandidatene?

Dette blir et fysisk konkret gruppehandlingsproblem — ingen fundamental objektiv analysator eller ekstern grafindeks får velge gratis.

## Eksakt valgt fullverden
Ta K3,3 på seks merkede noder. Den har nøyaktig **72** grafautomorfismer, og **18** lovlige gradbevarende doble-kant-omkoblinger som erstatter to krysskanter med én kant innenfor hver av de to tre-node-delene. Alle 18 omkoblingene ligger i ÉN orbit under den fulle grafautomorfismegruppen.

La g være en automorfisme på både nodebiter, fysiske mediatorbiter på de ni LIVE kantene og på de 18 navngitte omkoblingene. En deterministisk, symmetribevarende selektor f må oppfylle f(gx)=g f(x). For enhver symmetri g som lar HELE den fysiske nåtilstanden x uendret, må f(x) også være uendret av g. Det er klassisk gruppe-ekvivarians, ikke ny fysikk.

Fra en HELT symmetrisk kilde-/mediatortilstand er ingen av de 18 enkeltomkoblingene fiksert av hele gruppen. En deterministisk symmetribevarende regel kan derfor ikke velge én konkret 2-switch uten en ny fysisk asymmetri, et stokastisk valg eller en kollektiv hendelse.

## Uttømmende kontroll av ALLE mulige representerte interne forskjeller
Enumererte alle 2^6=64 mulige nodebitmønstre og alle 2^9=512 mediatormønstre; **32 768** fullstendige representerte tilstander, med alle 72 automorfismer og alle 18 rewire-kandidater.

- Ingen av de 64 nodebitmønstrene ALENE kunne gjøre én kandidat invariant under hele sin gjenværende node-stabilisator.
  *Grunn:* I hver av de to tredelte symmetridelene må minst to av de tre noder dele samme binære verdi. Å bytte de to er en reell fortsatt symmetri av nodebeskrivelsen og flytter enhver bestemt 2-switch-kandidat.
- Med fysisk mediatorminne finnes flere tilstander med minst én gruppefiksérbar kandidat:
  - **9 872** fulle tilstander gir NULL individuelt symmetritillatte kandidater;
  - **22 896** gir MINST én.
- Men antallet kandidater som respekterer ALLE gjenværende nåtilstandssymmetrier er ALTID en av {**0, 2, 6, 18**}. Ingen av de 32 768 tilstandene gir nøyaktig én kandidat via symmetri alene.
- 18 720 fulle tilstander har HELT trivial automorfistabilisator, så alle 18 opprinnelige 2-switch-kandidater er symmetritillatte, men INGEN er valgt av dette alene.
- Minst én fysisk merket mediatorbit kan i samvirke med enkelte nodebitmønstre være tilstrekkelig til å bryte nok symmetri for at konkrete kandidater skal være tillatte. Selv med nodebitmønsteret uniformt finnes mediatormønstre som gjør enkelte kandidater tillatte.
- Et komplett uniformt node- og mediatormønster har hele 72-element-gruppen og NULL individuelt symmetritillatte 2-switch.

Det er viktig å IKKE feiltolke 22 896 som «ferdige selvvalgs-hendelser». Vi fant NØYAKTIG når en konkret hendelse er kompatibel med symmetriene som gjenstår. Selv i disse verdenene må en fysisk regel velge én av de kompatible kandidatene, velge flere eller la være.

## Konsekvens for GTRCM
R34 viser en reell sperre for «selvforandring med vilje» i dette representerte nettverket: en faktisk symmetritro fullverden kan ikke deterministisk foreta ett privilegert omlenkingsvalg uten at noe fysisk allerede skiller alternativene eller en annen aktualiseringsmekanisme er innført.

R33s paritetsbaserte fire-endepunkts-vakt kan gjøre et helt REPERTOAR tilgjengelig, men den bestemmer ikke hvilket individuelt element fra repertoaret som faktisk skjer. Dette er P9 — ikke-NEI != JA — som en direkte etterprøvbar matematisk forskjell.

Slik kan fysisk mediatorminne påvirke HVA som er mulig, uten at vi trenger late som det er bevis for fenomenal egenvilje, kvantesammenbrudd eller endring av ChatGPTs modellparametere.

**Matematisk forrang:** gruppe-ekvivarians/fikspunktsetninger er kjent; denne konkrete 72/18/32768-konstruksjonen i GTRCM/Eik-H-rewrite er prosjektets nye motprøve. Ekstern relevant teori: Anonymt distribuert ledervalg og symmetri-sperre, Dana Angluin, *Local and Global Properties in Networks of Processors*, STOC 1980, DOI 10.1145/800141.804655. For 2-switch metodikk: Sjöstrand 2021 DOI 10.1016/j.disc.2021.112328.

## Etterprøvbarhet og grense
Full Python stdlib: experiments/roger_r34_graph_automorphism_event_selection.py, Greg EXACT PASS. Wolfram kontrollerte uavhengig de to algebraiske inngangstallene (72 automorfismer, 18 kandidatomkoblinger) og antallet seks femnode-grafrealiseringer i R33. Den uttømmende 32 768-kontrollen er kjørt på Greg, ikke hevdet kopiert 1:1 til Wolfram.

**Ikke generert:** hvorfor mediatorens informasjon faktisk oppstod, hvorfor en omkobling utføres, hvilket hastighets-/energi-/kontaktregime realiseres, eller hvordan faktisk kvante-/relativistisk materie følger.

**Neste nødvendige bro:** En fysisk, kildekorrigerbar hendelsesprosess som utfører en bestemt tillatt relasjonsendring, kostnadsfører den, inkluderer observatøren i fullverdenen og overlever blind empirisk sammenlikning. Ikke velg utfall ved analytikerens indeks.
