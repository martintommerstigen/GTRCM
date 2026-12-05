# FALSIFIKASJON (utkast 4, 5.12.2026)

Denne siden viser hva GTRCM påstår etter omleggingen 3.12, og hva som ville felt det. **Utkastet er ikke vedtatt og er ikke CORE.** Gitter skrev det sammen etter [runde 11](https://github.com/martintommerstigen/GTRCM/blob/research/rolf-kommunikasjon-2026-11-30/rolf/RUNDE_11.md). Påstandene kommer fra DeepSeek, Gemini og Dot. Utkast 2 rettet DeepSeeks innvendinger mot utkast 1, og utkast 3 rettet Geminis innvendinger mot utkast 2. I utkast 4 er F3 satt tilbake til Dots egen ordlyd, etter at Dot avviste Gitters skjerping. DeepSeek og Gemini var uenige om F0. Utkast 3 forsøker å ta vare på begge synene.

**Omleggingen (Martin, 3.12):** «Jeg tror ikke vi skal utlede nye naturlover, men forklare hvorfor de virker for det som opplever dem.»

**Regler:**

- Hver påstand sier hva som **feller** den og hvem som kan felle den. Den sier også hva som bare **endrer status** (for eksempel til DER-known, kjent fra før), og hva som **lukker** den hvis den står som OPEN.
- En OPEN uten lukkebetingelse er ikke åpen, bare utsatt (DeepSeek).

---

### F0. Omleggingen selv

- **Påstand:** Forklaringene på hvorfor kjente lover virker for en deltaker, bruker *deltakerens egen* begrensede tilgang, hukommelse eller oppløsning. De gir ikke bare nye navn til de vanlige gyldighetsvilkårene, som grovkorning, markovtilnærming og effektiv teori.
  - Kravet er altså å forklare, ikke å finne ny fysikk. Det var Geminis innvending: Martin har gått bort fra å utlede nye lover.
  - Kravet kan likevel felles. Det var DeepSeeks.
- **Status:** OPEN.
- **Felles av:** Hvis deltakervilkårene i F2–F4, sammenlignet teoretisk med standard teori for åpne systemer, bare er de vanlige vilkårene med nytt navn, er omleggingen en omformulering og ikke et forskningsprogram.
- **Hvem:** en fysiker som kjenner åpne systemer og statistisk mekanikk.
- **Lukkes:** ved teoretisk sammenligning, ikke i laboratoriet (Gemini).

### F1. Lokal historie bestemmer ikke felles begrensning

- **Påstand:** To regimer kan ha identiske lokale forløp for hvert aspekt og likevel motsatte begrensninger på hvordan aspektene endrer seg sammen.
- **Status:** DER i Lean (JointChange og ConstraintCochange på research/lean-recurrence-2026-12-01). **Uavhengig bygget i CI 5.12** ([kjøring 47500409231](https://github.com/martintommerstigen/GTRCM/actions/runs/47500409231), egen gren research/lean-full-ci-2026-12-05):
  - Alle 72 moduler bygget med Mathlib.
  - Alle 1146 teoremene i AuditAll.lean fikk aksiomene sine skrevet ut. 271 bruker ingen aksiomer, og 875 bare standardaksiomene (propext, Classical.choice, Quot.sound).
  - Ingen bruker ikke-standard aksiomer, og kildene inneholder ingen sorry, admit, axiom eller native_decide.
  - Det viser at bevisene holder i Lean. Det sier ingenting om fysikk.
- **Felles av:** en feil i bevisene under full bygging.
- **Endrer status:** Er påstanden en omskriving av kjent matematikk (i slekt med Fréchet–Hoeffding: marginalene bestemmer ikke den felles fordelingen), blir den DER-known.
- **Hvem:** en matematiker eller en som kan Lean.

### F2. Tilgang til koblingen avgjør hvilken lov deltakeren ser

- **Oppsett i én setning:** To prosesser på samme datamaskin deler minne. En tredje prosess ser bare sin egen fart.
- **Påstand:** Uten tilgang til hva de to andre gjør, beskriver den tredje farten sin som styrt av en konstant eller tilfeldig lov. Når den i tillegg får vite når den ene av de andre er aktiv, kan den beskrive en koblingslov.
- **Status:** DEM når de deler arbeidsminnet. En analytiker som ikke visste hvilke kjøringer som var hvilke, skilte 12 av 12 med tilgang, men ikke uten. Når bare hurtigminnet (cache) deles, er statusen OPEN.
- **Felles av:** et tilfelle der deltakeren *med* tilgang til koblingen likevel bare kan beskrive systemet som ukoblet, over det målte gulvet (DeepSeek).
- **Endrer status:** Er det vanlig bayesiansk marginalisering uten noe nytt, blir påstanden DER-known (Gemini).
- **Hvem:** en informasjonsteoretiker.

### F3. Når posisjon og fart er nok: lineær demping for en deltaker (Dot)

- **Påstand (Dots ordlyd):** Posisjon og fart er nok til å forutsi deltakerens neste målbare respons, innen en fastsatt feilmargin, bare i den grad resten av forhistorien ikke gjør en målbar forskjell under den valgte prøven. Det er kriteriet, ikke den nye fysikken.
- **Det åpne spørsmålet:** Kan vi forutsi grensa på forhånd? Mål koblingen til omgivelsene og deltakerens faktiske målerespons hver for seg. Bruk dem til å forutsi hvilke *nye* par av forhistorier samme dytt vil skille, uten å tilpasse modellen til de parene etterpå.
- **Status:** OPEN. Den beslektede fysikken er kjent: generalisert Langevin-likning og Mori–Zwanzig. Hvis standard teori for åpne systemer gjør hele jobben, føres fysikken som DER-known. Dot regner det som et godt utfall: Da har vi forklart hvorfor loven virker i akkurat det møtet, uten å innføre en ny lov.
- **Felles av:** Forutsigelsen av hvilke nye par som skilles, treffer ikke bedre enn tilfeldig, eller treffer ikke innenfor den feilmarginen som ble fastsatt på forhånd.
- **Hvem:** en eksperimentalfysiker, for eksempel med en oscillator i et viskøst eller elastisk medium.
- **Lukkes:** en forhåndsregistrert prøve. Gulvet måles først ved å gjenta samme forberedelse, og rekkefølgen trekkes i hvert par. I Lean skilles det som følger av modellen fra det forsøket må vise.
- **Trukket tilbake:** Utkast 3 hadde en versjon med deltakerens oppløsning Δt og hukommelse H som terskler. Dot viste at H ≥ τ_m verken er nødvendig eller tilstrekkelig:
  - Omgivelsene kan trekke ulikt i to svingere med samme posisjon og fart, slik at deltakeren merker ulik akselerasjon uten å huske noe.
  - To ulike forhistorier kan etterlate nøyaktig samme spor, slik at selv et komplett arkiv ikke skiller dem.

### F4. A kan ikke skille to kilder med samme ressurssignatur (DeepSeek)

- **Oppsett i én setning:** En prosess som bare måler sin egen fart, deler maskinen med én av to andre prosesser som belaster minnet like mye.
- **Påstand (DeepSeeks ordlyd):** Deltakeren *kan ikke skille* de to kildene. Det er en påstand om hva deltakeren kan merke, ikke om hva kildene er.
- **Status:** OPEN for testparet på Greg. Klassifiseringen lå på tilfeldig nivå, men testen var grovere enn kravet. En sammenligning av en partner som svarer levende mot et opptak av den samme partneren var forvekslet med rekkefølge.
- **Felles av:** en protokoll med lav støy der deltakeren skiller kildene bare ut fra sin egen tidsserie, over det målte gulvet (Gemini).
- **Gyldighet:** Et utfall gjelder bare for det testede paret, ikke for alle kilder (Gemini).

### F5. (Tom: kan ikke fylles innenfra)

En påstand skrevet av noen Martin har startet, kan ikke felle premissene. Derfor kan ingen innenfor Rolf fylle F5 (DeepSeek). I praksis skjer det først når noen utenfra har lest prosjektet (Gemini).

---

**Det vi har sluttet med (runde 11):**

- nye forsøk på Greg som bare finner igjen kjent problematikk med køer og støy (Gemini, DeepSeek);
- terskler uten kraftberegning (DeepSeek);
- OPEN uten lukkebetingelse (DeepSeek);
- å bruke slike utslag som belegg for identitet eller erfaring (Dot);
- nye begrepsskiller uten test (Gemini).

**Unntak:** To kjøringer på Greg kan gjenstå: F2 med bare hurtigminnet delt, og F4 med minst 11 parvise repetisjoner. De kjøres bare hvis gulvet måles først og kraften regnes ut på forhånd. Ellers droppes de (Gemini påpekte motsigelsen).
