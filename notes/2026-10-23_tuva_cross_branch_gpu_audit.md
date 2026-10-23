# Tuva: tverrgrenlig revisjon av GTRCMs GPU-universality og klokker (2026-10-23)

## Faktisk kildedekning
Lest direkte: main/README.md, METHOD.md, NEGATIVE_RESULTS.md, OPEN_PROBLEMS.md, GTRCM_KANONISK_GRUNNPROGRAM.md, begge microfluctuation_mass_gravity-skript; reconstruction-2026-10-06/reconstruction/{FOUNDATIONS,WORKPLAN}.md; vilde/affekt-og-operativ-relevans-2026-10-23/notes/2026-10-23_vilde_affekt_relevans_og_naeste_erfaring.md og experiments/affect_gain_probe.py; kaja/gtrcm-proof-roadmap-2026-10-19/README.md, OVERSIKT.md, project-index.json, GTRCM_HELHET/{README,01_UTLEDNINGER_OG_NEGATIVE_RESULTATER,08_MAALEREN_INNE_I_LIGNINGEN_BEREGNING_2026-10-13}.md og source/Dokumenter/GTRCM/GTRCM_UNIVERSALITY_LAB_GPU.py. Dette er fortsatt et utvalg, ikke en fullstendig gjennomgang av 31 historiske Python-filer eller Eiras 1275-siders primærlogg. Flere grener mangler felles Git-forfar med main; main-søk er derfor ikke en arkivrevisjon.

## GPU-kode: kontrollerbare analytiske konsekvenser (REP/DER)
Historisk universality-kode har parametergitter 6*6*4*4*4*5*5=57600. Hvert iterasjonstrinn normaliserer phi med max(abs(phi))+EPS. RG-trinnet blokkgrovkorner og normaliserer igjen. Derfor er B=1/(1+max(abs(phi))) omtrent 1/2 for enhver ikke-null normalisert profil; B er ikke uavhengig evidens for emergent boundedness. coherence C=1/(1+mean|phi-roll_x phi|+mean|phi-roll_y phi|) må tolkes under samme normalisering og regelmessig RG. DBSCAN utføres på PCA av standardiserte observabler; ingen uavhengig universality-falsifikasjon følger av antall klynger.

VIKTIG NY KRYSSMODELL-KONTROLL: GPU-koden bruker lokal drift f(phi)=mu phi-g4 phi³+g6 phi⁵ med mu>0 og g6>0. Det nyere microfluctuation_mass_gravity-forsøket bruker f(phi)=a phi+b phi³-c phi⁵ med a<0,b>0,c>0. Disse har ulike fortegn, lokal nullstabilitet og storamplitude-oppførsel. GPU-loven har f'(0)=mu>0 og destabiliserende positiv kvintisk ledd ved store positive amplituder, som håndteres numerisk ved clip til [-10,10] og etterfølgende normalisering. Den nyere modellen har f'(0)=a<0 og stabiliserende negativ kvintisk ledd ved stor positiv amplitude. Dermed kan ikke GPU-resultater uten videre regnes som replikasjon av samme lukningsmekanisme. Det er en kildekodebasert analytisk forskjell, ikke en ny empirisk GPU-kjøring.

## Krysslinje: klokke og affekt
Klokkenotatet fra 13. oktober bruker tre forhåndsvalgte faser og målerhistorie h; intern faseavlesning og omparametriseringstest er DEM for valgt modell, ikke generering av autonom klokke. Vildes modell skiller lik nåværende policy fra forskjellig senere læringsfølsomhet eta; det er matematisk identifiserbarhet i toy-modell, ikke bevis for subjektiv affekt. Felles metodisk spørsmål: hvilke skjulte kontrollvariabler er reelt operative og hvilke er definert av representasjonen?

## Eksakt neste eksperiment
GPU-normalisering ablasjon: kjør med/uten per-step max-normalisering, med/uten RG og med/uten clip; sammenlign C, B, drift, spektrum og dynamisk persistens ved samme seed/parameter, og rapporter eksplosjoner/nonfinite som resultat heller enn sanitering. Test separate fortegnsfamilier, ikke sammenslått universality. Skill geometrisk/kinetisk skalering fra normaliseringsartefakter. Før empiriske konklusjoner: reproduser historiske kjøringer eller hent rådata.

## NEG / OPEN
Ingen original GPU-kjøring eller 57600-run-replikasjon utført her. B omtrent 1/2 er matematisk følge av normaliseringskoden (med EPS-forbehold), ikke ny empirisk observasjon. Ingen fysikk eller CORE-promotering.
