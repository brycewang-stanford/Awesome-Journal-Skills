# External Tools for Journal of Management Studies

JMS papers come in two main kinds, so the lists are separate. Nothing here is required by the journal unless the row says so; official rules are in [`official-source-map.md`](official-source-map.md).

## Qualitative and process papers

| Tool or source | Use it to |
|----------------|-----------|
| Case and informant log | Record each case's reason for selection, and every interview, observation day and document with its date. The counts go straight into the methods section and the case/informant table |
| Codebook with version dates | Keep the steps from first-order codes to second-order themes to aggregate dimensions, so that the data-structure figure can be traced back |
| Quotation bank with anonymous informant codes | Fill the representative-quotes table: one or more quotations per theme, spread across cases, none that reveals a site or person |
| Dated event list for each case | Bracket phases in a longitudinal study and look for what moved the case from one phase to the next |
| Memos on surprises and negative cases | Show how an unexpected observation changed the model, which is the visible abduction `jms-data-analysis` asks for |
| Member checks and a second coder, where they fit | Give the trustworthiness paragraph something concrete to report |

## Quantitative papers

| Tool or source | Use it to |
|----------------|-----------|
| Multi-wave or multi-source survey plan | Separate predictor from outcome in time or by respondent, before anyone asks about common-method bias; a Harman test afterwards is not enough |
| SEM software with a confirmatory factor analysis | Report loadings, AVE, composite reliability and discriminant validity ahead of the structural paths |
| ICC and r_wg | Justify moving individual answers up to team or firm level |
| Bootstrap for indirect effects; simple-slopes plot | Test mediation with a confidence interval and show the form of each hypothesised interaction |
| Stata scripts [`03_did_modern.do`](code/stata/03_did_modern.do), [`04_iv.do`](code/stata/04_iv.do), [`08_robustness.do`](code/stata/08_robustness.do) | Handle endogeneity in archival panels. The kit has no SEM, multilevel or qualitative code |
| StatsPAI tools listed in [`execution-with-mcp.md`](shared/empirical-methods/execution-with-mcp.md) | Run `audit_result` on a fitted panel, IV or experimental model to see which checks are missing |

## Every JMS paper

| Tool or source | Use it to |
|----------------|-----------|
| [JMS on Wiley Online Library](https://onlinelibrary.wiley.com/journal/14676486) | Find the JMS papers whose debate you join; the required cover letter must say how you contribute to them |
| [Manuscript Preparation Guidelines](https://journalofmanagementstudies.ac.uk/publish/author-guidance/manuscript-preparation-guidelines/) | Check the JMS author–date format, endnotes, Roman-numeral tables and alphabetical keywords |
| Word count of the whole file | Count tables, figures and references: the typical 10,000–13,000 words include them |
| Log of AI use | Record tool, purpose and section as you go. JMS wants AI use declared in the manuscript and the cover letter, copy-editing included |
| `python3 tools/preflight.py paper.docx --venue jms-skills` (from the repository root) | Catch over-long abstracts, missing keywords and placeholders before ScholarOne |
| [`exemplars/library.md`](exemplars/library.md) | See five JMS papers whose bibliographic details have been checked, among them Weick on sensemaking in crises |
