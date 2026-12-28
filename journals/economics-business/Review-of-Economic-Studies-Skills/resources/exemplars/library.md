# REStud Exemplars Library (method × topic)

> **Verified via web search, access date 2026-06-07; bibliographic records rechecked against Crossref,
> the AEA site and RePEc on 2026-12-28.** Every paper below was checked against
> Oxford Academic's REStud article pages (`academic.oup.com/restud/...`) and/or the RePEc `oup/restud`
> series to confirm it actually appeared in *The Review of Economic Studies* — **not** a sibling venue
> (Review of Economics and Statistics / Review of Economic Dynamics / Quarterly Journal of Economics /
> Econometrica / AER / JPE). Year and volume(issue):pages are recorded. Papers that could not be fully
> verified as REStud were **omitted** — this is deliberately a short, clean list rather than a long,
> uncertain one (6 verified beats 15 guessed).
>
> **Use principle (zero hallucination):** this file gives **design positioning only**. It does not
> reproduce or invent coefficients, proofs, or specific findings — read the original on Oxford Academic
> before citing any number or claim. For REStud-specific policy, scope, and house citation style, see
> [`../official-source-map.md`](../official-source-map.md).

---

## How to use this library

Pick the row whose **method × question** is closest to yours, then study how that paper makes **one
clean original contribution** read well to **both a theorist and an applied economist** — the REStud bar
(see [`../../skills/restud-topic-selection/SKILL.md`](../../skills/restud-topic-selection/SKILL.md) and
[`../../skills/restud-writing-style/SKILL.md`](../../skills/restud-writing-style/SKILL.md)). REStud
weights theory and applied work equally, so the list spans pure theory, econometric method, and
empirical/field work. For each, ask the self-check before claiming your paper is "REStud-shaped."

---

## By method

### Mechanism-design theory that reframes a policy problem (microeconomic theory)

- **Mirrlees, "An Exploration in the Theory of Optimum Income Taxation," REStud 1971, 38(2):175–208.**
  Verified: `academic.oup.com/restud/article-abstract/38/2/175/1527903`.
  - **Why it is an exemplar:** a single tractable framework turns "how much should the top rate be?" into
    a solvable trade-off between equality and efficiency under private information — the prototypical
    REStud "new model that reorganizes a whole literature."
  - **Self-check:** does your model deliver an economic insight others did not have, statable cleanly,
    rather than add machinery to a known result?

### Contract / incentive theory under asymmetric information (microeconomic theory)

- **Stiglitz, "Incentives and Risk Sharing in Sharecropping," REStud 1974, 41(2):219–255.**
  Verified: `doi.org/10.2307/2296714`.
  - **Why it is an exemplar:** explains a centuries-old institution (sharecropping) as the equilibrium
    compromise between risk-sharing and incentives — a small model whose lesson travels to labor, credit,
    and the theory of the firm. See [`../../skills/restud-theory-model/SKILL.md`](../../skills/restud-theory-model/SKILL.md).
  - **Self-check:** can your mechanism explain a real institution a non-specialist already recognizes,
    in one paragraph?

### Dynamic-panel econometric method (methodology)

- **Arellano & Bond, "Some Tests of Specification for Panel Data: Monte Carlo Evidence and an Application
  to Employment Equations," REStud 1991, 58(2):277–297.**
  Verified: `academic.oup.com/restud/article-abstract/58/2/277/1563354`.
  - **Why it is an exemplar:** a GMM estimator + specification tests for dynamic panels, demonstrated on
    Monte Carlo *and* real employment data — REStud publishes method when it becomes a field-wide tool
    (this is the "Arellano–Bond estimator"). Pairs with the panel/IV machinery in [`../code/`](../code/).
  - **Self-check:** is your method a general tool others will reuse, validated by simulation and a real
    application, not a one-off trick for one dataset?

### Growth/inequality theory with a sharp macro implication (macroeconomic theory)

- **Galor & Zeira, "Income Distribution and Macroeconomics," REStud 1993, 60(1):35–52.**
  Verified: `academic.oup.com/restud/article-abstract/60/1/35/1576085`.
  - **Why it is an exemplar:** with credit-market imperfections and indivisible human-capital investment,
    the *initial wealth distribution* moves long-run output — a clean model that made distribution a
    first-order macro variable, not a second-order concern.
  - **Self-check:** does your model turn a variable the field treated as a footnote into the driver of an
    aggregate the whole field cares about?

### Unified theory + empirics on long-run development (growth / economic history)

- **Galor, Moav & Vollrath, "Inequality in Landownership, the Emergence of Human-Capital Promoting
  Institutions, and the Great Divergence," REStud 2009, 76(1):143–179.**
  Verified: `academic.oup.com/restud/article-abstract/76/1/143/1574777`.
  - **Why it is an exemplar:** a micro-founded model predicts that land-inequality delayed public
    schooling and thus industrialization, and the prediction is taken to early-20th-century U.S. data —
    theory and applied evidence carried in one paper, the REStud balance made literal.
  - **Self-check:** does your theory make a falsifiable prediction you then confront with data, rather
    than calibrate to fit?

### Randomized field experiment with a mechanism (development / applied micro)

- **Feigenberg, Field & Pande, "The Economic Returns to Social Interaction: Experimental Evidence from
  Microfinance," REStud 2013, 80(4):1459–1483.**
  Verified: `academic.oup.com/restud/article/80/4/1459/1582821`.
  - **Why it is an exemplar:** randomizing microfinance group meeting *frequency* isolates social
    interaction as a causal channel for lower default — a design where the randomization cleanly
    identifies a mechanism, not just an average effect. See
    [`../../skills/restud-identification/SKILL.md`](../../skills/restud-identification/SKILL.md).
  - **Self-check:** does your experiment manipulate the *mechanism* itself, so the result identifies
    *why*, not only *whether*?

---

## By topic (each cell is a verified REStud paper above)

| Topic | Verified REStud exemplar | Year / vol(issue):pp | Method |
| --- | --- | --- | --- |
| Optimal taxation / public economics | Mirrlees, "Optimum Income Taxation" | 1971, 38(2):175–208 | Mechanism-design theory |
| Contracts & agrarian institutions | Stiglitz, "Incentives and Risk Sharing in Sharecropping" | 1974, 41(2):219–255 | Incentive theory |
| Panel-data econometrics | Arellano & Bond, "Some Tests of Specification for Panel Data" | 1991, 58(2):277–297 | Dynamic-panel GMM method |
| Inequality & macroeconomics | Galor & Zeira, "Income Distribution and Macroeconomics" | 1993, 60(1):35–52 | Growth/inequality theory |
| Long-run development / divergence | Galor, Moav & Vollrath, "Inequality in Landownership … Great Divergence" | 2009, 76(1):143–179 | Theory + empirics |
| Microfinance / development | Feigenberg, Field & Pande, "Economic Returns to Social Interaction" | 2013, 80(4):1459–1483 | Field experiment |

---

## Omitted for sibling-venue risk or lack of full verification (do NOT attribute to REStud)

To keep the list zero-hallucination, the following famous papers were **checked and excluded** because web
search placed them in a *sibling* venue, not REStud. They are listed only as guardrails against the
easy misattribution this pack warns about:

- **Aghion & Howitt, "A Model of Growth Through Creative Destruction" (1992)** — *Econometrica* 60(2):323–351, **not REStud**.
- **Dell, "The Persistent Effects of Peru's Mining Mita" (2010)** — *Econometrica* 78(6):1863–1903, **not REStud**.
- **Imbens & Angrist, "Identification and Estimation of Local Average Treatment Effects" (1994)** — *Econometrica* 62(2):467–475, **not REStud**.
- **Miguel & Kremer, "Worms …" (2004)** — *Econometrica* 72(1):159–217, **not REStud**.
- **Helpman, Melitz & Rubinstein, "Estimating Trade Flows …" (2008)** — *Quarterly Journal of Economics* 123(2):441–487, **not REStud** (a 2007 NBER working-paper version circulated, which invites confusion).
- **Banerjee & Duflo, "The Economic Lives of the Poor" (2007)** — *Journal of Economic Perspectives* 21(1):141–168, **not REStud**.
- **Nunn & Wantchekon, "The Slave Trade and the Origins of Mistrust in Africa" (2011)** — *American Economic Review* 101(7):3221–3252, **not REStud**.
- **Olken, "Monitoring Corruption …" (2007)** — *Journal of Political Economy* 115(2):200–249, **not REStud**.
- **Angrist, "Lifetime Earnings and the Vietnam Era Draft Lottery" (1990)** — *American Economic Review* 80(3):313–336, **not REStud**.
- **Burgess & Pande, "Do Rural Banks Matter? …" (2005)** — *American Economic Review* 95(3):780–795, **not REStud**.

Before adding any new paper to this library, confirm it on `academic.oup.com/restud` (article page with
volume/issue) — **not** on a working-paper or aggregator page, which do not establish the journal of
record — and update the access-date header. When in doubt, omit.
