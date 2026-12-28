---
name: pnas-figures
description: Use to finalize PNAS display items — width sizing (~9 / 11 / 18 cm), minimum font sizes, show-the-data with n and defined error bars, scale bars, colorblind-safe palettes, legend structure, image integrity, and color-mode notes. Enforces figure rigor before submission.
---

# Display Items (pnas-figures)

## When to trigger

- Figures and tables push the page/item allowance (`pnas-writing`).
- Fonts are unreadable at print size, or colors are not colorblind-safe.
- Bar charts hide the underlying data (no points, no n).
- Panels are screenshots of software output pasted into the figure.
- You are unsure which width to design to.

## Sizing for PNAS columns

PNAS asks for images at final size; design each figure to render at a standard width **without rescaling text**:

- **Small** ≈ **9 × 6 cm**
- **Medium** ≈ **11 × 11 cm**
- **Large (full width)** ≈ **18 × 22 cm**

> These are the sizes on the [submission page](https://www.pnas.org/author-center/submitting-your-manuscript) (snapshot of 2026-06-17, checked 2026-12-28).

- Lettering, numbers and symbols: **no smaller than 6 pt and no larger than 12 pt** after reduction; a sans-serif face (e.g., Helvetica/Arial) reads best.
- Line weights ≥ ~0.5 pt; avoid hairlines that vanish in print.
- Submit at the required resolution: 300 dpi for images without lettering, 600–900 dpi with lettering, 1000–1200 dpi for line art. Formats: TIFF, EPS, PDF or PPT.

## Show the data, not just the summary

- Replace bar-of-means with **dot plots / box+points / violins+points** wherever n is small.
- Always state **n** in the legend, and **what n is** (cells? animals? subjects? independent experiments?).
- Error bars must be **defined** in the legend (SD vs SEM vs 95% CI) — never undefined.
- For images (blots, micrographs): include **scale bars**, and keep full, uncropped key blots for SI Appendix.

## Color and accessibility

- Use a **colorblind-safe palette** (avoid red/green as the only contrast).
- Don't encode meaning by color alone — add shape/pattern/labels.
- **Color mode:** prepare figures in **RGB**, the mode PNAS asks for. Check that figures remain interpretable in grayscale.
- No rainbow/jet colormaps for continuous data — use perceptually uniform maps (viridis, etc.).

## Figure legend structure

Each legend: a short **title sentence** (the claim of the figure), then per-panel descriptions (A, B, C…), then statistics (test, n, error-bar definition, exact P or values). The legend should let the figure stand alone.

## Integrity rules (non-negotiable)

- No selective deletion, splicing, or beautification of gels/blots/images without a labeled boundary; disclose any grouping.
- Quantitative comparisons must come from the **same** experiment/exposure.
- Keep unprocessed source images and source data — PNAS may request them (`pnas-data`).

## Multi-panel discipline

- Keep panels purposeful; if a figure sprawls, split it or move panels to SI Appendix.
- Consistent axis scales across comparable panels.
- One message per figure; the legend title states it.

## Output format

```
【Item count】 figures + tables vs page length (about 4 in a 6-page article; 12 pages maximum) → ok / over
【Sizing】 designed at 9 / 11 / 18 cm? lettering 6–12 pt? yes/no
【Data shown】 points + n + defined error bars? yes/no
【Color】 colorblind-safe? RGB? grayscale-readable? yes/no
【Integrity】 scale bars / uncropped blots in SI / source data kept? yes/no
【Fixes】 [...]
【Next】 pnas-statistics
```

## Anti-patterns

- **Do not** paste raw Stata/Prism/ImageJ screenshots as figures.
- **Do not** use bars to hide n=3 with huge spread — show the points.
- **Do not** leave error bars undefined or mix SD and SEM across panels.
- **Do not** rely on red-vs-green as the sole encoding.
