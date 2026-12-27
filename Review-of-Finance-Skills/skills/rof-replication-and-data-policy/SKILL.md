---
name: rof-replication-and-data-policy
description: Use when preparing the Review of Finance (RoF) replication package — code, data, pseudo-datasets for proprietary sources such as Datastream or Bankscope, log files, the Data Availability Statement, dataset citations, cover-letter exception requests at initial submission, and deposit in the Review of Finance Dataverse, since the journal's code-sharing policy holds publication until the package is approved.
---

# Review of Finance Replication And Data Policy

Use this before submission and after acceptance. Reopen the current RoF code-sharing and
data-availability policy before final packaging.

## Package checklist

- Prepare replication programs with comments, software names, versions, package dependencies,
  and execution order.
- Provide the actual data when non-proprietary (the policy encourages this). If you do not provide
  the data, a pseudo-dataset plus the log files from the run on the actual data is required.
- Draft a Data Availability Statement and formatted dataset citations.
- Request any exception in the cover letter at initial submission; it cannot be granted later, and
  it is granted only in rare cases.
- Expect publication to wait until the package is submitted to the Review of Finance Dataverse and
  approved by RoF.
- The package is requested only after acceptance; it is then published in the Review of Finance
  Dataverse with a permanent DOI (policy updated 30 October 2026).

## RoF replication packet

Build the packet around editorial risk:

- `README` states execution order, software, package versions, expected runtime, and output locations.
- `data_manifest` names every raw, intermediate, pseudo, and restricted dataset, with access status.
- `run_all` recreates each table, figure, and appendix exhibit or clearly marks non-runnable restricted
  steps.
- `logs` prove that the submitted outputs were generated from the submitted programs.
- `DAS` and dataset citations match the manuscript, cover letter, and supplementary files.

For proprietary data, the pseudo-dataset is not decoration. It should let the editor see variable names,
file structure, merge keys, and code flow, while logs or other evidence document the confidential run.
Request exceptions at initial submission; the policy does not allow later requests.

## Dataverse package blueprint

```text
rof_replication/
  README.md            run order, software + versions, runtime, output map
  data/raw/            non-proprietary inputs only, with dataset citations
  data/pseudo/         simulated rows mirroring restricted files (schema-true)
  code/01_build        cleaning: return screens, merges, winsorizing
  code/02_main         every body table and figure, numbered as in the paper
  code/03_appendix     internet-appendix exhibits
  logs/                full execution logs from the confidential run
  output/              regenerated exhibits, traceable to the submitted PDF
```

## Finance-data shipping reality

| Source | Ships in the package? | What ships instead |
|---|---|---|
| CRSP / Compustat (WRDS) | No — licensed | exact query, extraction date, variable list, pseudo-rows |
| Datastream / Refinitiv | No | request scripts, screen list incl. dead-stock handling, pseudo-data |
| Bankscope / Orbis (BvD) | No; vintages also vanish | vintage date, consolidation filters, ID list if the license allows |
| ECB SDW / Eurostat | Usually yes | series codes plus download date, or the snapshot itself |
| Hand-collected (filings, prospectuses) | Yes — expected | the dataset plus the collection protocol |
| Proprietary (exchange, supervisor, bank) | No | pseudo-dataset, logs, access procedure; an exception request in the cover letter only if the code, pseudo-data, or logs cannot be supplied |

Confirm the current shipping rules for each source against the journal's current author
guidelines and your own license terms before promising anything in the DAS.

## Vintage and version control

- BvD products overwrite history: pin the Orbis/Bankscope vintage in the README and store
  per-table row counts so the editor's office can audit drift in any re-pull.
- WRDS tables are backfilled; record extraction dates next to every query.
- Pin software environments (Stata version plus ado dates, renv or requirements files);
  the expectation behind RoF's policy is that the editorial side can execute the package,
  not reverse-engineer it.

## Pre-acceptance dry run

- Clone the package to a clean machine or container and run only what the README says —
  no tribal knowledge allowed.
- Trace every number in the submitted PDF to a line in `output/`; anything untraceable is
  either a stale exhibit or a missing script.
- Run the pseudo-data through the full code path: identical merge keys, variable types,
  and column order, so structure errors surface before the editor finds them.
- Reconcile four documents — manuscript DAS, cover letter, README, dataset citations
  (the policy's format: [dataset] Authors, Year, Title, Publisher, Identifier) — into one consistent story.

## Worked exception case

Illustrative. A microstructure paper combines proprietary order-book data from a European
exchange with licensed Datastream prices. The packet ships: complete code; a pseudo
order-book with the true schema and fabricated quantities; logs from the confidential run;
Datastream request scripts; and a DAS routing readers to the exchange's access procedure.
That meets the policy without an exception. If the exchange also delays release of the code,
a cover-letter paragraph requests that exception at initial submission — the only stage RoF
allows — citing the restriction. Publication then waits only
on packet verification, not a post-acceptance scramble. Verify the exact exception
mechanics against the journal's current author guidelines.

## Output format

```text
[Replication status] ready / needs fixes / exception needed
[Data status] public / proprietary / restricted / simulated
[Code status] complete / missing pieces / undocumented
[DAS] <draft or missing>
[Publication risk] <low/medium/high>
```
