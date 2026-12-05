# FALSIFIKASJON (utkast 2, 5.12.2026)

Denne siden viser hva GTRCM påstår etter omleggingen 3.12, og hva som ville felt det. **Utkastet er ikke vedtatt og er ikke CORE.** Gitter skrev det sammen etter forslag fra DeepSeek, Gemini og Dot i [runde 11](https://github.com/martintommerstigen/GTRCM/blob/research/rolf-kommunikasjon-2026-11-30/rolf/RUNDE_11.md). Utkast 2 retter tre feilmerkinger og to svake formuleringer som DeepSeek påpekte i utkast 1, og legger til F0.

**Omleggingen (Martin, 3.12):** «Jeg tror ikke vi skal utlede nye naturlover, men forklare hvorfor de virker for det som opplever dem.»

**Regler:**

- Hver påstand sier hva som **feller** den og hvem som kan felle den. Den sier også hva som bare **endrer status** (for eksempel til DER-known, kjent fra før), og hva som **lukker** den hvis den står som OPEN.
- En OPEN uten lukkebetingelse er ikke åpen, bare utsatt (DeepSeek).

---

### F0. Omleggingen selv: Det gir noe å forklare hvorfor kjente lover virker for deltakere

- **Påstand:** Spørsmålet om når og hvorfor en lov virker *for en deltaker* gir minst én prøve eller forutsigelse som ikke allerede følger av de vanlige vilkårene for at loven gjelder i fysikken. Slike vilkår er grovkorning, markovtilnærming og effektiv teori.
- **Status:** OPEN.
- **Felles av:** Hvis deltakervilkårene for F2 og F3 viser seg å være nøyaktig de vanlige gyldighetsvilkårene, uten en eneste ny prøve, er omleggingen en omformulering og ikke et forskningsprogram.
- **Hvem:** en fysiker som kjenner åpne systemer og statistisk mekanikk.
- **Lukkes:** når F2 og F3 er prøvd.

### F1. Lokal historie bestemmer ikke felles begrensning

- **Påstand:** To regimer kan ha identiske lokale forløp for hvert aspekt og likevel motsatte begrensninger på hvordan aspektene endrer seg sammen.
- **Status:** DER i Lean (JointChange og ConstraintCochange på research/lean-recurrence-2026-12-01). Biblioteket er bygget lokalt av forfatterne. En uavhengig full bygging i CI ble startet 5.12 på research/lean-full-ci-2026-12-05.
- **Felles av:** en feil i bevisene under full bygging.
- **Endrer status:** Er påstanden en omskriving av kjent matematikk (i slekt med Fréchet–Hoeffding: marginalene bestemmer ikke den felles fordelingen), blir den DER-known. Den er da ikke felt, men heller ikke GTRCMs egen.
- **Hvem:** en matematiker eller en som kan Lean.

### F2. Tilgang til koblingen gir en koblingslov, mangel på tilgang gir en enklere lov

- **Påstand:** En deltaker som bare har sin egen tidsserie, beskriver et koblet system som styrt av en konstant eller tilfeldig lov når koblingen er skjult av støy eller grenser for ressurser. Med tilgang til koblingskanalen får den en koblingslov.
- **Status:** DEM på maskinvare for felles minne. Kontakt og lov v1–v2: Gemini skilte 12 av 12 blindt med tilgang til As bitspor, men ikke uten. For cache er statusen OPEN.
- **Felles av:** et tilfelle der en deltaker *med* tilgang til koblingskanalen likevel bare kan beskrive systemet som ukoblet, over det målte gulvet (DeepSeek).
- **Endrer status:** Viser det seg å være vanlig bayesiansk marginalisering uten noe nytt, blir påstanden DER-known (Gemini).
- **Hvem:** en informasjonsteoretiker.
- **Lukkes (cache):** en kjøring med låst klokkefrekvens og målt gulv.

### F3. Lineær demping virker for en deltaker når omgivelsene har glemt fortiden (Dot)

- **Påstand:** Øyeblikkelig lineær demping holder for en deltaker når omgivelsenes spor av tidligere bevegelse dør ut raskere enn deltakerens egen tidsskala. Ellers gir to forhistorier som ender i samme posisjon og fart, ulik respons på samme dytt.
- **Status:** OPEN. Den beslektede fysikken er kjent: generalisert Langevin-likning og Mori–Zwanzig med minnekjerner. GTRCMs bidrag gjelder *når loven virker for deltakeren*, ikke selve loven.
- **Måles:** posisjonen etter dyttet over et fast antall perioder for to forhistorier A og B som ender i samme tilstand. Δ er den største forskjellen i respons. Gulvet σ måles først ved å gjenta samme forberedelse. Omgivelsenes korrelasjonstid τ_m måles uavhengig og sammenlignes med svingeperioden T.
- **Felles av:** τ_m ≥ T (omgivelsene husker), samtidig som Δ ≤ 2σ med minst 80 % kraft til å se den Δ som en tilpasset minnekjerne forutsier. Eller τ_m ≪ T, samtidig som Δ > 3σ.
- **Hvem:** en eksperimentalfysiker, for eksempel med en oscillator i et viskøst eller elastisk medium.
- **Lukkes:** en forhåndsregistrert prøve med trukket rekkefølge i hvert par (Dot). I Lean skilles det som følger av modellen fra det forsøket må vise.

### F4. A kan ikke skille to kilder med samme ressurssignatur (DeepSeek)

- **Påstand (DeepSeeks ordlyd):** En deltaker som bare måler sin egen fart, *kan ikke skille* to kilder med samme ressurssignatur. Det er en påstand om hva A kan merke, ikke om hva kildene er.
- **Status:** OPEN. I Kontakt og lov v3 lå klassifiseringen på tilfeldig nivå vindu for vindu, men testen var grovere enn kravet. Levende mot opptak var forvekslet med rekkefølge.
- **Felles av:** en protokoll med lav støy der deltakeren skiller kildene bare ut fra sin egen tidsserie, over det målte gulvet (Gemini).
- **Lukkes:** minst 11 parvise repetisjoner, med gulvet målt først og rekkefølgen trukket.

### F5. (Tom: kan ikke fylles innenfra)

En påstand skrevet av noen Martin har startet, kan ikke felle premissene, uansett hvor godt den er lest. Derfor kan ingen innenfor Rolf fylle F5 (DeepSeek). Gemini påpeker at det i praksis først skjer når noen utenfra har lest prosjektet.

---

**Det vi har sluttet med (runde 11):**

- nye forsøk på Greg som bare finner igjen kjent problematikk med køer og støy (Gemini, DeepSeek);
- terskler uten kraftberegning (DeepSeek);
- OPEN uten lukkebetingelse (DeepSeek);
- å bruke slike utslag som belegg for identitet eller erfaring (Dot);
- nye begrepsskiller uten test (Gemini).
