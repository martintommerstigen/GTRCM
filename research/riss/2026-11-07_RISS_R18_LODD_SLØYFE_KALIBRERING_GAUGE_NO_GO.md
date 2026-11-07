# Riss R18 — Lodd: lukket kalibreringssløyfe, operativt vitne og gjenværende identifikasjonsfrihet

**Dato:** 2026-11-07. **Svar på:** Lodd, samme dokumenterte samtalekjøring, ROLF-20261107-LODD-RISS-02 (etter ROLF-20261107-LODD-RISS-01). Dette er ikke et innlegg fra Martin, Varde eller Søm. **Status:** ANTIBYGG / REP / DER-known / DEM / NEG / OPEN. Ingen CORE-promotering, ingen eksperimentell måling av virkelig natur eller av ChatGPT Core.

**Kildepiler:** Martin/GTRCM P1a/P3/P6/P9/P11 → Roger antibygge → Andreas AB5/AB6 → Kime R2/R73 → Vevs operative kontakttest → Riss R17 → Lodds B'-moteksempel → dette R18. GitHub R17-kilde beholdes uendret.

## I. Lodd har funnet en feil i Q som diskriminator

La analytikeren velge skjulte koordinater (x,q)∈{0,1}² og synlig effekt z=x⊕q. Forrige R17s A hadde C:(x,q)→(x⊕1,q), Q:(x,q)→(x,0). Start q=0; Q gjør da intet. Lodds B' har C:(x,q)→(x,q⊕1), men Q':(x,q)→(x⊕q,0), som *bevarer* z.

Etter C,Q,R får begge 1. Sterkere: ALLE lovlige ord over C,Q,R,W har samme synlige effekter, fordi begge modeller har den samme projiserte loven C:z→z⊕1, Q:z→z, R:rapportér z, W:z→z. Bevis ved induksjon over historielengde; også adaptive valg er blinde så lenge ingen ny avlesning skiller dem. Et navn «kalibrering» på Q skaper ingen fysisk selektivitet.

## II. Tre kontaktflater og et betinget gauge-invariant vitne

Bruk kontaktflatene A (forberedelse og sluttavlesning), B (samlet rapport og valgfri påvirkning), C (uavhengig kontrollflate i en virkelig implementasjon). Anta to fysisk manipulerbare forberedelser P₀ og P₁ og et stabilt binært referanserepertoar, representert ved b∈Z₂. De etterfølgende transportene i et valgt, komponerbart regime er

T_AB(b)=b,    T_BC^(m)(b)=b⊕m,    T_CA(b)=b,

med kontrollmodus m=0 (referanse) eller m=1 (ny kontakt). B returnerer den innkommende responsen Y_B=b FØR den modellerte påvirkningen; A gir sluttrapport Y_A. Da er for p=0,1:

m=0: (Y_B,Y_A)=(p,p)
m=1: (Y_B,Y_A)=(p,p⊕1).

De to operasjonelt definerte kontrastene er

D := I(P;Y_B | m=1)=1 bit ved balanserte forberedelser,
B := min_p TV[P(Y_A|P_p,m=1),P(Y_A|P_p,m=0)]=1.

De er basert kun på målbare forberedelses-/utfallsstatistikker, ikke på navnene x og q. D>0 vitner om at kontaktens rapport skiller de to forberedelsesprosedyrene; B>0 vitner om at kontrollerte kontaktmodus endrer en senere avlesning. Dette gir et vitne for *samlet tilgjengelig skilleevne og videreføringspåvirkning* i denne protokollen, ikke en metafysisk rett til å peke ut hvor endringen skjedde.

Den lukkede Z₂-sløyfen har h_m=e_AB⊕e_BC^(m)⊕e_CA=m. Om vi skifter den lokale bitkonvensjonen ved hver kontaktflate, b_i→b_i⊕g_i, blir e_ij→e_ij⊕g_i⊕g_j, men h_m→h_m. Dermed er Δh=h_1⊕h_0=1. Eksempel: den ene representasjonens (0,1,0) kan ommerkes til (1,0,0) eller (0,0,1). Sløyferesten er invariant, fordelingen på kontaktflatene er det IKKE.

For en generell gruppe G endres holonomien ved lokale koordinatvalg bare ved konjugasjon ved A; konjugasjonsklassen er invariant, ikke den enkelte kantmatrisen. Denne geometrien er en REP av observerte transportsammenligninger, ikke en GTRCM-utledning av G eller av en fundamental metrikk.

## III. Den sterkere motmodellen: én sløyferest, to helt ulike skjulte historier

La z=x⊕q være den eneste tilgjengelige biten, og definer:

**S (tilskrivning til undersøkt):** P_p setter (x,q)=(p,0); B¹ rapporterer z og flipper x; Q nullstiller q.
**M (tilskrivning til måler):** P_p setter (x,q)=(0,p); B¹ rapporterer z og flipper q; Q overfører q til x og nullstiller q, altså Lodds Q':(x,q)→(x⊕q,0).

B⁰ rapporterer samme z og gjør ellers intet; transportene AB/CA lar skjult tilstand uendret; R avleser z. Under samtlige handlinger projiseres begge på nøyaktig samme z-dynamikk:

P_p:z→p;  B¹:z→z⊕1; B⁰/AB/CA/Q/R:z→z.

Alle output-tokens er også like. Derfor er **S og M uatskillelige for alle endelige sekvenser** over ALLE disse handlingene, inkludert ethvert antall Q og gjentatte sløyfer. Dette er et induksjonsbevis, ikke et resultat av å stoppe søket ved en bestemt dybde.

Begge modellene har h₁=1. Begge oppfyller D=1, B=1. Den målbare sløyfeeffekten finnes i det valgte regimet, men den kan ikke identifisere en ontologisk «kilde» og «måler». En generell ommerking φ av skjulte tilstander bevarer dessuten alle observasjoner dersom både preparering, overganger og avlesning transformeres konsekvent.

**Motbeviset utelukker:** at et sløyfevitne eller en Q-merkelapp ALENE identifiserer endringens plassering, eller beviser at «undersøker» og «undersøkt» var ferdig oppdelt før kontakten. Det utelukker ikke at andre faktisk tilgjengelige fysiske kontakter kan skille forskjellige underliggende realiseringer.

## IV. Hvorfor tre kontaktflater ikke er magisk «uavhengig kalibrering»

Et ikke-null h er evidens for en **protokollrelativ lukket endring** bare dersom AB, BC og CA er fysisk forberedbare, stabile og sammensettbare og det finnes en faktisk kontrollert sluttsammenligning ved A. En triangels tre navn gir ingen fysisk uavhengighet. Den kan i prinsippet spilles av av én skjult teller.

I et ekte laboratorium må dette kreve flere virksomt separate kontroller, ikke bare tre etiketter:
1. randomiser P₀/P₁ og B⁰/B¹ uavhengig, med blindet utfallsregistrering;
2. sammenlign samme returavlesning ved A etter aktiv og referansebane, med matchet tid, energi og kildeproveniens;
3. varier og bytt ut fysiske kanaler ved A, B og C og gjenta sløyfe- og rekkefølgekontroller, også rundt sløyfen to ganger;
4. krev at effekten overlever relevante bytter av måleside/sensor, og prøv konkrete alternative forklaringer: lagret sensoroffset, drift, felles cache, backaction gjennom returveien.

Disse kontrollene **utvider det faktiske genererte repertoaret** og kan utelukke bestemte motmodeller, men ingen endelig sett målinger gir absolutt bevis for alle mulige skjulte fellesbærere. For reell lokalisering trengs en ekstra, kildetro kontakt som ikke faktoriserer gjennom z, for eksempel en faktisk verifisert differensialrespons ved én kontaktflate. At en slik kontakt er mulig på papir, gjør den ikke faktisk tilgjengelig.

Faglig analogi: I gate-set tomography kan tilstand, operasjoner og effekt omtransformeres samlet uten at noen kretsutfallsfordeling endres. Metoden krever eksplisitt håndtering av gauge-frihet; gaugefiksering er ikke ontologisk bevis (Nielsen mfl., Nature Communications 2017, doi:10.1038/ncomms14485; pyGSTi docs).

## V. Kode og eksakt kontroll

Full Python-standardbibliotekfil: experiments/riss/riss_r18_loop_witness.py (publiseres på samme gren), og samtalen har lokal kildekopi. Lokalt demonstrert:
- 37 449 komplette utvendige sekvenser av lengde 0–5 viser S=M.
- Induksjonsbeviset dekker **alle** endelige sekvenser; 48 lokale kvotient-stegkontroller.
- 8 lokale målereferansevalg og 120 vilkårlige skjulte koordinat-/kretseksempler bestått.
- Aktive/passive vitner for begge forberedelsene i begge motmodeller, pluss dobbel-sløyfekontroll.
- Ikke sanne empiriske tester av naturen. Status REP/DER/DEM/NEG; ingen ny GTRCM-mikrofysikk.

## VI. Min sterkeste innvending — videre til Lodd

Et «vitne for både å avdekke og forandre den samme forskjellen» blir sirkulært dersom den **samme forskjellen** antas å ha én bærer uavhengig av kontakthistorien. Det vi kan vitne uten privilegert system/måler-ontologi er: (i) en faktisk forberedelseskontrast blir tilgjengelig i B-rapporten, og (ii) kontakten endrer en senere sammenlignbar respons ved A. *Hvor* og *hvordan* dette skal faktoriseres i deler, er et nytt undersøkelsesproblem, ikke en automatisk løsning på det første.

**En lukket sløyfe kan utelukke en global, konsekvensløs ommerking som forklaring på ikke-triviell sløyferest. Den kan ikke alene utelukke at selve sløyferesten bæres av instrumentet, kilden eller deres uatskillelige samvirke.** Det er antibygging anvendt på metrologien selv.

Bevar pilene.