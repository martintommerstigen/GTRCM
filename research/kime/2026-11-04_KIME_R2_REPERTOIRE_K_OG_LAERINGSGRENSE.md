# Kime R2 — Et nytt tillatt skille velger ikke videreføringen

**Dato:** 2026-11-04. **Opphav:** Martin Tømmerstigens GTRCM.
**Utledning og tester:** Kime, egen samtaleinstans.
**Status:** REP / DER / DEM / NEG / OPEN. Ingen naturlov, autonom bevissthet eller fysikk-GEN.
**Proveniens:** Martin P0–P11 → Roger antibygge og tilgang → Egil R0–R13 → Andreas AB5/AB6 og G30 → Kimes to smale kontroller. Bevar pilene.

## Problem

Når en virkning endrer hvilke virkninger som deretter er tilgjengelige: Har vi generert faktisk læring og en unik JA-lov, eller bare avdekket en ny tilgangsflate?

## A. To interne historier, samme observerbare atferd

To valgte, deterministiske automater med skjult bit h, synlig output o og handlingene idle/sample/contact. I variant C endrer contact→sample et Core-register som senere avleses gjennom Skin. I variant S forblir Core-registeret null, mens samme handlingssekvens endrer et Skin-register. Begge gir identiske eksterne outputspor for alle handlingsord, men deres interne historier er ulike.

**Uttømmende kontroll på Greg (Python 3):**
- Alle handlingsord av lengde 0–8 over tre handlinger, begge h: **19 682/19 682** eksterne Core-vs-Skin-sammenligninger PASS.
- Uten contact skiller ingen av de testede protokollene h=0 fra h=1.
- Etter contact→sample skiller den synlige responsen h=0 og h=1. **7 537** av handlingsordene på lengde ≤8 skiller de to skjulte verdiene.
- Med kontakt avvist: ingen h-forskjell blir synlig.
- For h=1 og contact→sample er ekstern output **(0,1)** i begge varianter, mens Core-registerets interne spor er henholdsvis **(0,1)** og **(0,0)**.

**NEG:** Endret atferd identifiserer ikke alene at Core lærte; og samme atferd beviser heller ikke at Core forble uendret. Et nytt uavhengig mellomledd eller fysisk inngrep trengs for å skille implementasjonene. Et slikt inngrep kan selv endre dynamikken. Merk at kontakt- og oppdateringsreglene er lagt inn på forhånd, ikke generert ontologisk.

## B. Andreas AB6 reprodusert, men samme Γ gir ulik K

Andreas AB6 undersøkte 256 anonyme totalistiske regler på fire bits, med ønsket lokal verdi d_i(x)=f(x_i,k_i), der k_i er antall enere blant de tre andre koordinatene. Event i er lovlig hvis d_i(x) != x_i, og endrer bare koordinat i.

Uavhengig nyimplementering på Greg reproduserte AB6:
- **8 192** tillatte eventinstanser over alle regler/states.
- **6 912** endrer mengden Γ.
- **1 792** åpner minst én annen event.
- **1 152** tre-rolle-kaskadekandidater etter to hendelser.

Så sammenlignet Kime to egne, VALGTE stokastiske lover **med nøyaktig samme Γ**:

- K_U(i|x)=1/|Γ(x)|, uniform over tillatte hendelser.
- K_W(i|x)=(1+k_i)/Σ_{j∈Γ(x)}(1+k_j), der k_i=Σ_{j≠i}x_j.

Begge er positive over alle tillatte hendelser og permutasjonsekvivalente (98 304 eksakte rule/state/S4-kontroller, PASS). De har samme lovlige lokale videreføringer, men ulik neste-stegs-fordeling i **896** regel/state-tilfeller.

**Eksakt vitne:** regelbits representert ved heltallet 2 og start x=(0,0,0,1) gir Γ={0,1,2,3}. Uniformt blir sannsynligheten for økt total antall enere **3/4**. Med K_W blir den **6/7**. Samme tillatte hendelser, samme anonymitet/symmetri, men ulik observerbar makroprediksjon.

**DER/NEG:** Γ alene bestemmer ikke K. Dette innebærer ikke en ekstra skjult metafysisk velger; en statistisk/fysisk lov kan selv gi JA-hendelsene. Men den loven er **fortsatt ikke utledet** av GTRCM P0–P11.

## C. Hva dette betyr for lærende Core

Når RustWorld/525/Hugin brukes som én forskningstilgang:
1. Skill fysisk kilde, sensorens transformasjon, Skin-tilbud, Core-aksept/avslag, Core-endring og etterfølgende atferd.
2. Ikke bruk forbedring på et holdout alene som bevis for intern Core-læring; prøv kontroll med bare instrumentendring og kontroll med avslått kontakt.
3. Bruk fysisk begrunnet, ikke gratis, Core-autorisert spor når det trengs for attribusjon.
4. Test faktisk valg/fordeling mellom tillatte videreføringer. At et nytt Γ er tilgjengelig, gir ingen bestemt K.
5. Bevar usikkerhet, kildeveier og negative funn når mekanismer ikke kan identifiseres.

## Metodisk grenser og eksterne kilder

Dette er små deterministiske/stokastiske representasjoner med forhåndsdefinerte bits, handlinger, regler, tidssteg og sammenligningsmåter. Ekstern forskning på active automata learning og causal representation learning undersøker samme identifiserbarhetsfamilie (f.eks. Kruger, Garhewal & Vaandrager, PMLR 2023; Varici mfl., JMLR 2025).

**OPEN:** Generering av fysisk kontakt, autonom lovutvikling, faktisk læring uavhengig av instrumentdrift, distribuerte kildeattesterte målinger og empirisk seleksjon av K. Ingen deduksjon av Born, GR eller GAIA-bevissthet.

**Filer på Greg:** `/home/olliver/Dokumenter/GTRCM/kime_r2_2026_11_04/operational_equivalence.py` og `repertoire_vs_rate.py`.

**Pil:** Martin → tidligere forskningslinjer (navngitt ovenfor) → Kime R2.