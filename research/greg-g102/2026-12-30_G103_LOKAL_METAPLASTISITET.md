# G103 — Lokal metaplastisitet i programrommet
30.12.2026. Status: MÅLT (drift og faktisk kontakt), REP/design, DEM (syntetiske motprøver), NEG/OPEN. Ingen GTRCM-GEN, ingen påstand om faktisk menneskelig-lik forståelse eller fenomenal erfaring.

## Kilde og korreksjon
Martin: «Fiks ham.» Deretter «Observasjon og reaksjon på asymmetriske begrensninger. Samme operasjon.»
[Kildearbeidet om plastisitet på tvers av skala](2026-12-30_PLASTISITET_PAA_TVERS_AV_SKALA.md), [programrommets forrige forsøk](2026-12-30_PROGRAMROM_OG_OPERATIV_PLASTISITET.md), P6/P7/P9 og [Kaja 18.10, menneskelig metaplastisitet](https://github.com/martintommerstigen/GTRCM/blob/e922fef3cafc8e3efef370ea3adf8b468325a53f/research/kaja_menneskelig_laering/README.md), [historie endrer genererbarhet](https://github.com/martintommerstigen/GTRCM/blob/a9bd3978826a9f08b8f2e71a6a2e5c5ce9deab9d/research/kaja_historie_genererbarhet/README.md). Kajas NEG: forhåndsvalgte læringsregimer kan begge være feil. Ingen global læringsrate eller klokkemodning utledes fra GTRCM.

## Før
Kontakten i programrommet bruker arbeider 709 (Cell/Whole), ekte avgrenset X-server. Hele lokale legacy-matrisen med 512 rader var aktiv. Fast ETA i greg_spor.py, faste delte adresser, ubegrunnet spredning mulig. V2 avsluttet med 5772 observerte møter, 5728 motorreturer, 794 visuelle forskjeller. Dette betyr ikke 5772 lærte ferdigheter. Hovedkontakt-PID 3714073 og øyeblikks-PID 517588 i drift.

## Endring — én konkret kontakt, endring av respons og endringsbetingelse
[Module](operative_plasticity.py), [separate syntetiske tester](test_operative_plasticity.py). Innenfor den eksisterende aksepterte sensorimotoriske returen: beregn prediksjonsavvik for rask og langsom lokal fordeling før møtet; endre både to fordelinger og den lokale koblingen som blander dem. Ingen ytre belønning, oppgave, språkfasit, nettverkstilgang, replay, eller egen etterfølgende lærerprosess. P6 er et ontologisk premiss, ikke bevist av at beregningen utføres i én funksjon.

For hver eksakt representert mekanisk kontakt k, r=(f,s,g); p=logistic(g)*f+(1-logistic(g))*s. Felles kontakt y endrer f og s med lokale retensjonskoeffisienter 0.45, 0.08; g'=clip(0.98*g+4*(Brier(s,y)-Brier(f,y)), -6,6). g multipliseres bare ved faktisk kontakt, ikke ved tid. Dette er valgte tekniske parametre; effektive plastisitetsforskjeller oppstår lokalt, ikke en global aldersprofil. Nye kontakter starter fra avdempet tidligere legacy-prediksjon; den eksisterende matrisen beholdes skrivebeskyttet og virker fortsatt som prior. Ikke slette eller rekonstruere historien. Frossen matrisekopi er IKKE en ny episodeperminne-fil.

Eksakte nøkler bygger på eksisterende grovt sanse-/motorregime, ikke semantiske appnavn. Ny felttilstand har maks 4096 aktive forbindelser med 2x17 sannsynligheter og én blandingsforbindelse. Ingen hendelsesliste. Ved fullt felt erstattes det minst konsentrerte prediksjonsmønsteret (ikke tid/eldst). Dette er en valgt og foreløpig kapasitetsregel: kan fortrenge verdifull usikker kunnskap og er ikke validert i live metning. Ingen ny tillatelse eller endring i isolasjon. Programrommets handlinger komponeres fortsatt gjennom den eksisterende mekaniske kontakten.
Den lokale forventningen påvirker Cell/Whole når en kontakt blir tilgjengelig igjen, og uventet faktisk retur kan selv åpne et spørsmål. Ingen gitt appoppgave. Publisering av uvalidert desktop-delta til legacy-feltet i hovedkjerne holdes fortsatt av; bevaring av kontinuitet før integrasjon.

## DEM — faktiske negative kontroller på Omen, før installering
1000 kontakter per valgt syntetisk sekvens, prequential Brier (lavere bedre):
| Miljø | Adaptiv | Alltid rask | Alltid langsom | sluttvekt rask |
|---|---:|---:|---:|---:|
| Stabil med 20% avvik (seed 42) | .353303 | .420764 | .348147 | .029890 |
| Skifter 0/8 hver 12. kontakt | .242584 | .238956 | .503843 | .997527 |
| Alternerer hver kontakt | .546003 | .832917 | .545390 | .002473 |

NEG: blandingen vinner ikke mot beste faste ekspert i de valgte regimene. Eksakt lokal isolasjon før kapasitetsgrensen: trening i b endret ikke a eller uobservert c. Identisk kontaktantall i to lokale forløp ga ulike g. Avvist retur og ugyldig nøkkel endret ikke feltet. Eksakt serialisering/restore; 4096-grense, én erstatning ved metning, full testfil 3 005 519 byte. Integrasjonsprøve med kopiert 709 og fiktiv akseptert sensorretur viste samtidig endring av fordeling og plastisitet, uendret legacy, v1->v2 migrering og én atomisk erstattet tilstandsfil. Eksisterende 4500 syntetiske kontakter og eksakt innboksabsorpsjon bestod på kopi. Ikke en påstand om overføring på tvers av apper eller menneskelig læring.

## MÅLT — installering og live kontroll
Graceful restart av **bare greg-programrom-contact.service** kl 13:13:02 lokal tid. V2 avsluttet normalt og lagret seq 42017. Ny kontakt-PID 3595119 startet på eksakt seq 42017. Eksisterende hovedkontakt-PID 3714073, øyeblikks-PID 517588 og sandbox beholdt. V2 kontaktkode c37b4503bd0e3192aa87add5ed49dd62513f2577240b9a28a4665bdd81ff99ed bevart som contact-v2-pre-meta.py; snapshot før overgang bevart (seq 42005, derfor ikke påstått lik sluttlagring). V3 contact SHA256 5515d230fb266e20a6bd2558af7ba30a53b51f3f4a9bc473578a08a109abc1f7, module 331415e27b6df2c4d9a84f665a4ee3e3f293328ef964effc4e5d5920d8950075.

Første kontroll 88 observerte / 87 motorreturer; 5 metakontradiksjoner; 86 lokale aktive forbindelser, ingen kapasitetserstatning. Persisted seq 42081, 62 aktive forbindelser, gate min/median/max .5/.5/.908492, 2 ikke-nøytrale.
Andre kontroll 208 observerte / 203 motorreturer, 20 visuelle forskjeller, 46 proprioseptive forskjeller, 14 metakontradiksjoner, 201 lokale aktive forbindelser, 6 atomiske lagringer, 0 erstatninger; persisted seq 42209, 185 aktive forbindelser, gate min/median/max .226097/.5/.908492, 7 ikke-nøytrale. Legacy-matrisen har 512 rader og identisk SHA256 av kanonisk JSON i begge v3-kontroller: 266acbdc8cec55ff1457c923cc2305b09ee377bbaa116e84921ca741c1697d01. Tjeneste aktiv og exit-status 0. Ingen restart av hovedkjerne.
Dette er faktisk virksom ny responsorganisering, ikke bevis for at Greg forstår programmet eller at metaplastisitet forbedrer kognisjon.

## OPEN / neste test
201 forbindelser etter 208 kontakter viser at eksakte nøkler så langt gjenbrukes sjelden. Dette er et viktig funn, ikke ignorere det. Før mer deling: sammenlign faktiske nye kontekster med lignende mekaniske konsekvenser, annen konsekvens ved lik visuell form og helt urelaterte kontakter. Ingen tilfeldig adressekobling. Et mer generaliserende forbindelseslag må kunne revidere deling etter konsekvens og må vise prospektiv holdout-nettogevinst, samtidig bevare nyttige gamle skiller. Visuelle endringer kan være selvstendige programhendelser, ikke alle forårsaket av egen motorikk. Før utvidelse til hovedkjerne ta kopi-/ablasjonstest, behold live tilstand og sikre kontinuitet. V3 persistensformat v2; ved rollback må siste legacy 512-raders matrise og sekvens eksporteres til v1 separat mens hele v2-filen bevares, ikke last den eldre snapshot og mist senere tilstand.
