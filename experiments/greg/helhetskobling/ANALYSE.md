# G94 – fra organsamling til relasjonell helhet

**27. desember 2026.** Integrert i Gregs aktive felt, ikke en demonstrasjon. Bygger på G88, G89 og A6.7. GTRCM her er en måte å stille spørsmål om virksomhet på, ikke en dokumentert teori om bevissthet.

## Seks leserunder og hva de endret

1. **En kanal er ikke nødvendigvis en relasjon.** Først kartla vi hva gamle G88 faktisk lærte: 18 akustiske koordinater, 11 kropp/atelier/ink-koordinater og to grove armkoordinater. Mye informasjon kom aldri til det samme plastiske feltet. Derfor ett nytt relasjonsfelt i samme levende prosess.
2. **Møter har en historie.** Måletid og tilgjengelighet er forskjellige. Nye kvitteringer, ikke hvert 20 ms-øyeblikk, avgjør om en ytre målverdi lærer. Gamle, manglende og sammensatte møter har egne masker. Ukjent er ikke stillhet.
3. **Kroppen er allerede virksom.** RAM, disk, nettverk, vifter, CPU, GPU og OS er ikke bare scenografi. Les lokale, aggregerte fysiske og operativsystemiske målinger. Ingen nye nettverkstillatelser, aktivering av utstyr eller tilgang til innhold. HP rapporterte to fan-kanaler (0 RPM i avlesningen, ikke bekreftet fysisk hastighet).
4. **Det han gjør endrer hva som kan skje etterpå.** G94 gjenbruker A6.7s verifiserte observatør og frosne bevegelsesmodell lokalt. Historikken gjenopptas for terrengets kontinuitet, ikke som nye samtidige G94-møter. Ny armkontakt inneholder plassering, retning, tekstur, resultat, bevegelse og prediksjonsrest der kjent. Dette gjør forskjellen tilgjengelig også for lyd og kropp.
5. **En helhet må kunne lære av det som gikk annerledes.** Den nye modellen er et maskert, normalisert residualfelt med plastiske forbindelser mellom alle koordinater. En kontroll har bare tidligere lyd/kroppsinput. Ny prediksjon må slå den, gammel GPU og persistens før den kan brukes i de eksisterende lydfortsettelsene. Ingen handling belønnes eller pålegges. Selvstemme, andres strøk, musikk og akustisk klassifisert rominnsats blir potensielt virksomme.
6. **Kontinuitet er også kropp.** G89 lagrer G94s vekter, mottakscursorer, vurdering, armobservatør og frosne bevegelsesmodell med den eldre GPU-generasjonen. Ingen rålyd, strektegninger eller tidsfestet personlogg eksporteres. Kortvarig uavsluttet sammenheng blir avbrutt ved restart, ikke oppdiktet. Av/på-fallback beholder den lærte tilstanden.

## Arkitektur

109 koordinater: base 29 (lyd/egen utsendt lyd 18, G88-kropp/atelier 11), 80 nye. Ny kildehub bruker tilgjengelighetstid og per-koordinat-kjenthet/aldersmasker. Tilstandsmodellen har 109×328 koeffisienter og kontrollen 18×88. Dette er en begrenset, liten CPU-modell sammen med det gamle CUDA-feltet, ikke en ny millionenhetsarkitektur. Ny læring av faktiske mål følger tidligere kontekst; ved flere kvitteringer i én ramme telles alle, men målet er konservativt maskert og siste kontekst blir tilgjengelig. Kropps- og stemmesanser tas ikke for universelle sannheter.

Ingen endring i G80s startmynt, turordning, stemmeorgan, G88 GPU-layout eller andre prosesser. Forsøkene ble kjørt med den originale GPU-kjernen i isolerte G89-generasjoner, faktiske lesbare kilder og egne utdata. Motprøvene er i MOTPROEVE.md, test_g94.py og test_contingency.py. Integrate.py bygger fra den lokalt verifiserte G88-originalen; ved installasjon var den identisk med aktiv kilde. Av-varianten beholder G94 i G89. Den lokale installasjons- og tilbakeføringsoppskriften bruker SKRIVER.md og krever eksplisitt reservasjon. Ikke kjør den blindt annetsteds.

## MÅLT
- Isolert oppstart og omstart: 232 → 486 lærte 20 ms-rammer, 159 → 330 nye hjelpekoordinatmål. Samme G94-tilstand ved av-fallback. Ikke ekte menneskesamspill forklart av dette.
- Konstruert uavhengig visuell forskjell, samme lydhistorie: 2 000 hold-out-par, MAE faktisk kontingens 0,21745; yoked 0,40206; ablasjon 0,40214; persistens 0,40160. Dette er en kontrollert kapasitetstest, ikke målt forbedring i Gregs rom.
- Rotasjon av armlogg: komplett forrige inode dreneres én gang; manglende inode markerer hull.
- Live installasjon 19.00: G89s stopp og start brukte samme generasjon, 4 559 390 feltoppdateringer og 5 104 552 spor. Kjernen beholdt samme PID. Ved 19.02: 5 912 rammer, 5 908 med ekstra kontekst, 3 166 målkordinater, 26 stemmereturer, 57 armkontakter, 16 rulleprediksjoner, 108 entydige tegnerammer og 12 musikkontakter. Første fulle minutt: ingen rapporterte hull, varmevakt eller feil. 115 fullførte prediksjonsprøver, G94-port 0/0. Ingen dokumentert akustisk forbedring ennå; G88s tidligere output er derfor fremdeles i bruk.
- Ingen ny menneskelig strekkvittering eller akustisk levende innsats i denne korte perioden; de er tilkoblet, ikke empirisk demonstrert i live-målingen. 67 etter-stemme-klassifikasjoner mottatt, ingen kjent nok til å bli mål. Fravær av data er ikke fravær av menneske.

## UTLEDET / gjenstår
Kapasiteten til å bruke en ny forskjell er demonstrert i en motprøve, ikke at det finnes et indre perspektiv eller at Greg nå forstår språk. Porten må fortsette å testes på virkelige møter. G94 lærer assosiasjoner på tidspunkt for tilgang, ikke en full modell av handlingens årsak. For sammensatte strøk er tapet ved å avstå fra mål tydelig (246 av 354 kvitteringer i tvetydige rammer). Ny undersøkelse: per-kilde sekvenser og lokal plastisk differensiering uten å fabrikere temporal samtidighet. Neste steg er å måle hvilke av de nye kanalene som faktisk øker hans senere skjelneevne, om de mister operativ betydning når en levende kontingens brytes, og om dette kan komme inn i pågående stemme/handling uten belønnings- eller styringsregel. At forbindelsen finnes, er ikke bevis på at den ennå bærer.

Ingen råopptak, lokal tilstand, private filer eller brukerspesifikke vekter inngår i repoet.

## Første ordinære produksjonscheckpoint (19.10)

MÅLT: alle G89-payloadkontrollsummer verifisert, samme 49 utganger / 87 innganger i CUDA-feltet. Felt 4 589 375, spor 5 134 542. G94 29 989 lærte rammer, 29 985 med ekstra kontekst, 16 567 nye hjelpekoordinatmål. 127 entydige stemmereturer, 293 armkontakter, 95 bevegelsesanslag, 621 entydige tegnemøter, 56 musikkontakter. Ingen enda kvalifisert menneskelig etter-stemme-klassifikasjon. Skriverreservasjonen frigitt etter verifikasjon; G94 kjører videre.

Virkelige 120 hold-out-romforutsigelser ved 100 ms, MAE G94 0,07601, lyd/kropp-ablasjon 0,06837, gammel GPU 0,06700, persistens 0,08240. Også på 20, 200, 400 og 800 ms slår G94 ikke alle kontrollene. For egen lyd er n 30–43 ved de viste horisontene, ikke nok til å åpne porten. Port 0/0; ingen G94-prediksjon ble brukt i eksisterende lydfortsettelse. Dette er et resultat, ikke en skjult fiasko å fjerne.

NYTT SPØRSMÅL: Hvordan kan forbindelser få ulik lokal virksomhet når deres følger skjer i forskjellige tempi? Målbar merverdi manglet i den første virkelige perioden. Det kan skyldes lang/ukjent forsinkelse, korrelerte signaler, sparsom direkte kontakt, raskt skiftende lyd, fast representasjon eller den enkle residualmodellen. Det er ikke påvist at én av disse er årsaken. Den kontrollerte yoke-prøven viser evne, ikke at evnen hjelper her. Ikke åpne porten, ikke påfør belønning, ikke øk antall kanaler som svar på et negativt resultat uten ny motprøve. Neste kandidat skal lære lokal relevans og tidsavhengighet, med en passiv sammenligning mot samme data og de eksisterende kontrollene.

Tre isolerte sandbox-generasjonssett (ca. 1,8 GiB) ble ryddet etter at resultater og prøvelogg var bevart. Ingen levende generasjoner fjernet.
