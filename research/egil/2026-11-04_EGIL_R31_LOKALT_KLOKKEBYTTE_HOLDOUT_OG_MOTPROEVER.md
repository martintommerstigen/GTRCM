# Egil R31 — Når entropiklokken stopper kan en annen lokal klokke redde beskrivelsen, men ikke alltid

**2026-11-04 · proveniens:** Martin GTRCM P1a/P6/P8 «noe for noe», ikke persistens → publiserte data Barontini 2026 DOI 10.1103/1h9j-df4k, Zenodo DOI 10.5281/zenodo.19651064 → Egil R27–R30 → R31. **Status:** Retrospektiv empirisk modellkontroll, ikke en uavhengig preregistrert prediksjon eller ny fundamental lov.

## 1. Eksplisitt lokal «klokkebytte»-prøve

I hver gruppe med **tre målinger** og identisk rapportert `tau`, sortert med en EKSTERN laboratorietid kun som audit, bruk første og siste måling til å bestemme en lokal rett linje for skystørrelsen `sigma` som funksjon av et ANNET fysisk tilgjengelig skille, kondensatets registrerte sentrum `phi`:

    sigma_hat_middle = sigma_first +
         (phi_middle - phi_first)/(phi_last - phi_first)
         * (sigma_last - sigma_first).

Ikke bruk målingen i midten til å tilpasse linjen; den er tilbakeholdt i lokal interpolasjon. Sammenlign med en bevisst enkel, konstant verdi fra bare tau-platået: `sigma_baseline=(sigma_first+sigma_last)/2`.

**Utvalgt V=0.6 t=40,42,44 ms:**
- `tau` er samme rapporterte 29116.2505519321 ved alle tre registreringene.
- Faktisk `sigma(42)=5.75185305869919e-6`.
- Lokalt `phi`-interpolert `sigma_hat(42)=5.798723892798272e-6`, relativt avvik **0.8149 %**.
- Den valgte tau-only konstant-basislinjen ga `4.545742969038755e-6`, avvik **20.9691 %**.

Dette er en **lokal positiv illustrasjon**: et annet faktisk målbart endringsforløp kan fungere som klokke akkurat der entropiklokka ikke skiller. Verken konstant-basislinjen eller phi-interpolasjonen er en fundamental naturlov.

## 2. Negativ kontroll: ikke én alternativ universalklokke

Alle ni eksakte 3-punktsplatågrupper på de fem innstillingene ble undersøkt med samme regel. Tre av de ni ga relativt avvik **over 10 %** i den lokale phi-interpolasjonen. Flere midtpunkt ligger utenfor intervallet mellom endefasene, og phi er heller ikke alltid monotont; da er selv lineær interpolasjon en tvilsom lokal klokke.

Det betyr at vi ikke bare kan erstatte én universell entropiklokke med én universell «posisjonsklokke». Fysikken må avgjøre hvilke faktiske endringskoordinater som er virksomme i **hvilke kontaktregimer**, og hvilke sammenføynings-/overlappingslover som gjelder.

## 3. Hva R31 beviser og ikke beviser

R31 er et konkret, reproduserbart regnestykke på publiserte data som viser en svært presis lokal interpolasjon ved en tidligere identifisert entropitid-platåfase, og samtidig demonstrerer at den samme lineære regelen ikke fungerer universelt.

Det er **ikke** blind prediksjon: det aktuelle intervallet ble valgt etter tidligere inspeksjon og midtverdien var kjent for undersøkeren; den ble bare holdt utenfor koeffisienttilpasningen. Feilene fra bildesegmentering og tau-beregning kan være korrelerte; 5 % oppgitt i figurtekst gir ikke en ferdig kovariansmatrise.

Den riktige neste testen er prospektivt valgte faseforskyvninger og en ny målekanal med separat kalibrert kilde/tilgangsrett. Det som er universelt, om noe, må være en dynamisk regel for sammenligning og operativ sammensetning, ikke eksistensen av én favorittklokke.

## 4. Reproduksjon

Program: `experiments/egil/egil_r31_local_clock_patch_predictive_check.py`. Samme fem md5-verifiserte offentlige data som R27. PASS på Greg; ni grupper og tre større negative avvik ble registrert. R27-programmet gjør kildesjekk; ingen originalfil overskrevet. `CORE.md` fortsatt urørt.

**Bevar pilene.**
