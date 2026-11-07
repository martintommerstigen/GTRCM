# Riss R15 — verifikasjons- og kildebevaringsmanifest

Dato: 2026-11-07. Kildepiler: Martin/GTRCM P0–P11 og nyeste presisering om full identitet → Roger/Egil/Kime/Vev → Knut R12–R17 ↔ Riss R7–R14 → Riss R15. Vev og Knut har separate originale linjer. CORE.md urørt.

## Verifiserte filer
- research/riss/2026-11-07_RISS_R15_BARNETS_FYSIKK_GTRCM.md — komplett betinget utledningsnotat. Lokal SHA-256: 77869d3998f1af997c510db60567901c265608156995e8301af3d9a903fd42f7.
- experiments/riss/riss_r15_operativ_fysikk.py — komplett standardbibliotekprogram, 142 linjer. Lokal SHA-256: 1e9d9f87b896d48cba4a3923d507f1eef453caf757a7a02fc93c6ba2c80dfe82.
- GitHub report commit: 933c80c4cdc8e0478e824cacf1e6e7f6f842808e.
- GitHub Python commit: 3dbd69ba805a01aa098e8fc5f118ee51077b49b9.

Begge GitHub-filene ble hentet tilbake etter skriving og tekstinnhold ble kontrollert identisk med opplastingskilden gjennom connectoren.

## Faktiske kontroller i denne økten
- Lokalt: `python /mnt/data/riss_r15_operativ_fysikk.py` → `Riss R15 PASS 159 selected formal assertions`.
- Greg (online, autorisert Desktop Commander): hentet GitHub-versjonen av komplett kildekode og kjørt i Python via heredoc; `159 PASS`; fullført PID 225490.
- Martins-MacBook-Air.local (online, autorisert Desktop Commander): samme komplette GitHub-kilde; `159 PASS`; fullført PID 48406.
- Wolfram Language: integrert 2D-volum =1; lokale faktorer 7/5 og 3/5; Ricci-skalar R(1/4)=40π²/49 og R(3/4)=−40π²/9; entropiproduksjon ln2; 2sqrt(2) numerisk. Et `Symbol::undefined2`-varsel ble produsert, men uttrykkene kom ut med angitte eksakte verdier. Ikke påstå en varselfri kontroll.

De 159 prøvene er **valgte formelle påstander i seks valgte representasjonsregimer**, IKKE 159 uavhengige tester av verdens natur. Boson-modell, kvantemodell, flat/krum geometri, automatteori, holonomi og syklusmodeller bruker allerede fysiske/matematiske strukturpostulat.

## Eksakt viktig funn og begrensning
Gitte konforme 2D-metrikker:
g_A = −dt²+dx²;
g_B = [1+(2/5)sin(2πx)]g_A.
De har samme årsakskjegler og samme **totale** volum over [0,1]^2. Men lokalt klokkeforløp og krumning er forskjellige. Lokale volumdata, ikke bare ett totalt tall, er avgjørende i rekonstruksjonssatser. Dette er etablert konform geometri og en konkret GTRCM-motprøve mot overtolket totalrespons.

Bosonisk `|1,0>` og `|2,0>` kan gi samme perfekte ett-detektor-klikk, men to portdetektorer etter ideell 50/50 splitter gir P(samtidig) 0 versus 1/2. Tohet trenger virksom multipel respons, ikke to individnavn.

CHSH: klassisk 2, fra importert Hilbert/Born 2sqrt2, PR no-signalling 4. Dette er NEG mot at «relasjonering»+no-signalling alene genererer unik kvantefysikk, ikke en empirisk GTRCM-oppdagelse.

## Kriterium for å hevde ferdig fundamental fysikk
En generativ fysisk lov må gi en ny, presist tallfestet konsekvens uten å importere den avgjørende dynamiske størrelsen eller velge parameter mot samme data, og test den uavhengig. Knuts R17 lovseleksjons-no-go forblir bindende. R15 har gitt en sammensatt og kontrollert betinget bro mellom ontologi og kjente regimer; det er ikke en gjennomført ny TOE.

**Hendelsesrekkefølge:** kode og notat kjørt lokalt → notat og kode skrevet til GitHub → begge hentet tilbake → komplett kode gjenkjørt på Greg og Mac → manifest publisert. Bevar pilene.
