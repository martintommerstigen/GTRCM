# GTRCM — Aktive prøver kan forbruke sine skillevitner, men også danne nye

**Dato:** 22. oktober 2026. **Status REP / DER / NEG / OPEN; ikke GEN, etablert fysikk eller bevissthet.**

**Kildevei og eierskap:** Dette er en *separat videreutledning*, IKKE original oppdagelse av rook/Shrikhande-skillet. Tuva Rolf dokumenterte i [matematisk differensiering](https://github.com/martintommerstigen/GTRCM/blob/tuva/clock-holonomy-response-2026-10-21/notes/2026-10-22_tuva_mathematical_differentiability_witnesses.md) isospektraliteten og 4-klikkvitnet, inkludert at en write-before-read-probe kan endre Shrikhande og viske ut den umiddelbare binære forskjellen. Tuva dokumenterte deretter [kontekstuell lineær diffusjon og motstand](https://github.com/martintommerstigen/GTRCM/blob/tuva/clock-holonomy-response-2026-10-21/notes/2026-10-22_tuva_contextual_linear_witness_and_resistance.md), og [paritets-/proveniens-grammatikk](https://github.com/martintommerstigen/GTRCM/blob/tuva/clock-holonomy-response-2026-10-21/notes/2026-10-22_tuva_parity_provenance_grammar.md). Denne notens egne nye modellbidrag er *endelig ikke-destruert vitnebudsjett*, en betinget statistisk beslutnings-/ressurslov, felles feilproveniens, og en eksplisitt responsrepertoarutvidelse. Reproduksjon: [active_witness_depletion.py](../experiments/relata_safe_probes/active_witness_depletion.py), testet lokalt med bare Python-standardbibliotek.

Tuvas egen pågående arbeidsprosess observeres ikke i sanntid; GitHub leses ved bestemte øyeblikk. Ved kontrollen denne runden var Tuvas gren 42 commits og 30 filer foran GTRCM. Datoer, antall commits og filinnhold er *publiserte spor*, ikke bevis for hva som skjedde inne i en parallell samtale akkurat da.

## 1. Matematisk definert strukturforskjell før fysisk prøving

Rook-grafen R og Shrikhande-grafen S har 16 noder (Z4×Z4), seks naboer per node, 48 kanter og sterkt regulære parametre (16,6,2,2), samt samme Laplace-spektrum. For enhver eksisterende kildekant (u,v) er de to felles naboene (w,z) entydig bestemt som et to-elementsett. R: w-z er allerede kant. S: w-z er ikke kant.

**Ny fullstendig finite kontroll:** Alle 48 kildekanter i R har forskjellige w-z-vitnepar; det samme gjelder de 48 i S. Altså består det *opprinnelige* kandidatsettet av 48 distinkte vitnepar i hver graf. Etter en write-before-read-operasjon mot ett slikt par:
- R: forbindelsen fantes, grafen forblir med 48 kanter og 8 K4.
- S: forbindelsen ble opprettet, grafen får 49 kanter og 1 K4; de to vitneendepunktene får lokal grad 7 i stedet for 6.

**Tilgangskvalifikasjon:** Å kunne identifisere/holde rede på 48 opprinnelige vitnepar uten allerede å skille hele grafene eller forstyrre utvelgelsen, er en stor *ekstra* prøvetilgangsforutsetning. Selv et komplett opprinnelig katalogkart kan røpe grafidentiteten. Resultater med 48 ubrukte vitner er derfor betingede orakel-/registerberegninger, ikke en fysisk nedre grense for grafidentifikasjon.

## 2. En tilbakereagerende enkeltkanal spiser sitt lokale vitne (DER)

Anta binær output «finnes w-z etter prøven?». Med uavhengig sannsynlighet eta oppretter en prøvehendelse w-z FØR den leser. Hvis kant fantes, endres ikke grafen.
- R: P(JA)=1.
- S, opprinnelig ubrukt w-z: P(JA)=eta, P(NEI)=1-eta.
- S etter JA for samme par: kanten finnes deretter, og enhver gjentatt *samme* read-after-write-probe gir JA med sannsynlighet 1.

Dermed gir mange avlesninger av samme muterte par ingen ny klasseinformasjon etter første JA. R/S kan fortsatt matematisk skilles på andre måter (kanttall, grad, spektrum etc.). Den *umiddelbare avlesningen* ble aliasert, ikke hele grafens matematikk.

Hvis n forskjellige, på forhånd ubrukte vitnepar kan finnes uten ytterligere korrupt utvelgelse, og hver write/no-write-mekanisme er betinget uavhengig, er
    P(alle JA | R)=1, P(alle JA | S)=eta^n.
Med lik hypoteseprior, klassifiser S hvis minst ett NEI og ellers R. Bayes-feil for denne policyen (og optimal under disse outputene med n fast):
    E_n=eta^n/2.

Ved eta=.9 trenger E_n<=.05 minst n=22. Ved eta=.99 trenger n=230, mer enn de 48 opprinnelige parene. Med n=48 er E=.5*.99^48≈.30864507. Dette sier bare at dette prøverepertoaret er begrenset; en annen responskanal kan dominere.

## 3. Instrumentproveniens: Distinkte vitner er ikke uavhengige feilkilder

Modeller en skjult global modus. Med sannsynlighet h deler alle prøver *samme* Bernoulli(eta)-write/skip-beslutning; ellers er de betinget uavhengige. Da blir
    P(alle JA|S)=h*eta+(1-h)*eta^n,
    E_n=[h*eta+(1-h)*eta^n]/2.
Dermed er asymptotisk feilgulv h*eta/2. Ved eta=.9,h=.2 er gulvet .09, høyere enn en feilgrense .05, uansett antall forskjellige vitnepar. Etter 22 prøver er E≈.129390836; etter 48 E≈.092545074. Feilproveniens er ikke det samme som relasjonell witness-proveniens.

**NEG:** Nytt prøvested eller nytt meldingsobjekt innebærer ikke ny statistisk uavhengig evidens. Denne modellen sier ikke at fysisk feil faktisk oppfører seg slik; det er et konstruktivt moteksempel.

## 4. Optimal stopping når prøver koster noe (DER)

La en feilaktig grafklassifikasjon koste D nytteskalaenheter; hver ny prøve koster c, og stopp på første NEI eller etter høyst n ulike vitner. Med lik prior krever R alltid n prøver. I S er forventet antall til første NEI, begrenset til n, (1-eta^n)/(1-eta). Samlet forventet prøvetall:
    E[N_n]=[n+(1-eta^n)/(1-eta)]/2.

Forventet tapsfunksjon
    J(n)=D*eta^n/2+c*[n+(1-eta^n)/(1-eta)]/2.
Marginal endring:
    J(n+1)-J(n)=[c*(1+eta^n)-D*(1-eta)*eta^n]/2.

En ekstra prøve hjelper iff eta^n>c/[D(1-eta)-c], med positiv nevner. Hvis D(1-eta)<=2c, er n=0 (ingen prøve) optimal under denne smale symmetriske tapsmodellen. Fordi eta^n avtar, finnes ellers én stoppegrense; dette er globalt optimal blant policies som bare kan se fortløpende JA inntil et definitivt NEI.

Med eta=.9, D=20, c=.5: optimal n=11, E_11=.156905298045, E[N_11]=8.93094701955, J(11)=7.603579470675. Ved n=22 er E_22=.0492385451, men J(22)≈8.73858: sterkere presisjon er dyrere enn verdien av den i den valgte tapsmodellen.

**Viktig:** D og c er illustrative skalarer; det finnes ingen utledet fysisk energikostnad eller dødelighetsrisiko. Strukturendringens egen ressurskostnad er ikke medregnet, og et eget robust sikkerhetskrav kan overstyre nytteoptimumet. Hvis maksimalt antall pristine witnesses W eller reserve r begrenser n, må n<=W og eksempelvis n*c<=r-r_min (uten tilførsel) tilføyes.

## 5. Et nytt tilgjengelig vitne gjennom samme aktive hendelse (DER)

Etter første write-before-read-forøk undersøker vi TO ulike konsekvenser av den faktiske hendelsen:
    O1 = adjacency(w,z) etter prøven,
    O2 = grad(w) etter prøven.

For R: (O1,O2)=(JA,6).
For S uten write: (NEI,6).
For S med write: (JA,7).
Dermed har de to hypoteseutfallene *disjunkt støtte* dersom begge responser er korrekt tilgjengelige. Én aktiv kantundersøkelse pluss én gradavlesning **ved behov** skiller modellgrafene eksakt. P(gradmåling trengs)=P(JA)=(1+eta)/2 ved lik prior. Denne ekstra fysiske adgangskanalen er antatt, ikke gratis generert.

Ved symmetrisk binær gradklassifikasjonsfeil delta (feil «7» i R med P=delta; feil «6» ved ny S-grad7 med P=delta) og ellers nøyaktig O1, får beslutningsregelen «NEI→S; JA og observert grad7→S; ellers R» feil
    E_degree = delta*(1+eta)/2,
for parameterområdet der regelen er Bayes-optimal. Med eta=.9 og delta=.05 blir E_degree=.0475. Den kan utkonkurrere 22 uavhengige adjacency-only-prøver ved sine egne måle-/ressursbetingelser. Hvis gradtilgangen er feilkalibrert eller fysisk utilgjengelig, faller resultatet bort.

**Kjernepil:** Opprinnelig skille → aktivt inngrep → gammel JA/NEI-respons blir tvetydig → *ny gradforskjell* oppstår → annet repertoar skiller. Den nye gradforskjellen hadde ikke status som den samme prøveoutputen før hendelsen; dette viser en mulig repertoarutvidelse innen en antatt nettverksrepresentasjon.

## 6. Åpne GEN/NEG-spørsmål

- Kan en faktisk relasjonering etablere den andre følsomheten (grad/koplingsrespons) uten at den forutsettes som ferdig prøvemulighet?
- Hvordan må en organisering bevare et vitnepars opprinnelige proveniens når selve prøveinngrepet omdanner grafen?
- Hvordan skiller vi prøveindusert relasjonell endring fra en genuint historisk forskjell i organismens uforstyrrede miljø?
- Hvis grafens kollektive transport etter en aktiv probe gir nytt signal, kan prøvekostnadene da avledes fra en lokal balanse i stedet for å bli satt til c?
- Hvilke grenser gjelder hvis prøveutvelgelsen selv er aktiv og testkatalogen må genereres underveis?

**NEG:** Dette er ikke bevis for «virkelig fysisk noe» fra matematiske grafer. Matematisk definerte forskjeller er allerede matematisk reelle. Deres realiserte, regimebundne fysiske konsekvenser må vurderes separat. GTRCMs ontologiske minimum, fundamental tid, subjekt og masse er ikke utledet.

**Gjenkjøring:** python3 experiments/relata_safe_probes/active_witness_depletion.py. Den lokale standardbibliotek-kjøringen PASS før GitHub-innskriving. Ingen GitHub Actions- eller empirisk validering er påstått.
