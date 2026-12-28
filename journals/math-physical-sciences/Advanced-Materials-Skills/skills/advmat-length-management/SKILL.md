---
name: advmat-length-management
description: Use when an Advanced Materials manuscript must be matched to an article type — Research Article, Review, Perspective, or Correspondence — and sized to the typical word and display-item range for it. Manages the length budget; does not restructure the science or polish prose line by line.
---

# Advanced Materials Length Management (advmat-length-management)

## When to trigger

- You are unsure which article type fits, or an old guide told you to write a Communication
- The manuscript is far outside the typical range for its article type
- Figures/schemes are large and you must trade display items against text
- A reviewer or editor asked you to condense the paper
- You are in late polish, after the science and figures are stable

## Article type sets the range

The Advanced Materials guidelines state **no page limit**. They give a *typical* size for each type and say longer manuscripts are acceptable when the scientific content justifies the length. (Re-verified 2026-12-27 through search renderings of the live author page and a Wayback snapshot of 2024-09-30.)

| Article type       | Typical size (whole manuscript) | Abstract                       | Display items (typical) |
|--------------------|------------------------------|-----------------------------------|-------------------------|
| Research Article   | ~3000–8000 words             | ≤200 words + 3–7 keywords         | 3–8                     |
| Review             | ~10,000–20,000 words         | ≤200 words + 3–7 keywords         | 5–15                    |
| Perspective        | any length, but to the point | ≤200 words + 3–7 keywords         | as needed               |

**Communications are no longer a listed article type.** Many published *Adv. Mater.* papers carry that label, and older guides give it a four-page limit with the opening paragraph serving as the abstract; do not format a new submission that way.

## Sizing a Research Article

- **One sharp advance** — aim for the lower end of the range; a short Research Article is fine, and exhaustive characterization goes to the SI.
- **Full structure → property → function story**, several device configurations, or a mechanism study — use the upper end, and go beyond it only when each added part carries evidence.
- If the paper needs far more than eight display items to be believed, check whether it is two papers.

## Trimming order (cut in this sequence)

Trim only *after* the central advance, characterization, and figures are stable, so you cut padding, not evidence:

1. **Hype and boilerplate** — delete "novel/unprecedented/facile/remarkable"; collapse background paragraphs to one sentence (see `advmat-writing-style`).
2. **Redundant prose** — remove sentences that transcribe figure values; interpret instead.
3. **Optimization and secondary data** — move process sweeps, extra samples, and control experiments to the SI (see `advmat-supplementary`).
4. **Display items** — merge panels that prove one link; move non-essential figures to the SI; avoid double-column figures unless the data demand it.
5. **Reference pruning** — keep the citations that establish novelty and support trust; drop padding.

Never trim: the decisive characterization, the benchmarking, or the headline metric's statistics.

## Fit-check routine

- Count words for the whole manuscript, as the guideline does, and count display items separately.
- Compare both with the typical range; write one sentence justifying any excess.
- Leave room for revision additions.
- If the paper is still long after trimming padding, move a supporting result wholesale to the SI — do not shrink fonts or figures below legibility.

## Checklist

- [ ] Article type chosen deliberately (Research Article, Review, Perspective, or Correspondence) and matches the content
- [ ] Word count of the whole manuscript compared with the typical range
- [ ] Display items counted and compared with the typical range
- [ ] Hype words and background padding removed first
- [ ] Optimization/secondary data moved to the SI, not deleted
- [ ] No double-column figure unless the data require it
- [ ] Abstract ≤200 words and 3–7 keywords
- [ ] Decisive characterization, benchmarking, and statistics untouched

## Anti-patterns

- Trimming characterization or benchmarking to hit a word target
- Treating the typical range as a hard cap, or ignoring it altogether
- Shrinking figures below legibility to save space
- Hiding decisive evidence in the SI to look shorter
- Padding a thin result with filler characterization
- Formatting a new submission as a Communication from an outdated guide

## Output format

```
【Article type】Research Article / Review / Perspective / Correspondence — matches content?  yes / reconsider
【Word count】within the typical range?  yes / over by ~X, justified by ...
【Display items】N figures + M tables (typical 3–8)
【Trim done】hype / prose / secondary-data-to-SI / figures / refs
【Untouched】characterization + benchmarking + statistics intact?  yes
【Next】advmat-cover-letter or advmat-submission
```

> Article types, word counts, abstract/keyword rules, and display-item allowances differ by article type and change — verify all on the official Wiley Advanced Materials author page.
