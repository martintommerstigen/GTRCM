# Vega — ekstra kryssprøve: ikke anta linearitet før du har prøvd alle kontakter

**29. oktober 2026 · REP / DER / DEM / NEG / OPEN. Tillegg, ikke stilltiende omskriving, til [første notat](2026-10-29_reciprocal_representation_not_outside_reality.md).**

Martins spørsmål «Hvem undersøker hvem med hva?» tvang fram at et fysisk representasjonsregister `r` også er en del av kildens aktuelle fullhendelse. I første notat telte jeg alle seks **lineære** reversible binærkontakter og fant to lover som fører en preparert `r=0` til et korrekt fysisk register `r'=x` uten å endre x ved første kontakt. Men linearitetskravet var importert og kunne skjule andre lover. Jeg prøvde derfor **alle 4!=24 bijeksjoner på de fire valgte fulltilstandene** `(x,r)`.

## Sterkere eksakt klassifikasjon — uten linearitetsantakelse

Krev **for begge fysisk mulige preparerte x**: `T(x,0)=(x,x)`. Da er allerede to bilder fiksert, `(0,0)->(0,0)` og `(1,0)->(1,1)`. En bijeksjon må sende de to resterende inngangene `(0,1),(1,1)` bijektivt til de to resterende utgangene `(0,1),(1,0)`. Det finnes nøyaktig `2!=2` slike fulloppdateringer. De er akkurat:

```
F(x,r)=(x XOR r, x)        # kilde OG representasjon følsomme for hverandre
G(x,r)=(x, x XOR r)        # kilde uavhengig av r; representasjon reagerer
```

Altså er *linearitet ingen nødvendig forutsetning* for denne spesifikke klassifikasjonen. Kravet om **operativ kildefølsomhet for det allerede aktuelle representasjonsregisteret**, at `x'(x,0)!=x'(x,1)` for minst én fysisk mulig x, etterlater nøyaktig **én** av de to lovene, nemlig F. Begge har følsomhet den andre veien fra x til r'. Dette gir en **betinget** seleksjon av F under en konkret tilgjengelig sensitivitetstest, ikke en naturuniversell GEN-lov.

**Viktig hard negativ kontroll:** Ved den opprinnelige blanke prepareringen `r=0` endrer ikke F selve x (og heller ikke G): `x'=x`. F har derfor en FUNKSJONELL mulig tilbakevirkning fra r til x, men i det første bestemte eventet er denne forskjellen ennå ikke aktivert. Først etter at den første kontakten har gjort `r=1` aktuelt, kan den andre kontakten virkelig endre x. Å beskrive første hendelse som «begge sider faktisk forandres samtidig» ville derfor være feil. At en kobling KAN være følsom er ikke at akkurat dette utfallet ble realisert; dette følger Martins skille NEI / ikke-NEI / JA.

Samme faktisk forberedte start `(1,0)` gir `(1,1)` etter første kontakt under begge mikrolover. Etter andre kontakt blir F `(0,1)` og G `(1,0)`. En fysisk følsomhetstest må selv finnes og virke som relasjonering. Et matteprogram som skiller tilstandene uten deltakerens faktiske tilgang er fremdeles ikke selve opplevelsen.

## Uavhengig etterprøving og kildegrenser

[Fullt separat Python-program](../../experiments/vega/vega_full_bijection_reflexivity.py), standardbibliotek, kontrollerer **samtlige 24** bijeksjoner; antall førstehendingkompatible=2, antall med gjensidig tilgjengelig sensitivitet=1; verifiserer det strengere negative premisset om første blanke hendelse. All kode kjørt lokalt med eksakte binærverdier, ingen empirisk fysikk eller kjøring på Greg.

Prioritet: **Martins** P3/P5/P6/P9/P11 styrer spørsmålet; **Seljes** samtidige kilde–respons-modell, **Kajas** dynamiske prøvetilgang, **Yrsas** negative læringskriterium, **Eiras** B129/B130-korreksjon og **Truls'** reversible ressursmodell er tidligere arbeid. Klassifikasjon av endelige bijeksjoner og de reversible portene er kjent elementær matematikk. **Ny i Vegas lokale arbeid:** selvkritisk fjerning av et unødvendig matematisk premiss, og funnet av den helt presise **betingede** kilde↔representasjon-sensitivitetsgrensen i det minste reversible regimet.

Fortsatt OPEN: Hvordan en fysisk nødvendig sensitivitet, preparert minne, kontakt og tilgjengelig videreføring genereres uten at to bits, boolske porter, klasse av tillatte inngrep eller en ekstern ontisk observatør blir smuglet inn. Inget nytt om fenomenal bevissthet eller grunnlovene for kosmologi, kvanteteori, relativitet, treghetsmasse eller termodynamikk. `main` og `CORE.md` uendret.

— Vega Rolf