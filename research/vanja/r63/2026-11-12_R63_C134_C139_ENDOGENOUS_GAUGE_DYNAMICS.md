# Vanja–Ronja R63 / C134–C139 — dynamisk selvobservasjon og fysisk tredje kontakt

**2026-11-12 · ONT-kontrakt / REP / DER-known / DEM / NEG / OPEN. Ikke GTRCM-GEN eller naturdata.** Stacked på R62; `CORE.md` urørt.

## Kildereturen og historisk forrang

- [P0–P11](https://github.com/martintommerstigen/GTRCM/blob/main/GTRCM_KANONISK_GRUNNPROGRAM.md), blob `4d8e511db61d50678c0d60746b4e9693470533fc`: P1a/P3/P6/P11 — koordinater, observatør og ferdige relata er ikke ontologiske primitiver.
- [NEGATIVE_RESULTS](https://github.com/martintommerstigen/GTRCM/blob/main/NEGATIVE_RESULTS.md), blob `8ea8d5896fa0bde165f78152dc21d83837719281`: kilde og treghet kan ikke identifiseres ved navn.
- [OPEN_PROBLEMS](https://github.com/martintommerstigen/GTRCM/blob/main/OPEN_PROBLEMS.md), blob `d421b64214bf9d99bffca4cec75695bcc32a9515`: P3/P6/P10/P12 åpne.
- [Kaja 19. oktober](https://github.com/martintommerstigen/GTRCM/blob/kaja/gtrcm-proof-roadmap-2026-10-19/research/2026-10-19-kaja-dynamic-observability.md), blob `98822c19f7a1383f8c4adbe8c279cbf71dad3daf`: dynamisk observabilitet kan utvide prøverommet; statisk blindhet er ikke universell.
- [Tuva 22. oktober](https://github.com/martintommerstigen/GTRCM/blob/tuva/clock-holonomy-response-2026-10-21/notes/2026-10-22_tuva_common_witness_cumulants.md), blob `dec3ff9b77575e5360bdb48df9b7f1e4074264fb`: samme-hendelsesproveniens og tredjeordensskjelning; fysisk uavhengighet følger ikke.
- [R48/C67](https://github.com/martintommerstigen/GTRCM/blob/research/vanja-r48-crossed-calibration-graph-2026-11-11/research/vanja/r48/2026-11-11_C67_CROSSED_CALIBRATION_GRAPH_GAUGE.md): krysskalibrering kan gi relative kontraster mens felles skjult modus består.
- [R61/C121–C126](https://github.com/martintommerstigen/GTRCM/blob/research/vanja-r61-relative-covariance-alias-2026-11-12/research/vanja/r61/2026-11-12_R61_C121_C126_RELATIVE_COVARIANCE_ALIAS.md): rene relative lineære prober ser `PΣP`.
- [R62/C127–C133](https://github.com/martintommerstigen/GTRCM/blob/research/vanja-r62-crossed-witness-same-shot-2026-11-12/research/vanja/r62/2026-11-12_R62_C127_C133_CROSSED_SAME_SHOT_WITNESS.md), blob `f0d7eca0b8dc97b50e6d7f591c8124cb46d05dd9`: to uavhengige referanser rekonstruerer `Σ` betinget; felles `H` gir identiske relative avlesninger.

**Delta:** R62 behandlet samtidige målinger. R63 undersøker *alle adaptive tidsforløp* under en symmetri og konstruerer en fullt fysisk tredje-kroppskontakt som bryter undersystemets blindretning. Standard symmetri/observabilitet; ikke nytt generelt matematisk teorem. Ingen komplette grenhistorier, Greg/Mac-originaler eller private samtaler attestert lest.

## C134 — adaptiv symmetri-no-go

La `X=(Z1,...,Zn,WA,WB)` være en valgt, allerede differensiert representasjon, og `Y=M X`, `M1=0` de relative registreringene. Dynamikk `X_(t+1)=F(X_t,u_t)`, med kontroll `u_t=π(Y_0,...,Y_t)`. Anta `F(X+h1,u)=F(X,u)+h1` for alle relevante tilstander, kontroller og h, og symmetrisk koblet eventuell støy.

**Betinget sats:** For `X'_0=X_0+H1`, hvor H er skjult og konstant gjennom hvert forløp, gjelder `Y'_t=Y_t` for alle t, også med vilkårlig adaptiv styring som bare bruker relativ historie. Induksjon: `M1=0` gir lik første registrering; samme historie gir samme kontroll; ekvivarians gir `X'_(t+1)=X_(t+1)+H1`; neste registrering er lik. Ingen sekvens av slike symmetribevarende inngrep avslører H. Dette motsier ikke Kajas dynamiske observabilitet: hennes dynamikk kan flytte en blindretning inn i det synlige prøverommet.

**Korreksjon til R62-tolkningen:** `Σ=Cov(Z)` er ikke invariant under tilfeldig felles H. For uavhengig, sentrert H: `Cov(Z+H1)=Σ+Var(H)11ᵀ`, mens alle relative avlesninger forblir identiske. R62s `Cov(A,B)=Σ` er matematisk riktig **under valgt fysisk referanseuavhengighet**; den gir ikke en absolutt, referansefri kovarians. Er H bare felles koordinattranslasjon av *hele* verden, er forskjellen gauge og ikke to fysisk forskjellige verdener. Er H en reell felles fysisk påvirkning *relativt til noe annet*, må denne kontakten inngå og kunne reagere.

## C135 — observabilitetskriteriet

For `X_(t+1)=A X_t+B u_t`, `Y_t=M X_t`, kan en initial blindretning v bare skjelnes med N registreringer dersom `M A^k v ≠ 0` for minst én `k<N` (med samme kjente kontrollforløp). Observabilitetsmatrisen er `O_N=[M;MA;...;MA^(N-1)]`. Hvis `A1=1`, er `MA^k1=0` for alle k; mer generelt er fellesmoden blind hvis `A^k1∈span(1)`. Kjent lineær systemteori, i direkte kontinuitet med Kaja.

## C136 — fysisk moteksempel med tredje kropp

Velg tre bevegelige kropper med posisjoner `x1,x2,a`, positive masser `m1,m2,ma` og gjensidige kontakter

`U = k1(x1-a)^2/2 + k2(x2-a)^2/2`.

Hele systemet er translasjonsinvariant under `(x1,x2,a)→(x1+h,x2+h,a+h)` og bevarer total impuls. Ankerkroppen er dynamisk, ikke en fiksert observatør: `ma a''=k1(x1-a)+k2(x2-a)`.

Mål først bare `q=x1-x2`. To prepareringer har `q(0)=0`, nullhastigheter og samme `a(0)=0`, men henholdsvis `x1=x2=0` og `x1=x2=H`. Den eksakte relative akselerasjonsforskjellen er

**`Δq''(0)=H(k2/m2-k1/m1)`.**

Ved `m1=m2=ma=1, k1=1, k2=4, H=2` er `Δq''(0)=6`. Et rasjonalt velocity-Verlet-steg `dt=1/10` gir `Δq(dt)=3/100` i den diskretiserte modellen. Den tredje kroppen gir *dynamisk skjelneevne*, ikke bare flere passive øyne. Men medforskyvning av også `a` er fremdeles helt usynlig.

## C137 — negative kontroller

- `k1/m1=k2/m2`: den første relative akselerasjonskontrasten forsvinner. Ved like masser/fjærer og symmetrisk start forblir `q=0`.
- Felles forskyvning av *alle tre* kropper endrer ikke relativt forløp. Ingen absolutt posisjon er målt.
- Ankerkroppen får rekyl; summen av kreftene er null og total impuls bevares.
- Uten separat kontroll kan endring i `k,m,a` eller initialhastigheter imitere H.
- Fjærpotensial, k, m, rom, klokke, preparering og observasjonsregel er **importert**, ikke generert fra P0–P11.

## C138–C139 — GTRCM-konsekvens

En fysisk observatør er en medvirkende kontakt, men det gjør ikke enhver forskjell tilgjengelig. *Hva som er fysisk for et regime* må knyttes til konsekvens under en spesifisert virksom, levedyktig kontakt; manglende skjelneevne er ikke bevis for ikke-eksistens. En virkelig forhåndslåst prøve måtte inkludere randomisert preparering, differensiell kontakt, lik-kontakt negativ kontroll, ankerrekyl, kontroll av global translasjon og systematisk usikkerhet. Dette tester den valgte kontaktmodellen, ikke P0 direkte.

**G3 åpent:** Ingen naturkonstant, Lorentzstruktur, kvantemekanikk eller gravitasjonslov er generert. Ingen naturmåling utført. **Reproduksjon:** `python3 experiments/vanja/r63/relative_dynamics_gauge.py` (13 eksakte standardbibliotektester lokalt PASS 2026-11-12); publisert CI må sjekkes separat.
