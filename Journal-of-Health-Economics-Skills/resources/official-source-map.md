# Journal of Health Economics Official Source Map

Primary source map for facts used in the JHE skill pack. Official pages **re-verified 2026-12-27**. Re-check editor names, fees, portal forms, data policies, and style details before relying on them. Items not confirmed from an official page are marked **待核实** in the skills.

## How the pages were read (2026-12-27)

The live ScienceDirect pages return HTTP 403 to automated reads, so each fact below comes from one of these:

- **Archive (home page), captured 2026-10-13:** https://web.archive.org/web/20261013073050/https://www.sciencedirect.com/journal/journal-of-health-economics
- **Archive (policy news), captured 2026-05-10:** https://web.archive.org/web/20260510181035/https://www.sciencedirect.com/journal/journal-of-health-economics/about/news/update-to-research-data-and-replication-requirements
- **Search-engine rendering** of the live Guide for Authors, https://www.sciencedirect.com/journal/journal-of-health-economics/publish/guide-for-authors (abstract, keywords, review model, appeals, competing-interests declaration, CRediT, Option C wording, references, AI declaration; undated renderings, Option C seen in several separate queries)
- **Archive (old Guide), captured 2023-12-30:** https://web.archive.org/web/20231230132253/https://www.sciencedirect.com/journal/journal-of-health-economics/publish/guide-for-authors — the newest archived Guide. Used only to show what is out of date.
- **Direct:** Editorial Manager entry, https://www.editorialmanager.com/jhlthec/default2.aspx

## Official pages

- **https://www.sciencedirect.com/journal/journal-of-health-economics** — journal home: scope, editors, APC, submission statistics.
- **https://www.sciencedirect.com/journal/journal-of-health-economics/publish/guide-for-authors** — Guide for Authors.
- **https://www.elsevier.com/journals/journal-of-health-economics/0167-6296/guide-for-authors** — older address of the same Guide (last archived 2023-10-10; not re-read on 2026-12-27).

## Verified facts

| Fact | How read |
|------|----------|
| Scope: value, production, or distribution of health or healthcare; results must matter outside narrow geographic boundaries | home archive 2026-10-13 |
| Not normally published: opinion pieces, (systematic) reviews, cost-of-illness studies, routine cost-effectiveness/efficiency/discrete-choice applications, time-series analyses, epidemiology without economics | home archive 2026-10-13 |
| **Papers of any length**; short papers encouraged; no separate short-paper channel | home archive 2026-10-13 |
| About 1,200 submissions a year; about 6% published; about 75% desk-rejected; "There is no process to appeal a reject decision"; a rejected paper cannot be resubmitted unless the decision letter sets conditions | home archive 2026-10-13 |
| Review: **single anonymized**; typically at least two reviewers | search rendering; same in the 2023 Guide |
| **Appeals: the official texts conflict.** The aims and scope (row above) say there is no appeal. The Guide's peer-review section says authors may submit one formal appeal per submission under Elsevier's Appeal Policy | search rendering |
| Abstract: concise, factual, at most **250 words** | search rendering |
| **1 to 7** English keywords required | search rendering (the 2023 Guide said a maximum of 6) |
| **Data policy strengthened 6 May 2026:** Option C applies; all submissions must include a **Data Availability Statement**; on acceptance, authors of empirical papers must provide a **replication package** with code (always) and data (unless restricted, with the reason stated) | news archive 2026-05-10; Option C also in search rendering |
| Generative-AI use in manuscript preparation must be declared at submission; AI cannot be an author | search rendering |
| Competing interests: Elsevier's declarations tool must always be completed ("I have nothing to declare" if none) and the resulting Word file uploaded with the submission | search rendering |
| CRediT author contributions required from the corresponding author; where they go is not stated in the text read | search rendering |
| References: any consistent style at submission | search rendering |
| Open-access APC: **USD 4,240** excluding taxes; subscription route has no publication fee | home archive 2026-10-13 (the Insights page still renders USD 4,060) |
| Portal: Editorial Manager, code `jhlthec` | home archive; opened directly |

The search rendering of the Guide still says a data statement is "encouraged" at submission. The dated May 2026 announcement says it is mandatory; follow the announcement.

## Editors (home page captured 2026-10-13)

JHE lists a team of **Editors**, not a single Editor-in-Chief: L. Agha (Harvard Medical School), N. M. Daysal (Copenhagen), H. Fang (Pennsylvania), T. Gross (Boston University), A. J. Hollingsworth (Ohio State), T. Layton (Virginia), T. Molina (Hawai'i at Mānoa), O. A. O'Donnell (Erasmus Rotterdam), M. Polyakova (Stanford), O. R. Straume (Minho), J. Yi (Peking), D. Zeltzer (UC Berkeley). The roster this map recorded on 2026-06-22 (Alsan, Anderson, Balsa, Bundorf, Carpenter, Cawley, and others) was out of date; of those names only O'Donnell is still listed.

## Inferred, not official

Sibling boundary (American Journal of Health Economics, Journal of Public Economics, Health Economics, AEJ: Economic Policy) is inferred from journal scope and the local repository taxonomy.

## Unverified / volatile items

- **Highlights:** the 2023 Guide made them mandatory (3 to 5 bullets, 85 characters each). The current rule could not be read: **待核实** (tried 2026-12-27: six searches restricted to sciencedirect.com and elsevier.com; live page HTTP 403; no archive copy newer than 2023-12).
- **JEL codes:** the 2023 Guide asked for up to 6. Current rule could not be read: **待核实** (same attempts).
- **Length advice:** the 2023 Guide advised 8,000 words of body text and 10 exhibits. Current pages say papers of any length; the current Guide text read repeats "papers of any length" and showed no word figure, but its article-length section was not reached: **待核实**.
- **Submission fee:** none is mentioned in the pages read; the live Guide could not be opened to confirm.
- **Significance stars:** neither the full [2023 Guide](https://web.archive.org/web/20231230132253/https://www.sciencedirect.com/journal/journal-of-health-economics/publish/guide-for-authors) nor the current Guide's tables section (search rendering, 2026-12-27) states a rule.
- Exemplar articles must be verified in the official archive or DOI page before being cited as real examples.

## Machine-readable submission rules

Compiled from the prose above for tools/preflight.py; the prose is authoritative and python3 tools/venue_rules.py --check fails if the two disagree.

```json
{
  "schema": "ajs-preflight-rules/1",
  "venue": "Journal of Health Economics",
  "verified": "2026-12-27",
  "rules": {
    "review_mode": {"value": "single-blind", "source": "https://www.sciencedirect.com/journal/journal-of-health-economics/publish/guide-for-authors", "note": "'single anonymized'; suitable papers typically go to at least two reviewers; read via search-engine rendering of the live Guide (page itself HTTP 403)"},
    "abstract_words_max": {"value": 250, "source": "https://www.sciencedirect.com/journal/journal-of-health-economics/publish/guide-for-authors", "note": "read via search-engine rendering of the live Guide (page itself HTTP 403)"},
    "keywords_required": {"value": true, "source": "https://www.sciencedirect.com/journal/journal-of-health-economics/publish/guide-for-authors"},
    "keywords_min": {"value": 1, "source": "https://www.sciencedirect.com/journal/journal-of-health-economics/publish/guide-for-authors"},
    "keywords_max": {"value": 7, "source": "https://www.sciencedirect.com/journal/journal-of-health-economics/publish/guide-for-authors", "note": "English keywords; read via search-engine rendering of the live Guide (page itself HTTP 403)"},
    "separate_upload_statements": {"value": ["data_availability", "conflict_of_interest"], "source": "https://web.archive.org/web/20260510181035/https://www.sciencedirect.com/journal/journal-of-health-economics/about/news/update-to-research-data-and-replication-requirements", "note": "every submission must include a Data Availability Statement (policy of 6 May 2026); the announcement does not say where it goes, and the Guide (search rendering) describes stating data availability during the submission process. Competing interests: Word file from the Elsevier declarations tool, always required (Guide, search rendering)"},
    "conditional_statements": {"value": ["ai_use_disclosure"], "source": "https://www.sciencedirect.com/journal/journal-of-health-economics/publish/guide-for-authors", "note": "only if AI tools were used in manuscript preparation (basic grammar/spelling tools exempt)"},
    "data_code_policy": {"value": "Option C: deposit data and cite/link it, or state why it cannot be shared; Data Availability Statement at submission; replication package on acceptance for empirical papers, with code always and data where permitted", "source": "https://web.archive.org/web/20260510181035/https://www.sciencedirect.com/journal/journal-of-health-economics/about/news/update-to-research-data-and-replication-requirements"},
    "apc": {"value": "optional open access: USD 4,240 excluding taxes (home page captured 2026-10-13)", "source": "https://web.archive.org/web/20261013073050/https://www.sciencedirect.com/journal/journal-of-health-economics"},
    "portal": {"value": "Elsevier Editorial Manager (https://www.editorialmanager.com/jhlthec/)", "source": "https://www.editorialmanager.com/jhlthec/default2.aspx"},
    "reference_style": {"value": "any consistent style at submission; the journal style is applied at proof stage", "source": "https://www.sciencedirect.com/journal/journal-of-health-economics/publish/guide-for-authors", "note": "read via search-engine rendering of the live Guide (page itself HTTP 403)"},
    "llm_policy": {"value": "declare AI use in manuscript preparation when submitting; AI tools cannot be authors; basic grammar/spelling tools exempt", "source": "https://www.sciencedirect.com/journal/journal-of-health-economics/publish/guide-for-authors", "note": "read via search-engine rendering of the live Guide (page itself HTTP 403)"},
    "main_text_words_max": {"value": null, "note": "no limit: the aims and scope (captured 2026-10-13) say 'We publish papers of any length'. The 2023 Guide advised 8,000 words of body text; that advice was not found in the current text"},
    "exhibits_max": {"value": null, "note": "the 2023 Guide recommended at most 10 tables and figures; the current Guide section could not be read"},
    "jel_codes_required": {"value": null, "note": "could not be checked: the current Guide page is unreadable (HTTP 403) and this section did not surface in search renderings; the 2023 Guide asked for up to 6 codes"},
    "submission_fee": {"value": null, "note": "no submission fee is mentioned in any official page read on 2026-12-27; the live Guide itself could not be opened to confirm there is none"}
  }
}
```
