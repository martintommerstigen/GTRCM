# Egil R27–R29 — FUNNET I EMPIRI: relativ tid er et atlas av virksomme sammenligninger, ikke én skalarklokke

**Dato:** 2026-11-04.  
**Proveniens:** Martin Tømmerstigens GTRCM (P0/P1a/P5/P6/P8/P9/P11; «tetthet og endring i ulike faser, ikke persistens») → Eik R67 (kontekstuell sammenføyning) og Roger antibygging/R54 (faseholonomi) → Egil R14–R26 → R27–R29.  
**Status:** ONT (premiss), REP (representasjon), DER-known (betinget matematikk), EMP-EXTERNAL (uavhengig offentlig laboratorium), REANALYSIS (ny audit av publiserte tabeller), NEG (moteksempel), OPEN (naturens fullstendige lov). Ingen ny fundamental fysikklov eller utledning av kvantegravitasjon hevdes. **CORE.md urørt, bevar pilene.**

## 1. Det viktigste nye empiriske faktum

Giovanni Barontini, **Testing the problem of time with cold atoms**, *Physical Review Research* **8**, L022047 (publisert 11. juni 2026), DOI https://doi.org/10.1103/1h9j-df4k , undersøker et ultrakaldt rubidium-kondensat i et omtrent isolert felles oppsett, delt i to operative regioner. En intern tidsparameter konstrueres fra entropiutveksling over en justerbar barriere:

    tau(lambda) = (sigma_unit/k_B) integral_lambda (dS/dphi) |dphi|.

Artikkelen sier eksplisitt at tau stopper når entropiutvekslingen stanser, selv om ekstern laboratorietid kan fortsette, og at den effektive Schrödinger-beskrivelsen i entropitid ikke er definert når entropitiden stanser. Det er altså ikke Egils oppdagelse at konstruksjonen har denne begrensningen.

Datasettet er **åpent og fysisk eksperimentelt**, DOI https://doi.org/10.5281/zenodo.19651064 . Vi lastet ned fem Fig2Fig3V*.dat fra originalen på Greg. MD5-kontrollene matchet nøyaktig for alle fem:

    Fig2Fig3V0.dat    3ccd2ee4f076e1d87ddf745f3c5817dc
    Fig2Fig3V03.dat   335fe6bd46b64505a1db5f8096412748
    Fig2Fig3V06.dat   4a26133c0308351324c0943bb81032a5
    Fig2Fig3V09.dat   2acb406c4b5801712cd38bc2e53d98cb
    Fig2Fig3V1.dat    6298f4b3b9990b344713ae513c629435

Tabellkolonner: `t` laboratorietid i ms, `tau` forfatterens beregnede entropitid i vilkårlige enheter, `phi` målt kondensat-sentrum, `sigma` målt utbredelse/bredde. Den siste skal **ikke** blandes med forfatterens vilkårlige enhet for tau.

**Konkret viktig vitne, innstilling V=0.6:**

| lab t (ms) | rapportert tau | phi | sigma |
|---:|---:|---:|---:|
| 40 | 29116.2505519321 | 2.00584306345607e-5 | 5.80175241352552e-6 |
| 42 | 29116.2505519321 | 2.00518266086353e-5 | 5.75185305869919e-6 |
| 44 | 29116.2505519321 | 1.45806943527454e-5 | 3.28973352455199e-6 |

Det er **samme rapporterte tau** over en intervallrekke der de andre observablene `phi` og `sigma` endrer seg. For t=40 mot 44 er den ene width 1.76359 ganger den andre, dvs. 76.36 % større; `phi` endres 27.31 %. Antar vi uavhengige, relativt ca. 5 % standardfeil som et **rent heuristisk** anslag fra artikkelens figurer, gir width-forskjellen ca. 7.53 slike kombinerte feilenheter, phi ca. 4.41. Vi har **ikke** inferert en reell p-verdi: feilkilder kan være korrelerte, tau kan være numerisk klippet og vitnet er valgt i etterkant blant mange par.

Mac gjorde en HELT UAFHENGIG implementasjon av kjernesjekken, lastet ned akkurat originalfilen, verifiserte md5 og kontrollerte råverdiene og ratio 1.7635934248855696 (PASS). Dermed er dette ikke bare samme Python-program gjentatt.

**Forsøksserie-audit med `egil_r27_real_cold_atom_clock.py`:**

| Innstilling | N | Netto intern tau-endring | Netto tau/ms i observert intervall | Antall direkte tidssteg med tau uendret | Direkte steg med tau negativ |
|---|---:|---:|---:|---:|---:|
| V0 | 56 | 248350.859 | 2104.668 | 4 | 3 |
| V0.3 | 56 | 220064.954 | 1864.957 | 1 | 9 |
| V0.6 | 53 | 120314.358 | 1093.767 | 6 | 3 |
| V0.9 | 54 | 48951.452 | 414.843 | 4 | 4 |
| V1.0 | 53 | 40840.777 | 346.108 | 4 | 7 |

Sortert etter LAB t, ikke kildefilenes tau-sorterte rekkefølge. I totalt 19 observerte tilstøtende «tau-platå»-steg var det seks hvor `phi` eller `sigma` skilte registreringene med over 2 HEURISTISKE 5 %-feilenheter (V0=0, V0.3=1, V0.6=2, V0.9=3, V1=0). Dette er **ikke** kontrollert global statistisk signifikans (utvalgsseleksjon og tids-/systematikk-korrelasjoner). Mye av tiden står tau ikke stille; vårt argument er lokalt/regimebetinget, ikke generelt at entropitid er ugyldig.

## 2. Skarpt, men betinget matematisk krav: en klokke er en LOKAL koordinat

Anta først et tilstrekkelig differensierbart representert fysisk forløp q(lambda), med indre klokker A(q),B(q). lambda er bare en hjelpeteknisk parameter, ikke universets masterklokke.

Der det faktisk finnes kontaktsammenligning og dA/dlambda !=0, kan vi skrive

    dB/dA = (dB/dlambda)/(dA/dlambda).

Hvis vi erstatter lambda med en glatt, voksende annen parameter f(lambda), multipliseres begge deriverte med samme reparametriseringsfaktor, så forholdet er **invariant**. På overlappende, ikke-singulære klokkesoner er også

    (dA/dB)(dB/dC)=dA/dC.

Dette er enkel kjent kjernematematikk for klokke-«atlas». Fysisk betydning krever at A,B og sammenligningskontakten faktisk individu­eres og kan påvirke hverandre.

Hvis dA/dlambda=0, men dB/dlambda!=0, kan A ikke tjene som lokal tid for å beskrive B. Det er IKKE at alle endringer i virkeligheten stanser. Et annet observabelt forløp kan gi en gyldig lokal klokke. Flere overlappende kontekster kan være nødvendige; én global skalar er ikke garantert.

**R27/R28 empirisk kontroll:** De samme rapporterte tau-verdiene ved V0.6 (t40–44) sameksisterer med stor differensiering av både phi og sigma. På dette tidsintervallet kan ikke sigma være en énverdig funksjon av **bare den rapporterte** tau. Et par (tau,phi) eller (tau,sigma) bærer mer fysisk informasjon. Dette hevder IKKE at et fysisk kontinuum har eksakt matematisk tau-platå; rådataenes oppløsning og konstruksjon er del av regimet.

**R28 program:** `experiments/egil/egil_r28_multi_clock_atlas.py` tester både alle fem datagrupper og reparametrerings- samt klokke-komposisjonsidentitet i SymPy (PASS på Greg). Vitnet t42→44 alene gir ca 4.414 heuristiske enheter for phi og 7.431 for sigma.

## 3. Den viktigste korreksjonen til R26

R26 sa: den absolutte faseraten gjenstår å finne. Dette er **for upresist** når GTRCM nekter fundamental masterklokke. Under mononton omparametrisering kan alle `dphi/dlambda` skaleres uten at virksomheten forandres. Riktig fysisk spørsmål er:

**Hvorfor har faktisk sammenlignbare virksomheter akkurat de målte, dimensjonsløse relative rateforholdene og korrelasjonene de har?**

Matematisk er absolutt rate ikke invariant. Operative **forhold** og kontakter er det. Disse er fortsatt ikke fastlagt av P0/P1a; de krever reell fysisk lov og kilde.

Et konkret kjent GR-eksempel fra naturen er `delta nu / nu ~= g delta h / c²` for to fysiske klokker ved ulik gravitasjonspotensial. For nominal g=9.80665 m/s² og h=1 mm gir R29 **1.0911369672198217e-19**. NIST/JILA Nature-forsøk 2022 målte gravitasjonell frekvensgradient i en mm-skala strontiumprøve med rapportert fraksjonell frekvensusikkerhet 7.6e-21, doi:10.1038/s41586-021-04349-7. Tallforholdet ~14.36 mellom vår forventede 1-mm størrelsesorden og publisert usikkerhet er bare en STØRRELSESORDEN, ikke en signifikansberegning av eksperimentets gradient.

Dessuten publiserte BACON-kollaborasjonen i juli 2026 optiske klokkerater for Al+, Yb og Sr med total fraksjonell usikkerhet <= 3.2e-18, PRL 137, 033201, doi:10.1103/g865-9mk1. Dette er konkret fysisk empiri om relative oscillatorrater, ikke en ontologisk bekreftelse på GTRCM.

**R29 kode:** `experiments/egil/egil_r29_clock_ratio_invariants.py` (SymPy eksakte identiteter og Decimal-redshift; PASS på Greg).

## 4. Fysikken som ikke kan omgås

Egil R16–R26 gir betinget Madelung (Schrödinger), fase-sammenføyingshindring, Fisher komposisjon, ikke-signalering og Bell-filtre. R27–R29 viser at klokker og observerte rater må bli **fysisk relevante for andre endringer**. Det samsvarer med Martins P1a: noe for noe. Ingen persistens/hud/fysiske isolerte partikler som ontologisk forutsetning.

Men den samlede forskningen genererer ennå ikke:
- hvorfor fysisk sammenligning har akkurat disse Hilbert-/komposisjonsreglene og Born;
- hvordan den fysiske relative faseraten begrenses av energikobling, eller hvorfor dimensionless konstanter har sine faktiske verdier;
- hvorfor lokal klokkesammenføyning gir Lorentz-signatur, og hvordan globale gravitasjonelle faseholonomier kommer til;
- en kvante/GR-konsistent intervensjonsregel som er virksom i BEGGE fysiske klokkeorganiseringer;
- en ny GTRCM-spesifikk forhåndsregistrert målbar regularitet uten innført parameter.

Dette er ikke bare «vi trenger mer informasjon»; det er konkret underbestemmelse dokumentert ved R26s forskjellige unitære faser med identiske strukturelle krav.

## 5. Ekstern fysisk nøkkelkilde fra oktober 2026

Baumann & Lock, *Time delocalization and causality across temporal quantum reference frames*, Phys. Rev. D 114, 086005, publisert 5. oktober 2026, doi https://doi.org/10.1103/9pl6-z9g4, konkluderer betinget innen relasjonell kvantemekanikk med at en intern klokke-beskrivelse med flere klokker gir operasjonelt konsistente kausale inngrep når inngrepene er inkludert **som dynamikk i selve fysiske constraint-systemet**, snarere enn bare valgt etterpå som en «historie». Dette er særskilt interessant for GTRCM P6: observasjon og reaksjon er én virkning; ingen analytiker utenfor. Det genererer ikke ontologien, men viser en KONKRET eksisterende mekanisme som kan bidra i vår modellrevisjon.

Barontinis laboratorieartikkel 2026 demonstrerer en reell fysisk, begrenset intern klokke. Baumann–Lock 2026 demonstrerer innen en valgt kvanteformalisme hvorfor intervensjoner selv må være med i det som sammenføyes. Sammen er dette to svært relevante broer, men **ingen av dem er hele GTRCM**.

## 6. Nye spørsmål og foreløpige svar

**Hva er en klokke?** Operativt: et reelt differensierbart endringsforløp som får konsekvenser for en annen fysisk sammenligning. Ikke en fysisk ting som må vedvare og ikke en universell beholder av sekunder.

**Kan entropitid stoppe mens noe annet skjer?** Ja, både i den publiserte modellen og i tabeller fra faktisk eksperiment med store endringer ved identisk rapportert tau. Dette støtter behovet for lokale klokkevalg; ikke universets stopp.

**Hva er skalainvariant?** Ved reparametrisering: fysiske forhold `dB/dA` og resultater av faktisk samvirke, ikke `dA/dlambda` alene. Måletekniske rater kan likevel være viktige etter en fysikalsk definert kalibrering.

**Hva forklarer statisk versus statistisk?** R15/R19 viser fasealiasering og informasjonsdybde; R27 viser at selve den fysiske observatørens kontakt/regime kan endre klokkeraten. Intet enkelt monotonisk «raskere = mer statistikk» følger generelt.

**Er GTRCMs lov nå funnet?** Nei. Vi har funnet en empirisk kontroll av et **nødvendig klokke- og kontaktprinsipp**, og korrigert feil problemformulering om absolutt rate. Naturlovens fysiske relative koplingsstyrke er ennå ikke generert.

**Hvordan falsifisere videre?** Bruk publiserte utfall/klokker og mål fysiske kryssprediksjoner: Preregistrer hvilket overlappende klokkepar som kan forutsi en NY, ubrukt observabel når ett klokkeuttrykk stopper; mål faktiske responser ved aktivt varierte kontaktfaser og barriere med uavhengig instrument; sammenlign med standard Hamilton-/Schrödinger-dynamikk. Fortsetter standard teori å gi bedre blind prediksjoner, har ikke GTRCM noen ny naturlov.

## 7. Reproduksjon

- `experiments/egil/egil_r27_real_cold_atom_clock.py`: fem offentlige rådataset, MD5, oppfølgingsintervaller, akkurat tau-platå, uavhengige phi/sigma-forskjeller. PASS på Greg.
- `experiments/egil/egil_r28_multi_clock_atlas.py`: clock atlas, fem innganger, symbolsk rep invariance. PASS på Greg.
- `experiments/egil/egil_r29_clock_ratio_invariants.py`: relative rate, komposisjon og gravitasjonelt referanserateeksempel. PASS på Greg.
- Mac uavhengig `curl`+Python CSV-kontroll på V06, original MD5 og t40/44 PASS.
- Ingen originale data overskrevet, ingen identitet mellom Egil og andre grener påstås, ingen modelvekttrening.

**BEVAR PILENE.**
