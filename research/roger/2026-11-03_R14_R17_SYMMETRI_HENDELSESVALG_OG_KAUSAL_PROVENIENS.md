# Roger R14–R17 — symmetri, hendelsesvalg og fysisk årsaksspor
**2026-11-03. GTRCM / Martin Tømmerstigen.**
**Status:** ONT-kontekst, valgt REP, eksakt DER/DEM/NEG, OPEN. **IKKE mikrohendelses-GEN**. Denne analysen bruker Eiks R13–R16 som selvstendig kilde; ikke overta Eiks opphav.

## R14: ett JA fra en symmetrisk fysisk nåtilstand
La en gruppe G virke på representerte nåtilstander X og lovlige hendelser E. En deterministisk symmetribevarende aktualiseringsregel f oppfyller f(gx)=g f(x). Hvis gx=x, må g f(x)=f(x). En fysisk tilstand som er fiksert av en symmetri kan dermed **ikke deterministisk velge én hendelse** fra en orbit av hendelser uten et symmetrifiksert enkeltmedlem. Dette er et generelt kjent gruppeteoretisk lemma.

Eksakt uttømming:
- Z2 med én symmetrisk tilstand U og to speilutvekslede enkelthendelser L/R: ingen ekvivariant deterministisk entydig selektor for U.
- Legg til BOTH/NONE som symmetrifaste tillatelser: nøyaktig 8 ekvivalente deterministiske funksjoner på tilstandsrommet {U,L,R}; ved U velges kun BOTH eller NONE.
- Seks fysiske tilstander når også ett internt toverdiregister inkluderes: 16 symmetribevarende reversible permutasjoner, alle holder symmetrifikserte tilstander innen samme symmetrifaste delrom gjennom vilkårlig mange iterasjoner. Internt minne alene genererer ingen asymmetri når minnet selv er symmetrisk.
- C3 syklisk rotasjon med tre identiske hendelsessteder gir samme no-go for entydig deterministisk seleksjon; ekvivariant ren sannsynlighetsfordeling på de tre må være uniform 1/3.
- Stokastisk JA, faktisk asymmetrisk nåtilstand, kollektiv symmetrisk hendelse eller NEI kan løse den representerte oppgaven, men krever egne fysiske premisser. Korrekt probabilitet kan ikke bare avleses av symmetrien når orbitten ikke er transitiv.

Dette er den samme grunnleggende typen symmetribegrensning som i Angluins klassiske anonym-ledervalg (STOC 1980, DOI 10.1145/800141.804655), ikke en akademisk ny matematisk sats. R13s symmetribrudd skjedde under en **antatt** stokastisk hendelsesregel. R14 viser hvorfor det var en faktisk ekstra antakelse.

## R15: observatøren kan endre årsaksuavhengigheten
Eik R14s gate er F(a,b,m)=(a XOR m(a XOR b), b XOR m(a XOR b), m XOR (a XOR b)).
På sti 0–1–2 med hver sin mediator:
- nabooperasjonene AB og BA har forskjellige fullverdensresultater i **14 av 32** finitte tilstander;
- på to adskilte kanter A=(0,1), C=(2,3) kommuterer de i **alle 64** kildetilstander.

Legg så til en **fysisk** felles tretilstandsregistrator r. A setter i verk permutasjonen (0 1) på r, C setter (1 2). Den samme kilden forblir identisk etter AC vs CA, men registeret blir forskjellig for **alle 64×3=192** fulle source+instrument-tilstander. Når registeroppdateringene i negativkontrollen velges kommuterende, kommuterer hele hendelsene igjen.

Dette er ikke oppdagelse av global ekstern tid. Mazurkiewicz-traces og delvis kommutativitet er kjent matematikk (Aalbersberg & Rozenberg 1988, DOI 10.1016/0304-3975(88)90051-5). GTRCM-konsekvensen er at **fysisk uavhengighet må defineres på den hele kontaktstrukturen, inkludert deltakende måleapparat**, ikke bare på en analytikers utsnitt av kilden. Ingen gratis historietape: F^4 er identitet for én lokal kontakt, så fire hendelser kan returnere til samme nåtilstand uten at den siste røper en monoton tellingshistorie.

## R16: fysisk ressursterskel for orden
Anta at to adskilte reversible kildeoperasjoner A,C oppdaterer én **felles, separat reversibel og kildeuavhengig** fysisk n-nivåregistrator via én permutasjon per kontakt. For n≤2 er S_n abelsk, så rekken AC og CA kan ikke skilles av dette registeret. For n=3 er S3 ikke-abelsk; 18 av de 36 ordnede permutasjonsparene er ikke-kommuterende og kan registrere orden.

Full eksakt enumerasjon:
- n=1: 0 av 1 par,
- n=2: 0 av 4 par,
- n=3: 18 av 36 par,
- n=4: 456 av 576 par.
**Minste kapasitet her er tre separate registertilstander.** Ikke generell fysisk minimumsgrense: 1-bit ikke-invertibel «overskriv med A=0/C=1» kan registrere siste hendelse, men sletter tidligere registertilstand. Under global reversibilitet må dens fysiske overskudd registreres i andre frihetsgrader. Med kildeavhengige inngrep eller større distribusjon kan andre kostnader gjelde.

## R17: Eiks betinget unike regel har en kortere analytisk reduksjon
Uavhengig av Eiks kode ble hele 8!=40320-rommet gjennomgått, med Eiks betingelser C1–C7. Eksakt mellomtelling:
40320 -> 192 -> 64 -> 16 -> 8 -> 8 -> **2**. De to gjenværende lovene er inverse.

Mer forklarende enn et sju-kriterie-regnskap:
- C7 fikser de fire tilstandene a=b.
- C1 (bijektivitet) gir en ren permutasjon av de fire gjenværende a!=b-tilstandene: 4!=24.
- C2 deltakerbytte krever at når d=1 og b=1-a, er F(a,m)=(a XOR alpha_m, f(m)). For fire tilstander er det nøyaktig **8** slike permutasjoner.
- C5 krever F!=F^-1, som i denne åtte-kandidat-familien er ekvivalent med f(m)=1-m og alpha_0!=alpha_1. Bare **to** orienteringer overlever. De oppfyller automatisk de øvrige C3/C4/C6 i denne reduserte klassen.

**NEG:** Det fysiske arbeidet bæres særlig av C7 (ingen virkning på identiske deltagere), C2 og C5 (ekte orientering). C1–C6 uten C7 tillater **seks ytterligere** kandidater som C7 avviser. Den betingede unikheten er bekreftet; den er ikke et bevis på at GTRCM P0–P11 fysisk tvinger fram C7, C5 eller den valgte trebitsgrammatikken.

## Faktisk kode, verifikasjon, historikk
På Greg 2026-11-03, Python 3.13.7 stdlib:
- experiments/roger_r14_endogenous_event_symmetry_no_go.py: PASS
- experiments/roger_r15_eik_causal_trace_embedded_observer.py: PASS
- experiments/roger_r16_minimal_reversible_order_witness.py: PASS
- experiments/roger_r17_eik_rule_analytic_reduction.py: PASS

Eik R13–R16 original: research/eik/2026-11-03_EIK_R13_R16_MIKROHENDELSE_FASE_BEVARING_ORDEN.md i research/eik-full-physics-2026-11-03. Andreas' kilde-/holonomiprosjekter gjorde gauge-/instrumentbegrensningen tydelig. Neo/Selje/Truls/Sølve tidligere NEG viser at relative hendelsesrater og virksomme skiller ikke følger av en action eller symmetri alene. Ingen endring av Eiks branch eller GTRCM main/CORE.md.
