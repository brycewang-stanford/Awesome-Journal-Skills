# JOP Official Source Map

Primary sources behind the JOP-specific facts injected into this skill pack. **Re-verified 2026-12-27.**

**How the pages were read.** The University of Chicago Press journal pages returned HTTP 403 to automated
reads on 2026-12-27. They were read as **search renderings of the official pages** (marked **[S]**) and
cross-checked against Internet Archive copies from **May to July 2025** (marked **[A]**). The SPSA page and
the publisher-hosted annual report PDF were read **directly**. A fact marked only [A] was not re-surfaced
from the live page and predates the 2026 changes below: confirm it before relying on it.

**Changes found on 2026-12-27:** (1) the **Short Article limit now reads 14 pages, not 10,** on the Instructions
and Short Article pages; (2) an **AI policy** was added (mandatory disclosure, and a bar on AI writing); (3) Anand Edward Sokhey joined
as associate editor; (4) Registered Reports are a permanent submission type.

## Submission rules

- **https://www.journals.uchicago.edu/journals/jop/instruct** — Instructions to Authors [S], with the archived copy of 2 July 2025 [A] at
  https://web.archive.org/web/20250702024401/https://www.journals.uchicago.edu/journals/jop/instruct
  - **Research Articles:** "no longer than **35 pages**, including all text, footnotes, references, and
    tables/figures" [S][A].
  - **Short Articles:** "no longer than **14 pages** inclusive of text, footnotes, references, and
    tables/figures" [S]; the July 2025 copy said 10 [A].
  - **Enforcement [A]:** page rules are "general guidance" at submission, "strictly enforced upon
    acceptance"; excessive violations are returned. The live rendering did not surface this passage, and the
    Style Guide words it harder: "for initial submissions" research articles "may not exceed 35 pages" [S][A].
    Treat 35 as a real limit.
  - **Format [S][A]:** double-spaced, 12-point, one-inch margins; footnotes and references
    double-spaced too, while tables and figures "may be single-spaced" [A]. Tables and figures in the text.
  - **Online Appendix [S][A]:** separate file, no more than **25 pages**, not counted in the 35.
  - **Abstract:** single paragraph, **150 words** or less, no citations [S][A]. The title and abstract page of an
    accepted paper lists **4-5 keywords** [S][A] (the conditional-accepts page below repeats this).
  - **Double-blind [S][A]:** remove self-identification, acknowledgments, and grant statements from the
    review version.
  - **AI [S]:** authors must disclose any AI tool used on any element of the manuscript or the research
    behind it (compiling references, copyediting, code, statistics, tables, figures), with exact versions and
    dates, **at the bottom of the title and abstract page and in the "Additional Information" field of the
    submission questionnaire**. AI is limited to what a research assistant would do and cannot be an author.
    **Some uses are barred, not just disclosable:** citing the Press's "humanistic view of authorship", the page
    prohibits using AI tools "to perform core authorial functions such as writing or rewriting text and
    generating arguments". Undisclosed generative-AI use can bring rejection at any point.
  - **Hiatus [S]:** no new submissions from **December 16 to January 11** (no year on the page);
    resubmissions of revised manuscripts are accepted.
  - **Human participants [S][A]:** a statement of legal compliance and ethics-committee approval or exemption.
  - **Pre-registration [A]:** encouraged for original experiments; link in the letter to the editor, a
    first-footnote mention without the link, anonymized plan in the appendix.
  - **Files [A]:** Word, or LaTeX plus the PDF generated from it.
  - **Gold open access [S][A]:** optional, **USD 2,500**, CC BY-NC, mainly for funder mandates, requested no
    later than acceptance; CC BY costs more. Green self-archiving is free with a 12-month embargo. No
    submission fee is mentioned.
  - **Appeals [A]:** only for factual errors in reviews, procedural irregularities, conflicts of interest, or
    unethical reviewer conduct; not for desk rejections; 7 to 30 days after the decision.
- **https://www.journals.uchicago.edu/journals/jop/short-articles** — Short Article Submissions [S]: 14 pages; the article must stand on its
  own without the supplemental file.
- **https://www.journals.uchicago.edu/journals/jop/style** — Style Guide [S], archived copy of 24 May 2025 [A] at
  https://web.archive.org/web/20250524185710/https://www.journals.uchicago.edu/journals/jop/style
  - author-date citations, "References" list with authors' full names, generally Chicago; unnumbered section
    headings and no "Introduction" heading; report standard errors rather than z or t scores; keywords on
    the abstract page. **Still says 10 pages** for Short Articles.
- **https://www.journals.uchicago.edu/journals/jop/reviewer-info** and
  **https://www.journals.uchicago.edu/journals/jop/conditional-accepts** [S] — 35 pages; also still say
  10 pages for Short Articles.
- **https://www.journals.uchicago.edu/journals/jop/registered-report-guidelines** [S] — Stage 1 is a research
  article without the results section; formal preregistration follows in-principle acceptance. No separate page
  limit was found.
- **https://www.journals.uchicago.edu/journals/jop/jrnl_rights** — press guidelines for authors' rights [S],
  read in full in the archived copy of 2 July 2025 [A] at
  https://web.archive.org/web/20250702024424/https://www.journals.uchicago.edu/journals/jop/jrnl_rights
  (page last updated August 2, 2021; the press-wide version archived 15 July 2026 has the same wording)
  - **Preprints:** preacceptance versions may go to a noncommercial preprint or working-paper service, but the
    press urges caution: posting can compromise blind review, and may count as prior publication, "particularly
    if" the version is assigned a DOI, is reviewed, or carries the service's imprimatur. Disclose any posting to
    the editor, state the submission status, date, and journal on the preprint, and use CC BY-NC 4.0 or
    equivalent.
- **https://www.editorialmanager.com/jop** — Editorial Manager portal (reachable directly 2026-12-27; linked
  from the SPSA page).

## Data-access and replication policy

- **https://www.journals.uchicago.edu/journals/jop/data-replication** — archived copy of 2 July 2025 [A] at
  https://web.archive.org/web/20250702024222/https://www.journals.uchicago.edu/journals/jop/data-replication
  - acceptance is contingent on replicability, assessed by JOP replication analyst staff assigned at
    conditional acceptance; manuscripts that are not replicable are rejected;
  - **readme, dataset(s), codebook, and codes**, in a single .zip on the JOP Dataverse, public at publication;
    the Instructions also ask for a log of the replication run;
  - simulations: set a seed; where exact replication is impossible, at most 5 percent deviation;
  - **restricted data:** notify the editor **at initial submission** in the cover-letter window. Embargoes must
    be lifted before publication; confidential or proprietary data require code, readme, and log file.
- **https://dataverse.harvard.edu/dataverse/jop** — JOP Dataverse (recorded June 2026; the site refused an
  automated read on 2026-12-27).

## Owner, editors, and journal statistics

- **https://spsa.net/about-spsa/journal-of-politics/** (read directly 2026-12-27) — general-interest scope;
  University of Chicago Press since January 2015; team whose term began January 1, 2025: Co-Editors in Chief
  **Timothy Hellwig** and **Timothy P. Nokken**, with Amy Catalinac, Katja B. Kleinberg, Olga Shvetsova,
  **Anand Edward Sokhey**, Nicholas Tampio, and Julie Wronski.
- **https://www.journals.uchicago.edu/pb-assets/docs/journals/jop_annual_report_2025-1768935807467.pdf**
  (read directly 2026-12-27) — Annual Report for 2025, dated January 2026: four-year term; Alexander Wuttke is
  Registered Report Editor; Registered Reports permanently adopted June 2024; 1,340 submissions in 2025;
  summary rejects 41.4 percent; submission to first decision 45.1 days on average; backlog from acceptance to
  print about 21 months; Short Articles then described as 10 pages, with a committee reviewing the format.

## Operational notes for this pack

- State the length limit in **pages, not words**: 35 / 14 / 25 (Research, Short, Online Appendix).
- Do not promise a review clock; the annual-report averages are descriptive.
- Do not describe the Short Article as a "Letters" track.

## UNVERIFIED / verify-before-quoting

- **Short Article limit:** official pages disagree (14 on the Instructions and Short Article pages, 10 on the
  Style Guide, reviewer, and conditional-accept pages). The pack uses 14 because the two submission-facing pages
  say so and the January 2026 report still said 10, which suggests a later change; JOP does not state when or
  whether the limit changed; search renderings on 2026-12-28 still show both figures and no announcement. A paper of 10 pages or fewer satisfies every page; ask the editorial office
  before submitting anything between 10 and 14.
- **Items marked [A] only**, especially the "general guidance" wording on page limits.
- **Submission fee:** none is mentioned, but no page states outright that submission is free.
- **Preprints:** the Instructions are silent; the policy above is the press's general one, not JOP-specific.

## Machine-readable submission rules

Compiled from the prose above for tools/preflight.py; the prose is authoritative and python3 tools/venue_rules.py --check fails if the two disagree.

```json
{
  "schema": "ajs-preflight-rules/1",
  "venue": "The Journal of Politics",
  "verified": "2026-12-27",
  "rules": {
    "main_text_pages_max": {"value": 35, "soft": true, "source": "https://www.journals.uchicago.edu/journals/jop/instruct", "note": "Research Article; includes text, notes, references, tables and figures; double-spaced 12-point, one-inch margins. Described as guidance at submission, strictly enforced at acceptance (July 2025 archive). The Style Guide says initial submissions 'may not exceed' 35. Short Article 14 (some JOP pages still say 10)"},
    "page_limit_includes_references": {"value": true, "source": "https://www.journals.uchicago.edu/journals/jop/instruct"},
    "abstract_words_max": {"value": 150, "source": "https://web.archive.org/web/20250702024401/https://www.journals.uchicago.edu/journals/jop/instruct", "note": "single paragraph, no citations; July 2025 archive"},
    "keywords_min": {"value": 4, "source": "https://web.archive.org/web/20250702024401/https://www.journals.uchicago.edu/journals/jop/instruct", "note": "stated for the title and abstract page of accepted papers; July 2025 archive"},
    "keywords_max": {"value": 5, "source": "https://web.archive.org/web/20250702024401/https://www.journals.uchicago.edu/journals/jop/instruct", "note": "stated for the title and abstract page of accepted papers; July 2025 archive"},
    "review_mode": {"value": "double-blind", "source": "https://www.journals.uchicago.edu/journals/jop/instruct", "note": "strip acknowledgments and grant statements from the review version"},
    "conditional_statements": {"value": ["ai_use_disclosure", "ethics_approval"], "source": "https://www.journals.uchicago.edu/journals/jop/instruct", "note": "AI: any use (AI writing is barred), versions and dates, on the title/abstract page and in the questionnaire; ethics: if human participants are involved"},
    "submission_fee": {"value": null, "note": "no submission fee is mentioned in the Instructions (search rendering 2026-12-27; July 2025 archive), but none is expressly ruled out"},
    "apc": {"value": "optional gold open access USD 2,500 (CC BY-NC; CC BY costs more); green self-archiving free with 12-month embargo", "source": "https://www.journals.uchicago.edu/journals/jop/instruct"},
    "portal": {"value": "Editorial Manager (https://www.editorialmanager.com/jop)", "source": "https://www.editorialmanager.com/jop", "note": "new submissions closed December 16 to January 11"},
    "reference_style": {"value": "JOP Style Guide: author-date, generally Chicago, authors in full", "source": "https://www.journals.uchicago.edu/journals/jop/style"},
    "file_format": {"value": "Word, or LaTeX plus the PDF generated from it", "source": "https://web.archive.org/web/20250702024401/https://www.journals.uchicago.edu/journals/jop/instruct"},
    "supplement_policy": {"value": "separate anonymous 'Online Appendix' file, at most 25 pages, not counted in the 35", "source": "https://www.journals.uchicago.edu/journals/jop/instruct"},
    "data_code_policy": {"value": "acceptance contingent on in-house replication; readme, data, codebook and code in one .zip on the JOP Dataverse; flag restricted data to the editor at initial submission", "source": "https://web.archive.org/web/20250702024222/https://www.journals.uchicago.edu/journals/jop/data-replication"},
    "preprint_policy": {"value": "press-wide policy: preprints allowed on noncommercial services with caution (may compromise blind review; a DOI or review may make it prior publication); disclose any posting to the editor", "source": "https://web.archive.org/web/20250702024424/https://www.journals.uchicago.edu/journals/jop/jrnl_rights", "note": "archived July 2025; JOP's own Instructions do not address preprints"},
    "llm_policy": {"value": "AI may not write or rewrite text or generate arguments; disclose any other AI use with exact versions and dates on the title/abstract page and in the questionnaire's Additional Information field; AI limited to a research assistant's role; undisclosed use can mean rejection", "source": "https://www.journals.uchicago.edu/journals/jop/instruct"}
  }
}
```
