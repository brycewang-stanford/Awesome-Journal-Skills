# Journal of Management Information Systems Official Source Map

Primary source map for facts used in the JMIS skill pack. **Re-verified 2026-08-09.** Submission route, review mode, length and abstract limits, file and reference rules and the editor were **re-verified 2026-11-24** against the journal's own contributor page (jmis-web.org). The Taylor & Francis pages (journal home and instructions for authors) answer automated clients with HTTP 403 from this environment and have no Internet Archive capture of the instructions page, so they were not read on 2026-11-24. **Re-verified 2026-12-27:** the contributor page (read directly, unchanged), the T&F About page (Internet Archive snapshot of 2026-05-28) and the T&F AI policy (read directly). The T&F instructions page is still unread. Re-check editor names, fees, exact length limits, portal forms, data policies, and style details before relying on them. Items not confirmed from an official page are marked **待核实** in the skills.

## Official pages

- **https://www.tandfonline.com/journals/mmis20** — official page used to verify or re-check JMIS scope, submission, policy, or author guidance. Access date: 2026-06 (HTTP 403 to automated access on 2026-11-24).
- **https://www.tandfonline.com/action/authorSubmission?show=instructions&journalCode=mmis20** — official page used to verify or re-check JMIS scope, submission, policy, or author guidance. Access date: 2026-06 (HTTP 403 on 2026-11-24).
- **https://jmis-web.org/info-for-contributors** — official contributor page re-checked 2026-08-09 and **re-verified 2026-12-27** (live, curl); confirms Vladimir Zwass as Editor-in-Chief, email submission to `jmis@fdu.edu` with the subject line "JMIS Submission", **double-blind** review of a fully anonymized paper (self-references may stay in the reference list), MS Word or PDF, figures and tables at the end of the same file, a separate cover letter (affiliations, addresses, brief biographies, title page with author names, funding sources), an abstract of **up to 150 words** with no citations, a set of key words and phrases, 12-point double-spaced left-justified numbered pages, a complete manuscript of **no more than 50 pages**, an optional separate online appendix, survey instruments as a separate anonymized attachment, optional reviewer nominations, and an alphabetized reference list cited by number in square brackets (e.g., [9]; the original submission's list must be alphabetized, with the exact style adjusted if the paper is accepted, re-read 2026-12-28); authors receive 50 free e-prints.

- **https://www.tandfonline.com/journals/mmis20/about-this-journal** — read 2026-12-27 in the Internet Archive snapshot of 2026-05-28: hybrid journal in Taylor & Francis **Open Select**; open access "may" carry an Article Publishing Charge, with the amount only in T&F's APC finder; "If you choose not to publish open access in this journal, there is no APC"; accepted manuscripts may be posted at once under the Zero Embargo Green OA Policy; double-anonymized refereeing; Editor-in-Chief Vladimir Zwass; 4 issues a year; 72 days on average from acceptance to online publication, with no submission-to-decision time or acceptance rate shown.
- **https://taylorandfrancis.com/our-policies/ai-policy/** — Taylor & Francis AI policy, read 2026-12-27: articles must include a statement naming any generative AI tool and version, how it was used and why; AI tools cannot be authors; authors stay responsible for accuracy. It is publisher-wide; the JMIS contributor page has no AI rule of its own.

## Facts used in the skills

| Fact area | Source |
|-----------|--------|
| Journal scope: information systems, digital transformation, platforms, analytics, IT governance, and organizational impacts of technology | Official journal home / author instructions |
| Publisher / owner: Taylor & Francis | Official journal home |
| Submission route: email to the Editor-in-Chief (jmis@fdu.edu), not a portal | jmis-web.org contributor page |
| Sibling boundary: MIS Quarterly, Information Systems Research, Journal of the AIS, and Management Science | Inferred from journal scope and local repository taxonomy |
| digital platform | Official pages above; re-check live before submission |
| IT governance | Official pages above; re-check live before submission |
| analytics adoption | Official pages above; re-check live before submission |
| information systems theory | Official pages above; re-check live before submission |

## Verified on official pages (re-verified 2026-12-27)

- **Editor-in-Chief: Vladimir Zwass (Fairleigh Dickinson University)** — present EiC. (jmis-web.org / Taylor & Francis)
- Original submissions go by email to `jmis@fdu.edu` (subject "JMIS Submission") with the paper and a separate cover letter as attachments; review is double-blind; the abstract is at most 150 words with no citations, followed by key words and phrases; the complete manuscript may not exceed 50 pages, with figures and tables at the end of the same file; an intention to shorten later is not accepted as a justification. (jmis-web.org contributor page)
- Revisions follow the same rules and add the responses to reviewers in a single anonymous file; accepted papers are supplied in an editable format, preferably MS Word.
- Published by **Taylor & Francis** (print and online).

## Unverified / volatile items

- **Submission fee** — the contributor page does not state one, read 2026-12-27.
- **OA APC amount** — optional; the T&F About page gives no figure and points to the APC finder, read 2026-12-27. Look the amount up there after acceptance.
- **Turnaround and acceptance rate** — not stated on the contributor page or the T&F About page, read 2026-12-27.
- **Data and code policy** — not stated on the contributor page (read 2026-12-27); the T&F instructions page, where T&F journals state their data-sharing policy, returned HTTP 403, is not archived, and did not appear in a search of tandfonline.com. **待核实**.
- Exemplar articles must be verified in the official archive or DOI page before being cited as real examples.

## Machine-readable submission rules

Compiled from the prose above for tools/preflight.py; the prose is authoritative and python3 tools/venue_rules.py --check fails if the two disagree.

```json
{
  "schema": "ajs-preflight-rules/1",
  "venue": "Journal of Management Information Systems",
  "verified": "2026-12-27",
  "rules": {
    "main_text_pages_max": {"value": 50, "source": "https://jmis-web.org/info-for-contributors", "note": "the complete manuscript, with figures and tables at the end of the same file; 12-point, double-spaced"},
    "page_limit_includes_references": {"value": true, "source": "https://jmis-web.org/info-for-contributors", "note": "limit applies to the complete MS"},
    "abstract_words_max": {"value": 150, "source": "https://jmis-web.org/info-for-contributors", "note": "no citations in the abstract"},
    "keywords_required": {"value": true, "source": "https://jmis-web.org/info-for-contributors", "note": "a set of key words and phrases"},
    "review_mode": {"value": "double-blind", "source": "https://jmis-web.org/info-for-contributors", "note": "paper and file fully anonymized; self-references may stay in the reference list"},
    "cover_letter": {"value": "required", "source": "https://jmis-web.org/info-for-contributors", "note": "separate attachment with affiliations, contact details, brief bios, and the title page naming authors and funding sources"},
    "separate_upload_statements": {"value": ["funding"], "source": "https://jmis-web.org/info-for-contributors", "note": "funding sources acknowledged on the title page inside the cover letter, not in the anonymized paper"},
    "portal": {"value": "email to jmis@fdu.edu with subject 'JMIS Submission' (no web portal)", "source": "https://jmis-web.org/info-for-contributors"},
    "file_format": {"value": "MS Word or PDF; 12-point, double-spaced, left-justified, numbered pages; figures and tables at the end of the same file", "source": "https://jmis-web.org/info-for-contributors"},
    "reference_style": {"value": "alphabetized, numbered reference list cited by number in square brackets, e.g. [9]", "source": "https://jmis-web.org/info-for-contributors", "note": "an original submission must alphabetize the list; the exact style is adjusted if the paper is accepted"},
    "supplement_policy": {"value": "online appendix may be supplied as a separate file; survey instruments not in the paper go as a separate anonymized attachment", "source": "https://jmis-web.org/info-for-contributors"},
    "submission_fee": {"value": null, "note": "not stated on the contributor page, read 2026-12-27"},
    "apc": {"value": "optional open access (Taylor & Francis Open Select) may carry an APC; none on the subscription route", "source": "https://www.tandfonline.com/journals/mmis20/about-this-journal", "note": "no amount on the page; T&F gives it in its APC finder; read in the 2026-05-28 Internet Archive snapshot"},
    "llm_policy": {"value": "Taylor & Francis policy: AI tools cannot be authors; any generative AI use is acknowledged in the article with tool, version, how and why", "source": "https://taylorandfrancis.com/our-policies/ai-policy/", "note": "publisher-wide; the JMIS contributor page states no AI rule, read 2026-12-27"},
    "conditional_statements": {"value": ["ai_use_disclosure"], "source": "https://taylorandfrancis.com/our-policies/ai-policy/", "note": "only if generative AI was used"}
  }
}
```
