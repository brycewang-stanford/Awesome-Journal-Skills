# External Tools for Human Relations

What a paper for this journal actually calls on, by task. Most submissions here rest on fieldwork, interviews, texts or surveys, so the records of how you got from the material to the theory come first.

## Qualitative and critical work

| Tool or record | What to use it for |
|----------------|--------------------|
| Fieldwork log | Sites, dates, hours observed, who was interviewed, for how long and in what role. It feeds the informant and site table, and it answers "how deep was the immersion?" |
| Interview guide, with its versions | Shows which questions changed as the theory took shape. Keep it for the supplemental files |
| Coding software, or a coding spreadsheet | First-order codes in the informants' words, then second-order themes, then aggregate dimensions. Record who coded, when a code was split or merged, and how disagreements were settled |
| Data structure figure and quotation table | One row per construct, with quotations from several informants. Keep the few strongest quotations for the text and the corroborating ones for the table; see [`humrel-tables-figures`](../skills/humrel-tables-figures/SKILL.md) |
| Negative-case file | The people and episodes that do not fit, and what each one did to the argument |
| Timeline or event chart | For process papers: the order of events, the phases, and where one feeds back into another |
| Corpus list for critical or discourse studies | Every text analysed, its source and date, and the features you read for, so the reading can be followed |

## Survey and quantitative work

| Tool or record | What to use it for |
|----------------|--------------------|
| Codebook of scales and items | Wording, source, response format and reliability of each measure; the basis for the construct-validity section |
| Multilevel (mixed) model routine in Stata, R or another package | People nested in teams or organizations, whenever the theory crosses levels |
| Measurement model (confirmatory factor analysis) | Factor structure and discriminant validity before any structural result is read |
| [`code/`](code/) | Panel cleaning, difference-in-differences, instrument, robustness and table scripts, for the smaller number of papers here that make a causal claim |
| [`execution-with-mcp`](shared/empirical-methods/execution-with-mcp.md) | Runs and audits those estimates where StatsPAI or Stata is connected |

## Checks before submission

| Check | What it catches |
|-------|-----------------|
| Search of recent Human Relations issues | The cover letter must name the journal's papers that yours connects to. Search by the relationship you study (control, identity, care) as well as by occupation |
| Data transparency matrix | Needed when other papers use the same dataset: rows for variables or qualitative material, columns for papers |
| Anonymity sweep | Names, acknowledgements, links to outside websites, and field sites that can be recognized from a table |
| Word count with the right parts included | Abstract, endnotes, references and appendices count toward 13,000; tables and figures do not |
| Reference manager set to SAGE Harvard | Author-date citations, an alphabetical list, endnotes instead of footnotes |
| `tools/preflight.py` (repository root) | Compares the file with the journal's stated limits: `--venue human-relations-skills` |
| ScholarOne, https://mc.manuscriptcentral.com/hr | The submission site. The "Portal" link on the journal's own website is an editors' page |

Rules and dates are in [`official-source-map.md`](official-source-map.md).
