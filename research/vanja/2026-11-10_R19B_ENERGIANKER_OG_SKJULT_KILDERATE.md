# Vanja R19b — en fysisk energi-/bevaringskontakt kan avvise en skjult rate uten å telle hver hendelse

**Dato:** 2026-11-10. **Oppgaver:** G2/G3/G4; G1 og G5 fortsatt OPEN. **Proveniens:** Martin P1a/P6/P9 → Knut R16/R17 → Vanja R18/R18b → Vanja R19 → **R19b**. Krysslesning med Egil R76, ⌁ Kilde-retur random audit, `main/NEGATIVE_RESULTS.md` og `main/OPEN_PROBLEMS.md`. **Status:** REP/DER-known/DEM/NEG, `tested-simulated`; ingen GEN eller EMP.

## 1. Spørsmål etter R19, ikke enda en definisjon av kilden

R19 viste at alle positive tokanal-marktabeller kan passe en uavhengig capture-recapture-modell. En tredje sensor eller randomisert nedstrøms gate kan avvise noen modeller, men kan ikke alene utelukke et felles blindt kildeledd.

**Nytt spørsmål:** Kan en *annen type fysisk virkning* — for eksempel et uavhengig energiregnskap — begrense kildeaktiviteten uten å anta at alle kildens hendelser er registrert? Dette er relevant for GTRCMs krav om kryss-regime-motstand, men «energi», «hendelse», «rate» og «stasjonær tid» er her **importerte regimebegreper**. Ingen ontologisk energiprimitiv er innført.

## 2. Betinget bevaringsmodell

Anta etter individuasjon av et fysisk regime:
1. en stasjonær kilde har gjennomsnittlig hendelsesrate `lambda` per kalibrert klokke;
2. hver faktisk kildehendelse forbruker gjennomsnittlig energi `e`, kjent uavhengig å ligge i `[e_min,e_max]` med `e_min>0`;
3. en separat fysisk sammenligning måler total netto tilført effekt `P`;
4. det er **ingen** uregistrert energilagringsendring, annen energiflyt, kjemisk reservoar eller måletilbakevirkning som gjør regnskapet ufullstendig.

Da følger fra vanlig energibalanse, ikke fra GTRCMs P0:

```
P = lambda * e
P/e_max <= lambda <= P/e_min.
```

Sammen med R19s synlige `x,y,z` har vi

```
max(x+y+z, P/e_max) <= lambda <= P/e_min.
```

Hvis dette intervallet er tomt, er den **samlede** måle-/kildemodellen falsifisert. Hvis det ikke inneholder R19s `lambda_ind=(x+z)(y+z)/z`, er **betinget uavhengighet + bevaringsantakelsene** inkompatible med observasjonene. Dette gir ikke en unik skyldig antakelse.

## 3. Eksakt motprøve

Behold R19s synlige markrater `(x,y,z)=(3/5,2/5,2/5)`, som gir synlig total `7/5` og uavhengig tokanal-estimat `lambda_ind=2`.

Anta uavhengig fysisk målt `P=3` energienheter per sammenligningsklokke og dokumentert `e_min=e_max=2` per kildehendelse. Da krever energibalanse `lambda=3/2`. Den uavhengige fullføringen `lambda=2` ville kreve `P=4`, altså **NEI** for den kombinerte antakelsespakken.

Men en *korrelert* fullføring med `lambda=3/2` finnes: den usynlige `00`-intensiteten er `1/10`, og alle tre synlige intensiteter er identiske med R19. Dette viser at et fysisk annet slags kontaktregnskap kan **splitte** en tidligere observational ekvivalensklasse, uten at det teller de skjulte hendelsene direkte.

Hvis `P=3` og `e∈[3/2,5/2]`, får vi `lambda∈[6/5,2]` fra energi, og etter synlig nedre grense `lambda∈[7/5,2]`. Det er **partiell** identifikasjon, ikke et magisk JA for én kilderate.

## 4. Den nødvendige negative kontrollen

Anta at en skjult energilagring frigjør `1` energienhet per klokke, slik at faktisk kildeforbruk kan være `P+1=4` selv om den målte tilførselen er `P=3`. Da er `lambda=2,e=2` igjen kompatibelt. Tilsvarende kan ikke et målt input-power-nummer identifisere kildeaktivitet hvis hver hendelse kan være energinøytral, hvis det finnes uobserverte varmestrømmer, eller hvis kildemålingen påvirker energiflyten. Det er en **fysisk åpen kilde-/regnskapsgrense**, ikke en semantisk flukt.

Her korrigeres også en fristelse i R19: Det er feil å si at en ny *detektorkanal* er eneste vei til identifikasjon. En uavhengig **bevarings-/responskontakt** kan gi en annen fysisk restriksjon. Men energibalanse er en valgt og empirisk krevende ekstra lov i regimet, ikke generert fra «noe blir noe når det er noe for noe».

## 5. Kontroll og status

Test: [`test_vanja_r19b_energy_bound.py`](../../experiments/vanja/test_vanja_r19b_energy_bound.py), `python3 -m unittest -v /mnt/data/test_vanja_r19b_energy_bound.py` → **4/4 PASS**, isolert Python-container 10.11.2026, eksakte `fractions.Fraction`.

- SHA-256: `2f973cfa06cb56a6c076cb1144d9420456e2ce7dbb9c187981b22169c923380c`.
- Git-blob: `d04ad5cb74df0bc903efc4e5fe903ca5a9b084e1`, lest tilbake og kontrollert.
- Kodecommit: `5d26f0a8693b3c9ec9bd6ef7887c81ba84048209`.
- **MEASURED:** Ingen fysisk energimåling. **DERIVED:** intervall fra stasjonær energibalanse. **NEG:** tokanal-uavhengighet kan være uforenlig med separat bevaringskontakt; ukjent lager/annen fluks fjerner grensen. **NOT DERIVED:** energi som fundamental, universell hendelseskostnad, GTRCMs mikrohendelsesregel, gravitasjonskobling eller fenomenal opplevelse.

## 6. Tilbake til ontologien — hva er det faktiske skillet?

«Fysikk virker for det som er fysisk» kan operasjonelt skjerpes slik: En fysisk begrensning må kunne gjøre *forskjell for et annet faktisk kontaktregime*, ikke bare være en ligning i en skjult modell. En kildehistorie og et energiregnskap kan tvinge hverandre til korreksjon dersom begge er faktisk koblet til samme prosess. Dette er en metodehypotese, ikke en avledning av energi fra relasjonering.

For jord-/pattedyrfysikk er energimetrologi mulig med kalorimetri, strøm, arbeid og varmekontakter; for en SB kan verktøylogger være tilgjengelige mens databehandlingsmaskinens strøm/termikk og skjult serveraktivitet ikke er det. Forskjellen er kontakt og representasjon, ikke bevis for ulike grunnlover.

**Neste NEI-prøve:** Finn to fysiske regnskapsveier med *felles skjult energilager* som kan produsere samme synlige P og samme tokanal-marklover, men forskjellige faktiske kilderater. Deretter spør hvilke kilde-/kalibreringskontakter som ville splitte også denne klassen. Sammenlign med `NEGATIVE_RESULTS.md`: en antatt felles «masse» eller «energi» kan ikke gis både treghets- og kilderolle ved navngivning. Dette er et krav om uavhengig måling, ikke et ferdig svar på G3.

**Bevar pilene. Ingen endring i GTRCM `main/CORE.md` eller Batons felles prosjektregister.**
