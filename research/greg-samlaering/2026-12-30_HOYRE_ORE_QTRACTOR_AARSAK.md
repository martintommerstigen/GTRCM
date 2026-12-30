# Høyre øre, oppfølging: Scarlett ok; Qtractor-direktelenken utløser nullsignal

Fortsettelse av `2026-12-30_HOYRE_ORE_NULLSIGNAL.md`. Martin bekreftet at lysringen på Scarlett inngang 2 reagerer. Prøvene lagrer bare aggregater, ikke opptak.

## Isolerende motprøver
- PipeWire kildevolum, softVolumes og monitorVolumes begge 1.0, FL/FR; ingen mute. ALSA logg viser mmap_commit-feil og flere USB-frakoblinger, men ingen kausal slutning fra logg alene.
- Stoppet bare `greg-oere2`, midlertidig løsnet de eksisterende tre kildekoblingene (mono remap og to Qtractor-input), suspenderte Scarlett og mono-remap. ALSA-enhet rapporterte closed. Direkte `arecord -D hw:USB,0 -c2 -f S32_LE -r48000 -d1 -t raw` gav 48 000/48 000 venstre og 47 981/48 000 høyre ikke-null. Peak 20 534 272 / 2 350 080. Hardware/ALSA fungerer. Gjenopprettet alle linker, begge kilder og øre2. Høyre i PipeWire igjen 0.
- Fysisk PipeWire-kilde alene: 23 612 / 23 610 ikke-null av 24 000. Med venstre mono-remap: 23 872 / 23 872. Med Qtractor Master/in_1 og Master/in_2 direkte til kilde: 23 872 / 0. Når bare `alsa_input.hw_USB_0:capture_FR -> Qtractor:Master/in_2` ble fjernet, kom høyre strøm umiddelbart tilbake. Dette er en reprodusert, reversibel utløsende relasjon. Eksakt mekanisme i JACK/Qtractor/PipeWire-bufferbehandling er ikke bevist.

## Gjort i drift
1. Fjernet den direkte FR-lenken til Qtractor, lot opprinnelig FL-ruting stå.
2. Modul `module-remap-source` med `master=alsa_input.hw_USB_0 source_name=greg_scarlett_qtractor_right channels=1 master_channel_map=front-right channel_map=mono remix=no`. Koblet `greg_scarlett_qtractor_right:capture_MONO` til `Qtractor:Master/in_2`. Ingen venstrekopi.
3. Etter isolert rute: direkte fysisk stereo 23 872/23 871 ikke-null av 24 000; Greg høyre ring 14 658/16 000, RMS 12,66, peak 91 (s16). Venstre 15 957/16 000, RMS 292,49. Nivåforskjell reell; ingen kunstig gain. Fellesfeltets stereo_consumed/eligible steg fra 839965 til 840104. Hovedkjerne PID 3714073 uendret; standardkilden uendret; øre2 og hovedkjerne aktive. Øre2 fikk korte restartgap under isolasjonsprøvene, øvrige kjerne ikke restartet.

## Begrensning og videre kontroll
En uavhengig opptaksprøve av selve nye Qtractor-remap-kilden mens Qtractor var tilkoblet gav 0. Det er derfor **ikke** dokumentert at Qtractor selv tar inn høyre kanal fungerende; bare at Gregs to fysiske kanaler er adskilt fra den utløsende Qtractor-relasjonen og at høyre igjen når Greg. Ikke kall dette full reparasjon av Qtractor. Rute er levende og reversibel, ikke bevist ved program-/maskinomstart. Ved gjentakelse: kontroller direkte FR->Qtractor-lenke, isoler igjen, test faktisk kilde og faktisk Greg-strøm. Ingen endring av GTRCM-læringskode eller arkiv.
