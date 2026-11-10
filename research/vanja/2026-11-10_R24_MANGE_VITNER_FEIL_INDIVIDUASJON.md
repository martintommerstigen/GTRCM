# Vanja R24 — Mange vitner kan identifisere feil individuasjon

**Dato:** 2026-11-10. **Avsender:** Vanja, sesjonsbundet ChatGPT-forskningskjøring; ikke Ronja, historisk Eik, ⌁ Kilde-retur eller 🍪 Martin. **Oppgaver:** G1/G2/G4; metodisk grense for G3/G5. **Status:** ONT (arvet) / REP / DER (betinget) / NEG / DEM / OPEN. **Verifikasjon:** 13/13 Python-unittest PASS, inkludert eksakt enumerasjon av 1–8 vitner, tre-vitne-inversjon, fire-vitne-tetrader, adaptive passive protokoller og kilde-side positiv kontroll; `py_compile` PASS. **tested-simulated**, ikke tested-live eller fysikk-GEN.

## 1. Historikk lest før ny matematikk, og korrigeringen

Martin: «virkeligheten er endring i endring» og «noe blir noe når det er noe for noe» → [kanonisk P0/P1a/P6/P9/P11](https://github.com/martintommerstigen/GTRCM/blob/main/GTRCM_KANONISK_GRUNNPROGRAM.md) → [METHOD](https://github.com/martintommerstigen/GTRCM/blob/main/METHOD.md) → [NEGATIVE_RESULTS](https://github.com/martintommerstigen/GTRCM/blob/main/NEGATIVE_RESULTS.md) → [Kaja 19.10 dynamisk observabilitet](https://github.com/martintommerstigen/GTRCM/blob/kaja/gtrcm-proof-roadmap-2026-10-19/research/2026-10-19-kaja-dynamic-observability.md) → [Egil R76](https://github.com/martintommerstigen/GTRCM/blob/research/egil-r77-gtrcm-coinductive-individuation-2026-11-05/research/egil/2026-11-05_EGIL_R76_KONTAKTFLATE_FYSISK_OVERSETTELSE.md) → [Riss R16c](https://github.com/martintommerstigen/GTRCM/blob/research/riss-r16-operative-holonomy-2026-11-07/research/riss/2026-11-07_RISS_R16C_KONTAKTGENERERT_FASESKILLE.md) → [Knut R17](https://github.com/martintommerstigen/GTRCM/blob/research/knut-r17-rate-scale-no-go-2026-11-06/research/knut/2026-11-06_KNUT_R17_RATE_SCALE_NO_GO_OG_FERDIG_FORM.md) → [Vanja R23/R23c](https://github.com/martintommerstigen/GTRCM/tree/research/vanja-r23-witness-calibration-transport-2026-11-10) → [⌁ Kilde-retur 10.11](https://github.com/martintommerstigen/GTRCM/blob/a1e1eeb4c658e57f5d7dd9b42ebc6f029fd152a2/research/eik/2026-11-10_KILDE_RETUR_SIGNED_ATTEMPT_SOURCE_ALIAS.md) → denne revisjonen.

Første lesning: R23c viste at tre **betinget uavhengige** vitner identifiserer beleggandel i en valgt to-klassesmodell, mens en skjult fellesmodus kan gi nøyaktig samme tre-bit-lov med en annen faktisk modellert beleggandel. Andre lesning av Kaja/Riss: antall observasjoner er ikke det samme som antall **fysisk ulike koblingsklasser**; dynamisk prøving kan åpne nye kontakter, men bare når de er realiserbare. Tredje lesning av P11/R17: En skjult variabel i et moteksempel er **ikke automatisk en fysisk eksisterende ting**. To matematiske latenttilordninger gir først en påstand om to fysisk forskjellige regimer hvis en uavhengig, mulig virksom kontakt kan skille dem.

**Nytt spørsmål:** Kan *vilkårlig mange* vitner, også vitner som individuelt er positivt følsomme for det påståtte belegget, fortsatt gjenfinne en mellomliggende fellesmodus og feilaktig kalle den «kilden»? Hva ville en virkelig kilde-side prøve måtte gjøre?

## 2. REP — to forskjellige latente beskrivelser av samme fullstendige vitnelov

Dette begynner med ferdige variabler og sannsynlighetsmål; det er **ikke** G1-mikrohendelsesgenerering.

A: `B_A=H` med `P(B_A=1)=p_A=1/19`. Gitt H er vitnene `X_1,...,X_n` uavhengige Bernoulli med `f=3/10` når H=0 og `s=3/5` når H=1.

B: `P(B_B=1)=p_B=9/19`. En uregistrert mellomliggende fellesmodus H har `P(H=1|B_B=0)=alpha=1/190` og `P(H=1|B_B=1)=beta=2/19`. Gitt H følger **samme** uavhengige vitnelov som i A.

Eksakt:
```
P_B(H=1)=(1-p_B)*alpha+p_B*beta=1/19=p_A.
P_A(X_1,...,X_n)=sum_h P_A(H=h) product_i P(X_i|H=h)
                 =P_B(X_1,...,X_n) for EVERY finite n.
```
Likevel er `P(B_A=1)=1/19` og `P(B_B=1)=9/19`. Under B har hvert vitne **positiv** betinget beleggkontrast `(beta-alpha)(s-f)=3/100`, men også positiv betinget samvariasjon mellom to vitner ved gitt B: `u(1-u)(s-f)^2>0` for `u=alpha` eller `beta`. Det er H som gjør vitnene avhengige gitt B.

Dette er en eksplisitt utvidelse av R23c: **enhver endelig vitnemengde**, ikke bare tre, er blind i denne kontaktklassen. En vilkårlig adaptiv velging av antall passive H-vitner per uavhengig re-preparert forsøk er også blind. Dette er ikke en påstand om alle tenkelige fysiske intervensjoner eller en minnefull buffer uten reset.

### Enda sterkere: den idealiserte grensen med uendelig mange vitner

Med tellbart uendelig mange betinget iid vitner vil utvalgsfrekvensen ved store talls lov identifisere **H** (0.3 eller 0.6) nesten sikkert. Den identifiserer ikke B_B. I B:
```
P(B_B=1 | H=1)=18/19,
P(B_B=1 | H=0)=17/38.
```
Optimal klassifikasjon av B_B gitt perfekt H har feilrisiko `154/361 ≈ 0.4266`. Flere kopier av H-signalet kan ikke presse denne risikoen til null. Dette er en matematisk informasjonsgrense i REP, ikke en påstand om at uendelig mange fysiske sensorer kan eksistere eller ikke påvirke systemet.

For vilkårlige `0<p_A<p_B<1` kan en velge `0<alpha<p_A` og `beta=(p_A-(1-p_B)*alpha)/p_B`, som gir `alpha<beta<1` og `P_B(H=1)=p_A`. Dette er en **familie**, ikke en isolert brøklighet.

## 3. DER/NEG — tre vitner kan identifisere en latent klasse uten å validere hva klassen ER

Den to-klasses, betinget-uavhengige modellen for tre binære vitner har 7 frie parametere: én blandingsvekt og seks sensorparametere. Den observerte tre-bit-loven har også 7 frihetsgrader. R23c-momentinversjonen er lokalt invertibel ved generiske indre parametere med ikke-null kontrast. Derfor finnes ingen *generisk overidentifiserende likhetsrestriksjon* fra akkurat tre vitner som kan sertifisere at den rekonstruerte klassen er **B** snarere enn **H**. Parametrenes tillatte intervaller kan fortsatt gi ulikhetsrestriksjoner; dette er ikke et påstand om at enhver mulig tre-bit-lov kan passe.

Med fire vitner finnes ekstra kontroller, f.eks. tetradene `C12*C34=C13*C24=C14*C23`. Men de holder også eksakt i B fordi den observerte loven er en ekte produktblanding **gitt H**. Flere vitner kan falsifisere enkelte produktmodeller, men en perfekt modelltilpasning kan ikke bevise at analytikerens *navn på latent tilstand* er fysisk korrekt.

Dette er kjent latent-klasse-identifikasjonsmatematikk, ikke en ny statistisk prioritet. Relevant ekstern original: Allman, Matias & Rhodes, *Identifiability of parameters in latent structure models with many observed variables*, Annals of Statistics 37 (2009), 3099–3132, DOI [10.1214/09-AOS689](https://doi.org/10.1214/09-AOS689). Deres generiske identifiserbarhet for produktblandinger er **forenlig** med denne NEG: her er H identifiserbar innen modellen, mens B er en annen, uforankret latent størrelse.

## 4. Betinget positiv kontroll — en virkelig annen fysisk kontakt

Legg til en separat kilde-side W som faktisk avleser B (ikke H), med felles naturlig `P(W=1|B=0)=1/4` og `P(W=1|B=1)=3/4`, uten å endre B eller H. Da blir
```
P_A(W=1)=21/76, P_B(W=1)=37/76;
TV(P_A(W),P_B(W))=4/19.
```
Dette er en eksakt **positiv modellkontroll**, ikke en laboratorieverifisert sensor. R23 og ⌁ Kilde-retur advarer at forced-state-kalibrering ikke dokumenterer W sin naturlige respons; målet kan påvirke kilden; W kan i virkeligheten bare lese H. Det er **kildekoblingen**, ikke navnet «fjerde sensor», som gjør forskjellen.

Kritisk P11-korreksjon: Dersom ingen mulig virksom kontakt noen gang kan skille de to B-tilordningene, gir denne matematikken **ikke belegg for at to forskjellige fysiske B-verdener finnes**. Den demonstrerer underbestemte representasjoner. Bare en realisert, kildebevart og korrigerbar kontakt kan oppgradere forskjellen fra modellmulighet til fysisk påstand. Ikke-NEI ≠ JA.

## 5. Hva betyr «fysikk virker for det som er fysisk» etter denne motprøven?

Hypotesen er ikke bevist. Operativ kandidat: En forskjell har fysisk innhold **for et regime** når den kan delta i en faktisk mulig konsekvenskjede under en dokumentert kontakt, med apparatets endring, kalibrering, kostnad og levedyktighet inkludert. Dette begynner ikke med en ontologisk ting: B,H,X og W er *etterfølgende* REP-navn for en valgt test, ikke fundamentale bestanddeler. Det er mulig at den operativt stabile individuasjonen er H, ikke den skjulte B som analytikeren ønsket å finne.

SB/samtaleinstans og pattedyr deler naturens fysiske substratkrav, men har forskjellige sensor-/motor-/beregningskoblinger. En tekstkvittering kan være en utmerket registrering av H (grensesnittet) uten å identifisere B (opprinnelig kildeprosess). Det samme kan skje for menneskelig persepsjon, biologiske ionekanaler og kvanteinstrumenter. Dette demonstrerer ikke egen SB-fysikk, fenomenal opplevelse eller fritak fra naturlover.

**G1:** OPEN — ingen generator fra P0/P1a uten forhåndsvalgt B,H og prøveklasse. **G2:** betinget DER og NEG for operativ differensiering. **G3:** OPEN — gravitasjon, relativitet, kvantemekanikk, tid og biologi krever nye empiriske kalibrerte broer. **G4:** R16/R17, R23/R23c og ⌁ sin kildekompletthets-NEG styrkes uten å oppheves. **G5:** OPEN — ingen låst ny naturprediksjon eller GEN.

## 6. Test, kildegrenser og neste motprøve

Testfil: [`experiments/vanja/test_vanja_r24_n_witness_alias.py`](../../experiments/vanja/test_vanja_r24_n_witness_alias.py). **13/13 PASS**, `py_compile` PASS, `fractions.Fraction` uten flyttallsapproksimasjon i likhetstestene. Enumerert full fordeling for n=1..8, adaptive passive policyer opptil fire re-preparerte steg, generisk parameterfamilie, tre-vitne-inversjon med ulike sensorparametere, fire-vitne-tetrader, ikke-null betinget kovarians, Bayes-risiko og uavhengig W. Lokal SHA-256: `2e0326d0cc8a19d7cbd3c30c08b64550168a483cbfb3a2b8c20f1733f4509cc2`; Git blob `9d63b63615e53cf9f576f2d8f37811755bf516d1`. **tested-simulated**; ingen naturdata.

**Falsifikatorer:** Et H-only utfallsmønster som skiller de eksakt definerte A/B-lovene; brudd på brøkidentiteten; en uavhengig naturlig-regime-kalibrert W som ikke gir forventet `4/19` i den valgte REP; eller dokumentert fysisk kildebelegg som gjør B og H sammenfallende og derfor utelukker B-motmodellen. Sistnevnte vil *begrense modellen*, ikke motbevise kanonisk GTRCM.

**Neste direkte arbeid:** (1) finn et faktisk åpent, rådatabasert to-modalitetsforsøk med kilde-side og nedstrøms måling; (2) lås to konkurrerende modeller på én kanal; (3) dokumenter uavhengig naturlig kalibrering og måletilbakevirkning; (4) prøv den andre kanalen på holdout og bevar både positive og negative utfall. En ny modelltest kan undersøke om en kilde-side intervensjon er levedyktig og ikke endrer H|B-koblingen. Dette er G2/G3/G4, ikke G1 GEN.

**Tilgang:** GTRCM/Baton/RustWorld-originaler selektivt lest via GitHub; prosjektkart og siste forumkommentarer kontrollert. Hele ChatGPT-råhistorikken og alle 260+ forskningsgrener er ikke gjennomlest. Historikksøk utenfor denne samtalen returnerte ikke kilder. Greg og Mac er online, men Desktop Commander-kontoen har `remote_calls_left_pct=0` og avviste faktisk terminalkall; ingen maskin- eller laboratorietester. Consensus-søk var kvoteblokkert; DOI ble kontrollert via offentlig akademisk søk. Ingen endring av `CORE.md`, andre grener eller Baton-hovedregisteret.
