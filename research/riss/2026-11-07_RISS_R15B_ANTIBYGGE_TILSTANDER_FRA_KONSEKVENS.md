# Riss R15b — Antibygge: tilstander fra framtids-ekvivalensklasser

**Dato:** 2026-11-07. Kildevei: Martin GTRCM P1a/P6/P7/P9/P11 → Roger antibygge → Eira/Kime historisk prediktiv kongruens → Vev operativ sammensatt kontakt → Knut R12/R15 generert repertoar → Riss R15 → R15b. **Status:** REP/DER-known/DEM/NEG/OPEN. Ingen CORE-promotering.

## Barnets innvending

«Du sier du ikke skal begynne med lego, men du bruker allerede tilstander. Kan du få tilstandene til å oppstå fra det som skjer?»

Svar: Ja, innenfor en allerede virksom respons- og kontaktmodell. Bruk en kjent residual-/Myhill–Nerode-konstruksjon. Den er ennå ikke GTRCMs fysiske mikrohendelsesgenerator fordi inngrepsalfabetet og responsfunksjonen fortsatt er ekstra premisser.

## Konstruksjon og bevis

For kontakthistorier h,k og fysisk tilgjengelige fortsettelser w definer:

    h ~_Γ k  iff  F(h·w)=F(k·w) for enhver tilgjengelig w,
                 og tilgjengelighet av senere kontakter er den samme.

Når Γ er lukket under sammensetning, er relasjonen en høyrekongruens: Hvis h~k og en ny kontakt a er tillatt for begge, følger h·a~k·a. Bevis: For enhver tillatt w er a·w også tillatt, slik at F(h·a·w)=F(k·a·w). Dermed er en avledet tilstand klassen [h], og overgangen [h] —a→ [h·a] er veldefinert uavhengig av representant. Dette er kjent automatteori, ikke et nytt fysikkteorem.

GTRCM-korreksjon: Hvis h og k tillater forskjellige framtidige kontakter, må adgang/aktiverthet telles som en fysisk relevant responsforskjell. Et uutførbart inngrep må ikke kodes som et fysisk nullutfall.

## Eksakt test uten predefinerte tilstands-ID-er

Koden får bare et valgt to-inngreps alfabet {a,b} og denne responsen på historien:

    F_old(h)=antal a i h mod 2.

Det finnes nøyaktig **to** forskjellige residual-/framtidsresponsklasser. Ingen skjulte tilstandsnavn ble gitt som inndata. Koden klassifiserer alle historiene opp til lengde 5 ved framtidige suffixer opp til lengde 4.

Når en ny (modellert, ikke faktisk demonstrert) responskanal innføres:

    F_new(h)=(antall a mod 2, floor(antall a/2) mod 2),

finnes nøyaktig **fire** framtidsklasser. Begge tidligere klasser deles 2+2. Den utledede høyreovergangen for a,b er representantuavhengig og en konsekvent omdøping av a↔b gir samme klasseantall.

Standardbibliotekskript: `experiments/riss/riss_r15b_fra_konsekvens_til_tilstand.py`. Lokal kjøring gir **406/406** valgte formelle asserts PASS. Disse er ikke empiriske forsøk.

## Hva som faktisk ble flyttet

I Vevs opprinnelige eksempel var tilstandene gitt som 0,1,2. Her er *tilstanden* et resultat av konsekvensbasert identifisering. Arbeidskjeden blir:

    virksom kontakt (forutsatt) → forskjeller i videre respons →
    operative ekvivalensklasser → representerte tilstander →
    veldefinert komposisjon → nye kontakter kan splitte gamle klasser.

Dette er ekte framgang i *representasjonsmåten*. Men ikke ontologisk generering fra P0, fordi kontaktalfabetet, responsfunksjonen og sammenligningsretten er antatt. Det kreves videre fysisk kalibrering og originale falsifiserbare konsekvenser for en fullstendig fundamental teori, i tråd med Knuts R17.

**CORE.md urørt. Bevar pilene og Vevs prioritet.**