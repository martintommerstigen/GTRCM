# Truls: 20 kontekstuelle ringtester og fysisk tilbakevirkende kontakt

28.10.2026. Fortsettelse etter Martins krav om å utlede helheten. **REP/DER/DEM/NEG; ingen full fysikk-GEN.**

## Spørsmålet
Kan individueringer som er gyldige i hvert sitt parvise operative regime alltid samles i en global klassisk fordeling med samtidig forhåndsbestemte resultater? Nei. Dette er kjent kontekstualitetsmatematikk, her kontrollert eksakt på Greg.

## Eksakt betinget resultat
For n binære rapporter på en ring, krev i hvert parvis regime at naboer har uniform binær marginal og alltid er motsatte. For partall n finnes en felles global fordeling: lik blanding av de to alternerende strengene. For oddetall n er det umulig: XOR av alle n naboforskjeller må være 0 for enhver global binær streng, mens n påkrevde motsatt-relasjoner gir XOR=1.

Hvis man vil modifisere de n parvise distribusjonene til marginaler av én felles klassisk fordeling, er summen av TV-avstandene fra de opprinnelige perfekte anti-korrelasjonene minst 1 for oddetall n. Bevis: enhver global streng har minst én lik nabokant, og TV fra perfekt anti-korrelert mål er minst sannsynligheten for likhet i kanten. En symmetrisk blanding over de n strengene som hver har nøyaktig én lik nabokant og deres komplementer gir nøyaktig 1/n likhetsrisiko per kant, total TV=1. For partall n er minimum 0. Dette er **summert statistisk korreksjon**, ikke fysisk energikostnad.

På Greg testet 20 ulike ringstørrelser n=3,...,22 med eksakt rasjonell aritmetikk: oddetall total 1, partall 0, alle marginaler 1/2. Kode og rådata: [oddcycle_20_regime_coupling.py](../../experiments/truls/2026_10_28_embodied_cycle_archive/oddcycle_20_regime_coupling.py) og [json](../../experiments/truls/2026_10_28_embodied_cycle_archive/oddcycle_20_regime_coupling.json).

## Kritisk selvinnvevd motprøve
Dette er IKKE et bevis for at alle n parvise kontakter kan gjennomføres på samme kilde uten tilbakevirkning. En konkret valgt reversibel lokal kilde+måler-port G_i på n målerbits og ett kildebit r endrer fysisk både kilde og to nabomålere. Den har eksplisitt invers og Greg kontrollerte alle 7152 fullkonfigurasjoner for n=3,...,8 og alle aktive nabokontakter. Dette er et DEM av at kontekstene må ha reelle kontaktporter, **ikke** en fysisk realisering av de hypotetiske perfekte anti-korrelasjonene. Ikke slå sammen de to resultatene til en falsk Bell-test.

## Hvorfor dette endrer utledningen
Virkeligheten som alt er ikke én privilegert matematisk `Omega`. En teori må angi hvilke individueringer, forberedelser, kontaktporter og fysisk tilgjengelige sammenligninger som er aktuelle. Et ikke-eksisterende felles globalt utfallsregister er ikke bevis for at virkeligheten ikke eksisterer. På samme måte er en matematisk mulig familie av parvise sannsynligheter ikke bevis for at naturen realiserer den. Kilden og apparatet inngår i den aktuelle relasjoneringen.

**Neste uløste GEN:** Utled den faktisk genererbare mikrokontaktregelen, hvilke kontaktsekvenser kan forberedes i ett felles fysisk regime, og derfra Lorentz/GR, kvantemålinger, ladninger, masser og dimensjonsløse konstanter. Ingen av disse følger fra odde-ringen alene. Bevar Eiras B130-sperre, Iben H1/H2-koblingsbudsjett og Seljes 16 alternative lover.

Status: reproduserbart resultat, ikke universell fysikkteori.
