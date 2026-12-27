---
name: jaar-citation-and-style
description: Use when formatting citations and references for a Journal of the American Academy of Religion (JAAR) article. JAAR's distinctive rule is IN-TEXT author-date citations (NOT footnote citations) with an alphabetized year-keyed reference list; footnotes are reserved for substantive points. Handles reference apparatus; it does not write the argument.
---

# Citation & Style (jaar-citation-and-style)

JAAR has a citation style that trips up authors coming from history or theology: **citations go
in-text (author-date), not in footnotes.** Footnotes are for substantive remarks only. Getting this
wrong signals you have not read the style sheet — fix it before submitting.

## When to trigger

- Converting a footnote-cited draft to JAAR's in-text style
- Building the reference list and checking entry forms
- Handling primary-source citations, translations, and transliteration in references
- Final style pass before submission

## JAAR's citation rules (style sheet revised October 2025, read 2026-12-27)

1. **In-text author-date citations.** Cite as `(Wolf 1996, 33)`, with a **comma** before the page, and give
   the author's name inside the parentheses even in prose: `Clarkson notes, "…" (Clarkson 1995, 45–6)`.
   Separate works with semicolons: `(Allen and Wortham 2012; Wolf 1996, 33)`. A superseded JAAR PDF
   sheet used a colon (`1996: 33`); the current sheet does not. Do **not** put
   bibliographic citations in footnotes; even a bare "see Author" goes in parentheses in the text.
2. **Footnotes for substance only.** Use notes for points outside the body of the argument, not to cite
   sources. Keep them lean (they count toward the word budget).
3. **Reference list.** An **alphabetized, year-keyed** list of works cited, in the form `Barber, Theodore.
   1989. "Title," *Film History* 3 (2): 73–86.` and `Fogel, Robert William. 2004a. *Title*.
   Cambridge University Press.` (**no place of publication**, and no page range for book chapters).
   Electronic sources go in this list, not in notes; personal communications go in footnotes only, with
   name, method or place, and date. Reprints: `(Weber [1905] 2010)`.
4. **House conventions.** Serial (Oxford) comma; American spelling; elided numbers; 1-inch margins;
   quotations of five lines or more as block quotations; inclusive, gender-neutral language (singular
   *they*, never figurative "he or she"); **italicize foreign words** not common in English usage; no
   titles, affiliations, or laudatory descriptors ("seminal," "groundbreaking") for scholars you cite; a
   consistent transliteration system for non-Latin scripts.
5. **Base style.** JAAR "generally follows" the ***Chicago Manual of Style*, 18th edition**; the sheet
   lists only what is specific to JAAR.

## Primary sources, translations, transliteration

- Cite primary texts by the conventions of your subfield, but keep them consistent and keyed to the
  reference list; give edition/translation information.
- Provide originals where the argument turns on wording; note the translator; transliterate consistently.

## Anti-patterns

- Footnote-style bibliographic citations (a frequent slip for authors trained on footnotes)
- A footnote apparatus so heavy it blows the word budget
- Inconsistent transliteration or undefined foreign terms
- Reference-list entries that don't match the in-text author-date keys
- Using the superseded colon form `(1996: 33)` instead of `(1996, 33)`

## Output format

```
【In-text citations】author-date, not footnotes? [Y/N]
【Footnotes】substantive only, lean? [Y/N]
【Reference list】alphabetized, year-keyed, style-sheet form? [Y/N]
【House conventions】serial comma + gender-neutral + foreign-term italics? [Y/N]
【Transliteration】consistent + terms defined? [Y/N]
【Page form】comma, not colon: (Wolf 1996, 33)? [Y/N]
【Next】jaar-review-process
```

## Conversion table: history/theology habits → JAAR house style

Most authors arriving at JAAR are trained in disciplines whose flagship venues cite in notes. The
AAR/Oxford University Press journal expects a specific in-text apparatus, so the highest-yield style
pass is mechanical reformatting first.

| You wrote (footnote-trained) | JAAR wants (in-text author-date) |
|------------------------------|----------------------------------|
| `As Smith argues.¹` + note "¹ Smith, *Imagining Religion*, 22." | `As Smith argues … (Smith 1982, 22).` + keyed entry |
| `Ibid., 24.` / `op. cit.` | Repeat author-date: `(Smith 1982, 24)` — no Latin shorthand |
| `See note 14 above for sources.` | Cite in-text at the point of use; reserve notes for substance |
| `Cf. the *Bhagavad Gītā* 2.47.` in a note | Cite the primary text in-text per subfield convention |
| Bibliography of "Works Consulted" | Reference list of **works cited only**, alphabetized, year-keyed |

## Worked vignette: de-noting a textual-historical draft

An author submits a study of a Kabbalistic commentary with 78 footnotes, 60 of them bare citations
migrated from a dissertation. The JAAR pass:

- **Bibliographic notes go in-text.** Note 12 ("Scholem, *Major Trends*, 205–6") becomes
  `(Scholem 1941, 205–6)` in the sentence; the note disappears. After conversion, only 18 notes
  survive — all genuinely substantive (a manuscript-variant aside, a definitional caveat on *sefirot*).
- **Foreign terms.** *Ein Sof*, *tiqqun*, *devequt* are italicized and glossed on first use under a
  single declared transliteration system, so a non-Hebraist religion-studies reader can follow — a
  point `jaar-writing-style` also enforces.
- **Budget effect.** Cutting 60 citation-only notes returns words to the body, easing the length
  ceiling that `jaar-structure-and-exposition` tracks (notes count toward it); every surviving in-text
  key now matches an alphabetized, year-keyed entry, and "Works Consulted" but never cited are removed.

## Referee and copyedit pushback → the fix

- "Citations belong in the text, not notes" → run the conversion table above end-to-end.
- "Note apparatus is overweight" → strip citation-only notes; keep substantive asides.
- "Reference entry doesn't match the in-text key" → reconcile every `(Author year)` to its entry.

Calibration: three JAAR style files are online. Follow the one linked from the General Instructions page
(revised October 2025: comma form, CMOS 18th edition). Information to Authors still links a 2017 file (same
comma form, but with places of publication), and a 2012 PDF (colon form, CMOS 15th edition) is out of date.

## Supplementary resources

- [`../../resources/official-source-map.md`](../../resources/official-source-map.md) — JAAR style sheet: in-text author-date citations, reference-list form
