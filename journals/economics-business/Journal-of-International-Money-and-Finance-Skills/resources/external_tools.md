# External Tools for Journal of International Money and Finance

What a cross-border paper needs to have at hand, taken from the data, designs and checks the `jimf-*` skills discuss. Licensed data cannot be redistributed: post the code and the exact query instead. Check each provider's own terms.

## Data

| Tool or source | Use |
|----------------|-----|
| IMF International Financial Statistics and Balance of Payments | Macro series and official capital flows, mostly quarterly. Use these when the claim is about balance-of-payments flows, and say whether flows are gross or net |
| BIS banking and foreign-exchange statistics | Cross-border bank claims, for papers on international bank lending or the spillover of monetary policy through banks |
| EPFR fund flows (licensed) | High-frequency flows of investment funds. A leading indicator, not balance-of-payments flows; the text has to say so |
| Bloomberg, Datastream (licensed) | Exchange rates, sovereign CDS, bond yields. Record the field names and pull date so that another license holder can repeat the pull |
| Lane–Milesi-Ferretti external positions | Countries' foreign assets and liabilities, for exposure measured before the shock |
| IMF AREAER and the Chinn–Ito index | Capital-account openness, for interactions with a global shock and for sample splits |
| Ilzetzki–Reinhart–Rogoff classification | The exchange-rate regime a country actually follows. Use it to split pegs from floats; a regime declared on paper answers a different question |
| Bilateral dollar, NEER and REER series | Run the main result in both dollar and effective terms, to tell a dollar effect from an exchange-rate effect |
| Fed funds futures and overnight index swaps | Raw material for policy surprises in a narrow window around the announcement. Compare with US share prices to set aside announcements that carried news about the economy |
| VIX and an estimated global-factor series | Two stand-ins for the global financial cycle. Show the result with both; the VIX alone invites the objection that it is only a proxy |

## Estimation and checks

| Tool or source | Use |
|----------------|-----|
| Time fixed effects plus shock × prior exposure | The first answer to "this is the global financial cycle". Exposure must be dated before the shock |
| Two-way clustering, Driscoll–Kraay errors, wild cluster bootstrap (`boottest`) | Inference with few countries hit by common shocks. Two-way clustering and `boottest` are in [`08_robustness.do`](code/stata/08_robustness.do); the code folder has nothing for Driscoll–Kraay |
| `csdid`, `eventstudyinteract`, `bacondecomp` | Capital controls or regime changes adopted at different dates; see [`03_did_modern.do`](code/stata/03_did_modern.do). Comparison countries must face the same global conditions |
| Local projections | Impulse responses of spreads or exchange rates at the data's own frequency. The code folder has no script for them or for announcement windows, so write and document your own |
| Sample reruns: no 2008 crisis, no United States, one country out at a time | The checks a JIMF referee is likely to ask for first; keep them in the main text |

## Before submission

| Tool or source | Use |
|----------------|-----|
| Table of public and licensed series, with vintage and access route | Feeds the data statement and the online appendix; format in [`jimf-internet-appendix`](../skills/jimf-internet-appendix/SKILL.md) |
| Separate Highlights file | Required: 3 to 5 bullets of at most 85 characters, with "highlights" in the file name |
| `tools/preflight.py` with `--venue jimf-skills` (in a clone of this repository) | Checks the file against the limits in [`official-source-map.md`](official-source-map.md): abstract, keywords, citations and tables |
| Journal of International Economics, Journal of Monetary Economics, JMCB, Journal of Financial Economics | Search recent issues for the closest rival; if it sits there, ask again whether your cross-border margin is the subject |
