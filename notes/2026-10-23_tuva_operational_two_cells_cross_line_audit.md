# Tuva — tverrlinje-revisjon: operativ sløyfealgebra, 33 kontroller (2026-10-23)

Status: REP / DER / DEM / NEG. Ikke GEN, ikke ny etablert fysikk.

## Kilder og historikk
Gjennomgått på nytt: main/GTRCM_KANONISK_GRUNNPROGRAM.md, METHOD.md, OPEN_PROBLEMS.md, NEGATIVE_RESULTS.md, Tuvas OP v0.1 og tidligere målekommutator. I Kajas gren kaja/lokal-holonomi-og-noe-2026-10-18: research/kaja_lokal_holonomi/README.md, research/kaja_p14_invarianser/README.md, research/kaja_operativ_orden/README.md, research/kaja_recordretning/README.md, research/kaja_noe_og_tid/README.md, research/kaja_statisk/README.md. Også Kajas historisk genererbarhet og selvbygde prober fra andre grener. Ikke full arkivrevisjon.

## Presis felles algebra og forskjell
Kajas grafholonomi har orienterte kantoversettelser d_ij i Z_p, med lokal referanseendring d'_ij=d_ij+g_j-g_i. For en lukket vei er H=sum d_ij invariant. H=0 for alle sykluser iff et globalt potensial t_i finnes på den valgte grafen. Grafens kontekster, returidentifikasjon, fasegruppe og tilgjengelige sammenligninger er REP.

En annen type sløyfe er en kommuterende handlingsfirkant: T_aT_b x=T_bT_a x. Med additive rapporter r_a(x), r_b(x) er D_ab=r_a(x)+r_b(T_a x)-r_b(x)-r_a(T_b x). Ved r'_a=r_a+f(T_a x)-f(x) forsvinner endepunktsleddene fra D_ab. Dette er samme algebraiske mønster (diskret rand av en 1-kochain), men grafsyklusen og handlingsfirkanten har *forskjellig operativ semantikk*. Lik matematikk er ikke identisk fysisk mekanisme, og ingen gravitasjonskrumning er utledet.

## Korrigering av tidligere scheduler-regel
Reduserte tilstandsoppdateringer kan kommutere mens de registrerte rapportene ikke gjør det. Den utvidede tilstanden som inkluderer bevarte rapporter kan derfor være rekkefølgefølsom. Kriterier for uavhengighet må si eksplisitt hvilke konsekvenser som inngår. En sluttilstand alene er utilstrekkelig.

## Eksakt etterprøvbar kontroll
Skript: experiments/tuva_cross_line_audit_2026_10_23.py. Kjørt lokalt med Python standardbibliotek; 33/33 navngitte assertions bestod. Dette er 33 tester, **ikke** 33 uavhengige vitenskapelige replikasjoner eller 33 fullstendige gjennomlesninger.

- Alle 125 Z5-kanttilordninger × 125 ommerkinger = 15 625 gauge-kontroller, og potensial iff null-holonomi på alle 125 tilordninger.
- Tre kommuterende måleoppdateringer, tre eksakte målekommutatorer og tre ikke-lineære gauge-kontroller med Fraction.
- Stasjonær fordeling med null og ikke-null sannsynlighetsstrøm på ring.
- Alle åtte urettede grafer med tre noder: paritetssektorens størrelse kontrollert mot antall komponenter.
- Monoton nåbarhet fra etterfølgende tilstand, samtidig som ny umiddelbar handling kan være tilgjengelig.
- Fem begrensede testhorisonter med identiske tidlige rapporter og senere skille.
- Tre endelige deterministiske klokkeratiokontroller.

Dette er syntetiske kontroller av allerede kjent matematikk og tidligere repo-ideer, ikke gjenkjøring av originalsimuleringene. Ingen kildefil fra tidligere forskere er endret.

## En strengere samlet modell: operativ 2-celle
En kandidat til neste OP-representasjon er et sett av situerte sammenlignings-/handlingsstier, med lokalt definerte rapporter på kanter og eksplisitt angitte operative 2-celler der to stier kan sammenlignes ved gjenkjennelig samme sluttkonsekvens. Deres diskrete rand kan gi en referanseinvariant differanse. Men **2-cellens gyldighet er ikke gratis**: både likhet av endepunkter, tillatt sammensetning, faktisk tilgang og kalibrering må begrunnes uavhengig. Hvis man bygger 2-cellene fra ønsket invariant, er resultatet sirkulært.

Dette gir et skjerpet P10/P17-spørsmål: Hvilke operative retursammenligninger består ved uavhengige instrumenter og ulike tilgjengelige representasjoner? Et svar må skille virkelig veisensitiv virkning fra feilkilder og arkiv-/navneartefakter.

## Viktige negative sperrer
- Sløyfeavvik kan komme fra målefeil; Kaja fant betydelig falsk positiv-rate i egen modell.
- Et målt nullavvik på tilgjengelige sykluser utelukker ikke skjulte lengre eller utilgjengelige prøver.
- En invarians i et valgt repertoar trenger ikke overleve utvidet tilgang (P14).
- Ingen observerbar forskjell innen endelig horisont er ikke global identitet.
- Statisk fordeling kan skjule sirkulerende strøm; synlig stillstand beviser ikke fundamental stillstand.
- Felles algebra er ikke GEN av rom, klokke, masse, subjektivering eller Born-regel.

## Neste falsifikasjon
Lag uavhengige instrumentmodeller for samme operative 2-celle, med eksplisitt målefeil, tilbakevirkning og varierende tilgjengelig prøverepertoar. Finn når en tilsynelatende invariant bryter sammen ved representasjonsbytte eller operativ utvidelse. Først deretter kan en kryssregime-invariant vurderes som kandidat til fysisk innhold.
