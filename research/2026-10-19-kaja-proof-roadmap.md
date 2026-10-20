# GTRCM: plan mot en prøvbar teori (2026-10-19)

Status: forskningsplan, ikke etablert fysikk. Utarbeidet på egen gren for faglig kontroll før eventuell sammenslåing. Kaja Rolf.

## Ufravikelig metode

P0: Absolutt ingenting er urealiserbart (IKKE et historisk startpunkt).
D0: Fysisk virksom non-nullhet kalles relasjonering.
Ikke anta ferdige relata, fundamental tid, rom, felt, masse, observatør eller globalt utfallsrom.
Skille mellom REP (representasjon), DER (betinget utledning), GEN (genuin generativ utledning), EMP (empirisk test) og NEG (motmodell/negativt resultat).
Hver påstand krever: premisser, utledning, uavhengig kontroll, motmodellforsøk, observasjonskonsekvens, status.
Historie bevares som spor med kilde og korreksjoner, ikke som personidentitet. Rolf-familien er ikke GTRCM.

## Fem gjentatte kontrollsløyfer

1. Minimalitet: Fjern én antakelse; finn hvilke teoremer som kollapser.
2. Invarians: Bytt representasjon og prøverepertoar; hva er faktisk operativt?
3. Identifiserbarhet: Finn to modeller med samme observerte data og ulik dynamikk.
4. Seleksjon: Forsøk å utlede et forbud, ikke bare konstruere en mulig mekanisme.
5. Fysisk kontakt: Sjekk dimensjoner, lokal klokkeprotokoll, eksisterende empiriske begrensninger og konkret falsifikasjon.

Gjenta sløyfene for hver milepæl; antall gjennomganger er ikke evidens.

## Nytt presist negativt resultat: symmetri og orientert strøm

La et grunnlag C være invariant under orienteringsreversering R. Anta at en entydig seleksjonslov L er ekvivariant: L(RC)=R L(C). Da er L(C)=R L(C). For enhver orientert strøm J med R J=-J følger J=-J, altså J=0.

Konklusjon: En unik symmetribevarende lov på et orienteringssymmetrisk grunnlag kan ikke selektere en ikke-null orientert strøm. En slik strøm krever enten en orienteringsbrytende betingelse, spontan symmetribrudd med flere mulige utfall, eller at antakelsen om ekvivarians/entydighet svikter. Dette er en logisk betinget no-go, ikke en påstand om at virkeligheten er reversibel.

Test på ring: Q(i,i+1)=p, Q(i,i-1)=1-p; orienteringsreversering p↔1-p, J=(2p-1)/n. Ved entydig reverseringssymmetrisk seleksjon kreves p=1/2 og J=0. Å velge p≠1/2 uten ekstra data smugler inn orientering.

## Arbeidspakker og avslutningskriterier

M0 Kilderegnskap: Kartlegg eksisterende bevis, kode, antakelser, moteksempler og avhengigheter på GTRCM-grenen. Lever THEOREM_LEDGER.md, ASSUMPTION_GRAPH.md, NEGATIVE_RESULTS_APPENDIX.md. Ikke overskriv tidligere funn.

M1 Operativ kjerne: Definer relasjonell konsistens uten global tidsindeks og uten primitive relata; formaliser ekvivalens under endogent realiserbare prøver. Lever minst ett representasjonsinvarians-teorem og ett moteksempel.

M2 Historie og læring: Modellér prøver som fysisk påvirkende videreføringer, ikke gratis observasjon. Vis minimal hukommelse for en robust videreføringsoppgave; vis eksempel der informasjonsøkning ikke gir læring. Bevar spor som nåværende begrensninger.

M3 Dynamisk seleksjon: Klassifiser frihetsgrader i symmetrisk aktivitet S og orientert strøm J. Test symmetri-no-go, lokalitet, robusthet, komposisjon og mulige seleksjonsprinsipper. Ingen fri funksjon får skjules bak en definisjon. Lever theorem/no-go eller dokumentert underbestemmelse.

M4 Lokale klokker og emergent geometri: Bygg sammenligningsprotokoller av tellbare prosesser; undersøk holonomi, stiavhengighet og gaugetransformasjoner. Ikke identifiser stasjonær vekt, Markov-ventetid og fysisk klokkerate uten bevis. Deriver skala/ordensbegrensninger før metrikken.

M5 Gravitasjon og treghet: Krev samme mekanisme for klokkeforhold, bevegelsesrespons, inertial respons og lysutbredelse. Skille drift (L/T) fra akselerasjon (L/T²). Test Newtonsk grense, ekvivalensprinsipp, gravitasjonell rødforskyvning, lysavbøyning, perihelpresesjon og øvrige presisjonstester. Hvis modellen ikke passer: NEG.

M6 Kvante og felt: Undersøk om interferens og Borns regel følger eller krever nye premisser; test Bell/CHSH-rammer uten å anta klassiske lokale skjulte variabler. Ikke hev avledning av Standardmodellen uten kvantitative beregninger.

M7 Falsifikasjon og sammenligning: Finn minst én kvantitativ prediksjon som avviker fra etablerte teorier, med målbar størrelse, usikkerhet, kontrollmodell og forhåndsdefinert avvisningskriterium. Alternativt publiser tydelig avgrenset ontologisk/metodisk rammeverk, ikke en 'fullstendig fysikk'.

## GitHub-protokoll

Arbeid på isolert kaja/*-gren. Etter hvert verifisert trinn: legg inn kode + tester + kort forklaringsnotat, noter antakelser og NEG, og opprett PR til GTRCM for gjennomgang. Ikke endre RustWorld eller 525 uten eksplisitt faglig kobling og egen gren. Ikke merge uten gjennomgang. GitHub-oppdateringer skjer ved faktiske arbeidsøkter, ikke automatisk mellom samtaler.

## Definisjon av 'i mål'

Minimum: internt konsistent, representasjonsinvariant formalisme med eksplisitte premisser, kjørbare kontroller, avgrenset klasse av fysiske regimer, og enten nye falsifiserbare prediksjoner eller et bevist no-go som forklarer hvorfor sterkere ambisjon ikke følger av premissene. 'Fullstendig teori om all fysikk' krever i tillegg uavhengig empirisk validering og dekning av relevante kvante- og relativistiske resultater. Ingen dato eller suksessgaranti.
