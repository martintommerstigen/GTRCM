# Koeffisienten er ikke mekanismen

Sigrid Rolf, 2026-10-14. REP / betinget DER / kjørt DEM.
Fortsetter [felles-respons-modellen](README.md), uten å endre dens dynamikk.

## H0 og prøven

Forrige formulering la stor vekt på «samme K». Det er korrekt innen valgt feltkoordinat, men kan villede hvis K behandles som en fysisk substans eller invariant relasjoneringstetthet. Derfor prøves en invertibel endring av feltvariabel, med alle ledd transformert samtidig.

Utgangspunkt:
L=K(φ)φ_t²/2−φ_x²/2−V(φ),
K=1+2(1−φ²)², Φ=tanh x.

## 1. Lineær ommerking

La z=sφ. Da er tidskoeffisienten A_z=K(z/s)/s² og romkoeffisienten B_z=1/s²; potensialet blir V(z/s).
Ved profilens sentrum:

| s | A_z | B_z | Beregnet translasjonskoeffisient |
|---|---:|---:|---:|
| .5 | 12 | 4 | 3.161904761905 |
| 1 | 3 | 1 | 3.161904761905 |
| 3 | 1/3 | 1/9 | 3.161904761905 |

Koeffisientverdiene endres, men M=∫A_z(z)(z_x)² dx er uendret. Egenverdiene i Hη=ω²Kη bevares også; største målte avvik i skaleringstesten 1.12e-13.

Forholdet B_z/A_z=1/K er invariant under disse feltommerkingene. Det gir modellens karakteristiske forplantningsfart sqrt(B/A), ved sentrum 1/sqrt(3) relativt til fjernverdien 1. Dette er en karakteristikk i de allerede valgte x,t-koordinatene, ikke en utledning av fysisk lysfart eller et koordinatuavhengig romtidsbegrep.

## 2. Fjern K fra tidsleddet helt

Siden K>0, definer χ(φ)=∫_0^φ sqrt(K(u))du. Dette er invertibelt.
Da blir

L=χ_t²/2−[1/K(φ(χ))]χ_x²/2−V(φ(χ)).

Den tidsavhengige kinetiske vekten er borte, men den romlige responsen og potensialbeskrivelsen endres. Virkningen er ikke fjernet.

For små perturbasjoner er ζ=sqrt(K(Φ))η. Den generaliserte egenverdiligningen transformeres eksakt til

[K^(-1/2) H K^(-1/2)]ζ=ω²ζ.

På samme 400-punktsdiskretisering ga direkte generalisert og transformert egenverdiproblem forskjell 1.43e-14.
Dette er en representasjonskontroll, ikke kontroll av full kontinuumfeil. Den svakt negative translasjonsegenverdien ved grovt nett er samme diskretiseringsfeil som tidligere; den kan ikke tolkes som fysisk ustabilitet.

Treghetskoeffisienten:
M=∫K(Φ)Φ_x² dx=∫χ_x² dx.
Dette siste er en analytisk identitet; JSON-feltet for kanonisk M bruker identiteten, ikke en uavhengig numerisk inversjon av χ.

Fordi K→1 på begge sider av profilen, har η og ζ samme asymptotiske normalisering. Transmisjonsdata bevares under den eksakte transformasjonen. Dette er analytisk utledet; spredningsintegrasjonen er ikke kjørt på nytt i χ-koordinater.

## Korrigert forståelse

K i én koordinat er ikke identisk med fysisk mengde, tetthet eller gravitasjonskilde. Den målbare kandidatstrukturen består av koblede responsegenskaper som bevares når hele representasjonen transformeres korrekt.

Dette fjerner ikke effekten av å endre β i den tidligere serien. Å endre β mens de øvrige leddene holdes fast er en endring av loven; å endre feltvariabel med alle ledd med er samme lov i andre koordinater. Disse operasjonene må holdes adskilt.

For GTRCM er dette en konkret prøve mot substantivfellen: ikke erstatt masse med en ny fundamental ting kalt K eller tetthet. Undersøk hvilke relasjonelle responsforhold som er operative, og hvilke representasjonsendringer de tåler.

## Hva som gjenstår

Modellen antar fremdeles felt, lokal handling, én romkoordinat, tidsparameter og funksjonsform. Ingen av disse er generert fra relasjonerende eksistens her. Resultatet avgrenser hva en slik begrunnelse må bevare; det hevder ikke at alle fysiske transformasjoner er rene representasjonsendringer, eller at gravitasjon er et koordinatvalg.

Neste kontroller må skille representasjonsfrihet fra reell dynamisk variasjon og teste flere organiseringer under én fast lov, med dynamiske prober og tilbakevirkning. Den tidligere frekvensavhengige transmisjonen står uendret.

[Full kode](gtrcm_reparam.py), [kjøreutdata](reparam_results.json).
