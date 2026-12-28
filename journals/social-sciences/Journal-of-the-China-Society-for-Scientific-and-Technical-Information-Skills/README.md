# 《情报学报》 · Journal of the China Society for Scientific and Technical Information (JCSSTI)

[简体中文](README.zh-CN.md) · [Research resources](resources/README.md) · [Official sources](resources/official-source-map.md) · [MIT](LICENSE)

A Chinese-language manuscript toolkit for information science. It asks what changed **between a record entering the corpus and a reader using it**. A better ranking need not save a reader time, and better entity linking need not make an institution more influential. The 12 skills help identify the missing evidence and narrow the claim when it cannot be supplied.

**Start with [jcssti-workflow](skills/jcssti-workflow/SKILL.md)** for a mixed question or open a specialist directly. Keep the pack together so relative links reach the source map, examples and optional execution guidance. Its plugin name is `jcssti-skills`. This is an independent contribution by [Wilson Sun](https://github.com/wilsonsun02), not an editorial service.

| Skill | What it checks |
| --- | --- |
| [jcssti-workflow](skills/jcssti-workflow/SKILL.md) | Choose the next check by the strongest claim at risk |
| [jcssti-fit](skills/jcssti-fit/SKILL.md) | Decide whether an NLP or management result addresses an information need |
| [jcssti-corpus](skills/jcssti-corpus/SKILL.md) | Rebuild as-of coverage, Chinese query variants and version mappings |
| [jcssti-retrieval](skills/jcssti-retrieval/SKILL.md) | Separate candidate recall, reranking, judgments and generated answers |
| [jcssti-knowledge-organization](skills/jcssti-knowledge-organization/SKILL.md) | Trace entity merges and vocabulary relations to evidence |
| [jcssti-bibliometrics](skills/jcssti-bibliometrics/SKILL.md) | Stress-test citation measures and ranking reversals across indexes |
| [jcssti-user-studies](skills/jcssti-user-studies/SKILL.md) | Distinguish reliance, task completion and verified correctness |
| [jcssti-intelligence-service](skills/jcssti-intelligence-service/SKILL.md) | Replay a monitoring list under a fixed human review budget |
| [jcssti-review-synthesis](skills/jcssti-review-synthesis/SKILL.md) | Compare constructs and identify studies that reuse evidence |
| [jcssti-figures](skills/jcssti-figures/SKILL.md) | Inspect the editable source archive, print dimensions and attribution |
| [jcssti-submission](skills/jcssti-submission/SKILL.md) | Review the JournalX template, declarations and unresolved rights terms |
| [jcssti-revision](skills/jcssti-revision/SKILL.md) | Follow changes through the tables, original figures, bilingual abstracts and proofs |

## Try two cases

- **“Did query rewriting actually return more relevant material?”** The [paired-ranking example](resources/worked-examples/retrieval.md) shows how a shared unjudged result cancels in a precision difference. From the pack root, run `python3 resources/code/precision_bounds.py resources/code/paired.json`. The synthetic macro difference is between −0.25 and 0. The [local tool](resources/code/README.md) does not measure recall or user time.
- **“Can I send the Word file with embedded pictures?”** The [file walkthrough](resources/worked-examples/submission.md) distinguishes the editable artwork archive from the manuscript and separates the author biography footnote from the bibliography.

The [published examples](resources/exemplars/library.md) are reading prompts, not mandatory citations. Recheck the current author portal before submission, especially if rights texts or file instructions differ. The pack does not submit manuscripts, grant permission to share restricted corpora, or determine legal rights.
