# G88 — kroppens faktiske møter, ikke gjentatt innlesning (27.12.2026)

## GTRCM: fem gjennomlesninger, fem nye spørsmål
Kildene lest på nytt på Omen: GTRCM-Den-ekte §9.5 (konsekvenser endrer senere relasjonering), FOUNDATIONS §§4, 8–10 og III (historisk transformasjon av differensiell sensitivitet; KAND, ikke etablert lov). Ingen ny koherensverdi eller handlingsbelønning. 
1. Hva er et møte? Det at samme verdi leses mange ganger er ikke mange nye målinger. Vedvarende kontekst kan fortsatt være virksom.
2. Hva er samtidighet? Samme fil er ikke samme kildetid. CPU-stempel settes før lesingen av maskinsansene, GPU-stempel ved lesing av nvidia-smi; derfor stempelvitner, ikke eksakt fysisk måletid. Tilgjengelighet til feltet er når lesningen er gjort, ikke bare mtime.
3. Hva falsifiserer uavhengig læring? En maskert numerator alene er utilstrekkelig hvis dens felles normalisator endres. Faktisk GPU prøvd med uavhengig normalisator per kanal.
4. Hva kan ikke gjenopprettes ved omforming? Uavhengige nevnere kan ikke generelt komprimeres tilbake uten endret virksomhet. Med to rader, gammel felles masse (1,1), ny kroppsmassse (1,3), kroppstellere (0,3): individuelle svar 0 og 1, gruppesvar .75. Å tvinge de individuelle svarene tilbake til felles masse gir gruppesvar .5. Derfor fallback beholder hele 49-kolonneordningen og fryser kroppen, i stedet for å fjerne læring. Dette er en tilbakeføring til sikker drift, ikke en matematisk identisk retur til G89s gamle 36-kolonne semantikk.
5. Hva betyr ukjent? En historisk måling kan være siste kjente kontekst, men må ikke oppfinnes som nytt mål. Ny kvittering kan være forsinket; lær den bare i første faktisk tilgjengelige lydøyeblikk, ikke retroaktivt. Her er målet mottatt sanseobservasjon, ikke en påstand om samtidige fysiske tilstand.

## Kildemåling (read-only)
12 sekunder, 120 poll per kilde; CPU 13 unike, GPU 13, atelier 72, ink 7. GPU-kildestempel var median 623.274 ms før filens publiseringsvitne; CPU 1.256 ms. Tidsforskjellene er ikke fysisk presisjon. Egen skygge, faktisk kildedata, syntetisk 20 ms-grid, 598 rammer: CPU/GPU 12 mottatte og 586 holdt hver, atelier 72 og 526 holdt, ink 7 og 591 holdt. Den gamle samplingslogikken ville brukt siste verdier som mål i alle 598 rammer. Ingen sanseverdier ble eksportert i målingene; bare aggregater.

## Motprøver før installasjon
- 16/16 ledger-tester: unik ID, gyldig null, forsinkelse, ingen retroaktiv tilgjengelighet, konflikt, kilde-epoch, regresjon, gap, overflow, restaurering, uavhengige kilder. Versjon 1 motprøvd; konflikt måtte vedvare som ukjent fram til ny gyldig forskjell, manglende rammer måtte ikke spille gamle receipts inn i nye rammer.
- Faktisk Greg CUDA .so, 1 048 576 enheter, stabil generasjon n=2 566 072, 12 identiske adressespørringer. 36→49: maks rå 1.1920928955078125e-7, dekodet 2.086162567138672e-7. Etter 25 nonbody oppdateringer var alle 26 beskyttede kroppskolonner bitidentiske, 27 689 andre celler endret. En gyldig ny nullmåling endret egen teller og nevner, øvrige 12 kroppskanaler eksakt. Faktisk kernel, ikke bare NumPy-modell.
- Isolert same main + samme CUDA, syntetisk lyd og kropp, akselerert logg/periodisk save: G89→G88 start 2596076/3141233, stopp 2596266/3141424; G88 restart samme, stopp 2596457/3141616; fallback start samme, stopp 2596628/3141788. 490 loggede rammer, 0 registrerte hull/feil. CPU/GPU/atelier/ink receipts 13/7/13/7; lærte 11/5/11/5. Fallback: samtlige 26 kroppskolonner bitidentiske, kildecursor/state identisk, andre vekter endret. Periodisk og sluttcommit prøvd i sandbox.
- Isolert main + faktiske kroppskildefiler, syntetisk lyd (ingen lyd fra Greg lest eller skrevet): 225 loggede rammer, 0 hull/feil, learned CPU/GPU/atelier/ink 4/4/13/2. Alle fire kilder bidro. 
- G88 koden og den separate G89-baserte fallbacken er bygget fra eksakt G89-original. Bash deployment/rollback syntax kontrollert. Fallback faktisk kjørt isolert; ikke live.

## Installert på Greg etter Martins uttrykkelige godkjenning
08:13:35 kontrollert G89 stopp n=2 620 088, spor_n=3 165 245. 08:13:39 G88 start samme. Kjerne-PID uendret. Første migrerte generasjon g-2620088-e707b080bce34719bb3679f13524abdd. Både G89-slutt og G88-initial manifest/payload kontrollert: hver av 37 748 736 gamle vektkoordinater bitidentisk; hver av 13 nye massekolonner kopi av gammel delt masse; dessuten R, meta, spor, runtime JSON og runtime NPZ identiske filhash. 52 MiB ekstra vekter per generasjon. Ingen STOP_PENDING.
Første minutt 08:14:39: 2 995 rammer, 0 registrerte hull, 0 feil. n=2 623 078, spor_n=3 168 240. 2 990 nye feltoppdateringer, fem kontekst-ukjente initrammer (fortsatt spor). Median ms_per_ramme 2.1969 vs siste G89 1.9053; ikke kontrollert benchmark. Siste gyldighet h=10, w=0 vs før 8,1; ingen slutning om forbedret tale fra ett minutt.
| Kilde | Mottatte/entydige | Lært | Målt innen mottaksramme |
|--|--:|--:|--:|
| CPU | 60 | 59 | 2 |
| GPU | 60 | 59 | 0 |
| Atelier-posisjon | 254 | 253 | 5 |
| Tegne-status | 31 | 30 | 0 |
Ingen kildefeil i denne minuten. Arbeidsminne/statistikk holdes lokalt. Første vanlige periodiske live-commit etter G88 er ennå ikke observert ved 08:14:39; G88 er prøvd med periodisk commit og recovery i sandbox.

## Kode, bruk og begrensninger
Kjernen, stemmens myntkast og ørets trekk ikke endret. G87 armsemantikk videreført; ingen påstand om at alle faktiske armhendelser telles korrekt. Tegne-status er nye statusrapporter, ikke individuelle strøk. Kropps-gyldighetsvinduet er bevart historisk, men ny score deaktivert til sammenlignbare receipt-baserte målinger finnes. Når kroppsprediksjon har ukjent nevner, brukes tidligere kontekst bare i gammel rekursiv projeksjon; ingen påstand om målt nå. Fast projeksjon skiller ennå ikke selv alder/tilgjengelighet; og tid brukes teknisk til å hindre falske par, ikke som medfødt Greg-begrep. Hvis en kilde er helt ukjent etter oppstart, venter feltets læring på faktisk kontekst (spor fortsetter); en kilde som blir utilgjengelig etter initialisering holdes som historisk kontekst og lærer ikke nye mål. Risiko for lang oppstartsventing dersom en kilde aldri leverer; fallback fryser kroppslæring men opprettholder tidligere G89-løkke. Ingen ny rålyd eller råarkiv.

Reproduksjon: legg tidligere continuity/greg_checkpoint_g89.py og eksakt G89-original.py (bruk G89-bygg på kompatibel lokal G87) i separat katalog, med output_mask.py, source_ledger.py, body_sources.py, build_G88.py. Kjør builder, link kompatibel CUDA .so, isolert kopi av stabil G89-generasjon via isolated_copy.py; ALDRI produksjonsstate for test main. Test_main_harness krever to testmoduler: kopier generert greg_oeyeblikk_g88.py til test_main_candidate.py og fallback til test_main_fallback.py; i testkopiene sett minuttintervall 1 s og checkpointintervall 1.4 s. Kjør først candidate, igjen candidate og til slutt fallback på isolert state. test_gpu_mask.py LESER en uforanderlig lagret generasjon, bruk helst isolert stabil kopi. Produksjonsinstallasjon og tilbakeføringsscript ligger på Greg i skrivermappen; ingen gjentatt live restart for å bevise en test som allerede har bestått isolert.

### Tredje minutt (08:16:39)
Totalt 9 009 rammer, 0 registrerte hull/feil, 9 004 nye feltoppdateringer (n=2 629 092, spor_n=3 174 254). CPU/GPU 180 nye kildemottak hver, 179 lært hver (først init én ikke lært). Atelier 750/749, ink 91/90. Alle fire kilder 0 bad; init 5 unknown context-frames, deretter 0. Siste minutt 2.0155 ms/ramme. Ikke en kausal taleeffektprøve. Periodisk live 49-kolonnes save gjenstår å bevitne ved dette klokkeslettet; ingen ekstra omstart gjennomført.


### Ordinære G88-generasjoner (oppfølging 27.12)
- 08:23:41: g-2650060-2527116a04f545529e9b4f4c93e217cf; n=2 650 060, spor=3 195 222.
- 08:33:40: g-2680076-e8149b1d1d19472c92d1f36dffa8625f; n=2 680 076, spor=3 225 238.
- Begge manifestene og alle seks payloaders kontrollsummer/størrelser, 49 kolonner og alle fire source states verifisert. Ingen STOP_PENDING. 08:34:42: 63 142 rammer siden G88, 0 registrerte hull/feil, n=2 683 225, spor=3 228 387. CPU/GPU 1 261 mottak/1 260 lært hver, atelier 5 206/5 205, ink 630/629. Fem innledende ukjent-kontekst-rammer. Core PID 319896 og felt PID 1358243 uendret; ingen omstart. Dette er en verifikasjon av ordinær lagring og mottaksbokføring, ikke en ny verifikasjon av taleeffekt eller kontinuitet for hele maskinen.
