# CV system

LaTeX (moderncv) CV built from reusable text blocks. One build script, six versions, optional per-application overrides.

## Folder layout

```
Curriculum/
├── generateCV.sh        build script (PDFs go to build/)
├── cv_jmontejo.tex      main file, define style, packages, structure
├── style/               third-party moderncv.cls and moderncv*.sty (do not edit)
├── content/
│   ├── blocks.tex         ALL text as \newcommand blocks (single source of truth)
│   └── legacy_blocks.tex  old Data Analyst / Data Scientist blocks, not loaded by default
├── versions/            one file per version: which blocks, in what order
│   PMFinance  LeadFinance  PMInternational  LeadInternational  PMPharma  LeadPharma
├── custom/              per-application overrides (copy _template.tex)
├── assets/              photo
├── build/               PDFs and aux files (git-ignored)
└── Old/                 everything older, including pre_restructure/
```

Include chain in `cv.tex`: `content/blocks` → `versions/<Version>` → `custom/<name>` (optional) → `layout/preamble` → body.

## Versions

PM = AI Product Manager. Lead = AI & Data Science Lead.

| Version | Cluster | Reader cares about | Lead with |
|---|---|---|---|
| PMFinance / LeadFinance | Finance, commodities (private banks, Mercuria, Vitol, Trafigura, Cargill) | P&L impact, speed, decisions under uncertainty | euro numbers, AeLV, trigger decision |
| PMInternational / LeadInternational | International organisations (CERN IT, WHO, ICRC, WIPO, ITU, Gavi, Global Fund) | coordination without authority, programme management, sustainability | 200+ people / 40 teams, 100+ stakeholders, cross-country team, handover to IT |
| PMPharma / LeadPharma | Pharma, life sciences, luxury, consumer (Merck, Firmenich/Givaudan, Richemont) | AI at scale across countries, validation, adoption | Lens roll-out, VLM-as-judge, automation, TORI |

## Where things go

| What | Where |
|---|---|
| A fact, number or bullet | `content/blocks.tex`, once |
| Which blocks a version uses and their order | `versions/<Version>.tex` (commented `%\item` lines are the unused alternatives) |
| Text for one application only | `custom/<name>.tex` with `\renewcommand` |
| Fonts, margins, theme, photo | `layout/` |

Block names: `<where><Version><Topic>`, e.g. `wurthPMAeLV`, `cernStaffLeadCoordination`. Shared blocks use PM, and Lead versions reuse them (e.g. `cernStaffPMProjects`, `cernFellow*`).

## Run

```
./generateCV.sh                           # all six
./generateCV.sh PMFinance LeadPharma      # selected
./generateCV.sh -c caterpillar PMPharma   # + custom/caterpillar.tex -> build/cv_jmontejo_PMPharma_caterpillar.pdf
```

The script sets `TEXINPUTS` so `style/` and `assets/` are found, builds into `build/`, and prints the page count (target: 2).

## Per-application workflow

1. Pick the closest version.
2. `cp custom/_template.tex custom/<name>.tex`, override only what changes (`\cvtitle`, `\profile`, `\wurthBullets`...). New text: define a new block in that file.
3. Build with `-c <name>`, check 2 pages.
4. Commit and tag what you sent.

## Always true

- Würth first and about half the CV; ATLAS at most a quarter.
- ATLAS employer line stays honest (CERN, KEK, IFAE).
- "Estimated" on the €7M and the -25% processing time; acceptance 30% to 40% was measured.
- Say "led" teams of 2 to 10, not "managed".

## Before sending

1. Review the absolute numbers for confidentiality.
2. Check dates and title in `layout/body.tex` against what you tell the employer.
3. PDF text selectable, 2 pages.
4. Send with a direct message to the hiring manager or an ATLAS alumnus where possible.

## Gotchas

- Macro names are letters only (no digits, hyphens, underscores).
- Escape `% & # _ $` in blocks; use `$\rightarrow$` and `$\times$`.
- `\renewcommand` in `custom/` only works on macros already defined by blocks or the version file.
