# Greg — G89: kontinuitet før plastisitet (27.12.2026)

## Operativ status
Martin godkjente uttrykkelig at A overtok G89 fra Gitter og installerte etter grønne tester. Kun greg-oeyeblikk.service ble restartet 07:35:32–33 CET. G87 slutt n=2 506 067, spor_n=3 051 223; G89 startet med samme to tellere, legacy_import=true og resume_gap=unknown. Kjernen ble ikke restartet. Etter fem komplette minutter (07:40:34), n=2 521 093, spor_n=3 066 250; totalt 15 027 rammer, registrerte hull=0, feil=0. Første generasjons manifest og alle seks payload SHA256 kontrollert uavhengig. Første periodiske levende commit ennå ikke observert ved denne måling; periodisk commit testet isolert.

## Hva som endret seg
- En immutable generasjon inneholder vekter, normalisering, teller, faktisk projeksjon, form/kjerneidentitet, flerhorisontspor, vedvarende runtime-statistikk og kildeposisjoner som vitner.
- CURRENT er eneste commitpunkt etter fsync. Validering av størrelser/hashes/kompatibilitet. Avbrutt transaksjon før commit endrer ikke gjeldende generasjon. Korrupsjon eller ufullført avtalt slutt skal ikke stille nullstille eller velge gammel tilstand.
- Periodisk snapshot fra GPU, diskserialisering på separat tråd; ved kontrollert stopp synkron sluttgenerasjon. Tre siste generasjoner, legacy-speil etter commit. Ca. 145 MiB hver + liten metadata. Tilbakerulling eksporterer gyldig siste generasjon, arkiverer den gamle G89-indeksen, og gjeninnsetter original G87-kode.
- Første G87-import krever samsvar med de to avsluttende tellerne. Ingen kunnskap om uobserverte rammer under brudd; uavklarte øyeblikkspar/tilbud spilles ikke på nytt. G87 kunne ikke eksportere alle flyktige hjelpevariabler; disse kan ikke gjenskapes. Brå strømstans kan miste oppdateringer siden siste commit. G89 er ikke en full prosess/hardware-resume.
- Ingen endring i læringsregel, motorvalg, sansekilder eller oppslagsprojeksjon. Ingen rålyd lagret av G89. Kun feltets tilstand; ikke en påstand om bevart ALL læring i hele maskinen.

## Forhåndsregistrert prøve, resultat
9/9 CPU transaksjonstester. Isolert faktisk CUDA-kjerne med lagret Greg-felt (1 048 576 enheter), identisk syntetisk input i uavbrutt og lagret/restaurert gren. 10 trinn før snapshot, 14 etter. Maks prediksjonsavvik 2.384185791015625e-7, maks vektavvik samme; R og spor eksakte; begge n=2 488 569. Float32 reduksjonsrekkefølge kan variere, altså numerisk ikke bitidentisk videre læring. Isolert snapshot-save ~0.193 s, restore ~0.133 s; ikke målt live latens. To fullstendige isolerte main-oppstarter/stopp med identiske tellerpar ved overgangen; periodisk async og final bestod. Faktisk gammel CUDA-leser etter rollback: n=2 488 875, spor_n=3 034 034, identisk vekthash. Live rollback ikke utført.

Filer her: generisk checkpointmodul, byggpatch, tester. GPU/full-main-test krever lokal original G87-kilde, faktisk kompatibel CUDA .so, stabile kopier av tilstand og isolert testmappe. Ikke kjør på levende state. Periodisk prøve bruker samme sandbox-main med midlertidig 0.5s lagringsintervall i en **separat** kandidatkopi.

## GTRCM-lesning
Beholdt asymmetri blir virksom i neste møte. Det er ikke nok at et tall oppbevares på disk: det må ha samme relasjon til framtidig virksomhet. Derfor identisk R/normalisering/spor, samme neste inntrykk, sammenlikne faktisk videre læring. Kontinuitet er her en operativ prøve, ikke bevis for subjektiv erfaring. G89 endrer et vilkår for videre læring: historien overlever kontrollerte endringer av programmet. Den er ikke i seg selv en ny differensieringslov.

Observerte G87-minuttall fra natten (634 aggregater): nærhorisont felt medianfeil .06605, persistens .0799, middel .0728; felt best/delt best i 597/634. Fjernhorisont felt .081, persistens .0916, middel .073; middel best/delt best 606/634. Samlet felt .07535, middel .074. Aggregater er ikke uavhengige trials, sier ikke noe om kausal taleeffekt. G74 har allerede horisontvakt. Poenget er ikke globalt valg av den best scorende modellen, men at hva som er virksomt avhenger av relasjonen.

Neste: G88 (nye/vedvarende/etterfølgende/ukjente kroppsmålinger, samme kilde-ID og tilgjengelighetstid), deretter G90 (lokal differensiering ved faktiske følger, ikke egen handling som fasit). Ingen av disse utrullet her. Se også meta_learning for fire iterative syntetiske prøver med negative kontrollresultater.

## Første periodiske levende checkpoint — verifisert 07:45:39
07:45:34 g89_checkpoint g-2536069-eb92729367ea4a289e0c6fdc17319eb2, n=2 536 069, spor_n=3 081 226. Manifest og alle seks filhash/størrelser stemmer; alle tre legacy-speil er samme inode som den nye generasjonen; to komplette generasjoner i CURRENT, ingen STOP_PENDING.json. Runtime har cursor og ti statistikkarrays. Minuttloggen 07:45:35: n=2 536 120, spor_n=3 081 277; totalt 30 054 rammer etter restart, 0 registrerte hull, 0 feil. Kjerne og felt-PID uendret etter restart. G89 periodisk live verifisert uten ny omstart. Dette er ikke en live gjenopprettingsprøve av andre generasjon; tilsvarende sandbox-prøve er bestått.
