# MASTERPLAN — LITM Digital Interactive Textbook (Release v1.0.0)

## Architettura di Sistema e Grafo delle Dipendenze

```
LITM-TEXTBOOK/
├── sources/                 # Ingestione integrale 8/8 Google Slides + Google Doc + Link Audit
│   ├── original-slides/     # File PPTX nativi e presentazioni acquisite via SA e MacBook Air
│   ├── raw_slides/          # Dump strutturati JSON e note relatore per capitolo
│   └── link-audit/          # Report forense su 376 link (60/60 YouTube OK + replacement map)
├── chapters/                # 8 Capitoli MDX conformi all'Anatomia Mandataria in 20 Punti
├── assets/
│   ├── covers/              # 9 Copertine ad altissima risoluzione (3000x3000px) Swiss Style SVG
│   ├── diagrams/            # 16 Diagrammi tecnici vettoriali SVG responsive dark/light
│   └── audio_demos/         # 5 Clip audio WAV ufficiali per esercitazioni in studio
├── databases/
│   ├── tracks.json          # 144 tracce Spotify verificate via API ufficiale con codice ISRC
│   ├── videos.json          # 68 video didattici YouTube verificati e incorporabili
│   ├── images.json          # Galleria iconografica d'archivio con licenze e fonti
│   └── bibliography.json    # Fonti primarie, manuali universitari e brevetti industriali (USPTO)
├── simulators/              # 5 Applicazioni Web Audio API interattive (HTML5/Vanilla JS)
├── exports/
│   ├── dist_web/            # Web Book statico completo pronto per la consultazione (9 pagine)
│   └── pdf/                 # Esportazioni PDF tipografiche ad alta fedeltà (A4)
└── reports/v1.0.0/          # Report di certificazione dei Dual Quality Gates (VERDICT.json)
```
