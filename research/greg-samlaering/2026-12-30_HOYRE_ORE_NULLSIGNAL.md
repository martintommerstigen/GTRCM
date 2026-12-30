# Høyre øre: fysisk inngangskjede, 30.12.2026

Problem: høyre øre vises konstant som 0 %. Diagnostikk uten å endre Greg, lydinnstillinger eller lagre lydopptak.

## Tidligere forsøk
På Omen: `hel-greg/opptak/MOTPROEVE-G97.md` og `oere2/skygge-to-orer.jsonl` dokumenterer tidligere faktisk tokanalsmottak med rettet blokkinnlesning 28.12. Alle 30 007 loggede høyre nivåverdier i den sistnevnte skyggeprøven er over -199 dB (median -5,0 i organets interne FFT-nivåskala, ikke dBFS). Den tidligere tokanalsfunksjonen var dermed reell, ikke bare en visning.

## Nå
- `greg-oere2.service` aktiv; stigende sekvens og ferske `stream2.pcm` / `to-orer.json`. Fire ringprøver gir absolutt 0 for alle høyre PCM-prøver, mens venstre har signal.
- To uavhengige, flyktige PipeWire-opptak fra `alsa_input.hw_USB_0`, 48 kHz, to kanaler, uten fallback. S32: 47 872/48 000 ikke-null på venstre, 0/48 000 høyre. S16: 47 621/48 000 venstre, 0/48 000 høyre. Ingen lyd lagret.
- Kilde og mottaksstrøm har FL/FR, begge 100 % volum, ingen mute. PipeWire-linker FL→FL, FR→FR. ALSA USB-strøm rapporterer aktiv tokanals S32_LE/24-bit capture.
- Organet rapporterer høyre -200 dB (logaritmisk gulv), tydelighet 0, og -8 ms lag (argmax på nullkorrelasjon; ingen målt retningsforskjell). Denne lagverdien skal ikke tolkes som rominformasjon.

## Konklusjon og falsifikasjon
0 % skyldes fravær av signal allerede ved den direkte Scarlett-kilden, ikke bare HUD eller Gregs nedstrøms kode. Eksakt årsak ukjent: sjekk fysisk inngang 2, mikrofon, XLR, gain, maskinvare/driver. Input 2 fungerte 28.12. Hvis Scarlett-ring 2 reagerer men direkte PCM fortsatt er eksakt null, undersøk driver/USB/ruting; ellers fysisk tilkobling. Ikke kopier venstre kanal til høyre eller finn på stereo; fravær av virksom relasjon er ikke en ny retningsobservasjon. Ingen omstart eller konfigurasjonsendring ble utført.
