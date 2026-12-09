# Medical World Models (2026.11) — Two-Column English and Chinese Editions

This directory contains separate English and Chinese XeLaTeX sources for the
November 2026 healthcare world-model monthly evidence brief.

## Build

Run from the repository root:

```powershell
xelatex -interaction=nonstopmode -halt-on-error -output-directory=reports/latex reports/latex/medical-world-models-en.tex
xelatex -interaction=nonstopmode -halt-on-error -output-directory=reports/latex reports/latex/medical-world-models-en.tex
xelatex -interaction=nonstopmode -halt-on-error -output-directory=reports/latex reports/latex/medical-world-models-zh.tex
xelatex -interaction=nonstopmode -halt-on-error -output-directory=reports/latex reports/latex/medical-world-models-zh.tex
```

The outputs are `reports/latex/medical-world-models-en.pdf` and
`reports/latex/medical-world-models-zh.pdf`.

## Template and fonts

- Base class: `IEEEtran` journal mode in IEEE's standard A4 two-column
  single-spaced layout, using a restrained navy/teal/amber palette.
- Single-column tables stay inside one column; wide comparison tables use
  `table*` and span both columns.
- Figures emphasize a short takeaway sentence in the caption, direct labels,
  and compact typography. The layout was informed by open-access CVPR 2025
  medical-imaging papers (CheXWorld, vesselFM) and Nature Communications
  medical-AI figure conventions, without copying their artwork.
- The reference list sits in a pale-blue block at the end, with a two-column
  bibliography inside the block.
- Chinese: Fandol Song/Hei from TeX Live/MiKTeX.
- Latin: TeX Gyre Termes (serif) and TeX Gyre Heros (sans serif).
- Charts: native PGFPlots/TikZ vector graphics, including an evaluation-gap
  diagram, stacked topic composition, evidence staircase, and planning-scale
  scatter plot. Distinct shapes and direct labels reduce reliance on color.

## Editorial conventions

- Neither edition includes an abstract or index terms; the title block moves
  directly into the first section.
- Both editions use the same four-section sequence: this issue, scope, and
  counting rules; November additions; evidence, reproducibility, and external
  validity; and trends, missing evidence, and conclusion. Eligibility and
  counting rules stay in the opening section so that the frames are defined
  before they are used, without a separate heading for a short passage.
- Every figure and table states whether it describes the issue increment or the
  cumulative catalog at the cutoff. Keep that scope label when changing months.
- Table I stays a table because its rows use different denominators: eight
  reviewed papers, 26 November records, and the 161-item cumulative catalog.
  A pie or donut chart would imply a single whole and distort the comparison.
  Table II has only eight observations, including one zero category; a bar
  chart would add little beyond the counts already visible in the table.
- Keep the evidence-maturity and evidence-placement tables in reading order
  with `[H]`. Letting them float can leave the section heading stranded above
  a large white gap.
- The English and Chinese editions follow the same argument and section order.
- Counts and caveats are identical across the two editions.
- Evidence levels describe strength of evaluation, not paper quality.
- "Paper only" means no public code, weights, or project were identified at the
  data cutoff.
- The 2026-11-30 snapshot contains 26 new catalog records. The issue reviews
  eight representative papers; the other records stay in the cumulative stock.
  Keep the intake and issue frames separate.

## Reusing this issue

Replace `2026.11`, the cutoff date, the issue-level counts, the paper list, and
the issue-specific observations. Do not silently roll the cumulative catalog
counts forward: recompute them from the catalog at the new cutoff, and keep the
intake and issue frames separate.

The earlier designed cover edition is retained as
`medical-world-model-monthly.tex`. The former bilingual paper
`medical-world-models-ieee.tex` remains as a superseded archive; use the
English and Chinese sources above for the current split editions.
