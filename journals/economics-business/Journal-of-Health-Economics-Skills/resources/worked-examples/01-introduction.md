# Worked Example: Reframing an Introduction for Journal of Health Economics

The paper, the insurer and every number below are invented. No real program is described, and no reference is given because none would be real. In your own introduction, engage the main findings on insurance and provider incentives that your referees will have in mind.

**The paper.** A national insurer requires doctors to obtain approval before ordering a knee MRI. In 2017 it freed doctors from the rule if at least 90% of their requests over the previous two years had been approved. The authors compare doctors on either side of the 90% line, using claims data for doctors with at least 50 requests.

## Before

> Rising healthcare expenditure is a challenge for governments around the world. Prior authorization is widely used to control costs, but its effects are debated. In this paper, we use a large administrative claims database and a regression discontinuity design to evaluate the effect of prior authorization on healthcare utilization. We find that removing prior authorization significantly increases MRI use. The results are robust to different bandwidths and polynomial orders. Our study suggests that prior authorization is effective in improving efficiency, with important implications for policymakers.

## Diagnosis

- **The institution is missing.** Who was freed, on what basis, and could they have arranged it? The credibility of the cutoff rests on this, and [`jhe-writing-style`](../../skills/jhe-writing-style/SKILL.md) wants it early.
- **More scans are read as evidence about efficiency.** Whether the rule helps depends on what the extra scans find. [`jhe-identification`](../../skills/jhe-identification/SKILL.md) warns against carrying an effect on use over to welfare.
- **No numbers.** The draft gives neither the baseline nor the change.
- **The estimate is local, and the draft does not say so.** Doctors at the line have nine in ten requests approved. They say little about doctors with a 60% approval rate.
- **The question sounds like cost control in general.** The health-economics question is about a provider rule: what does an insurer learn, or lose, by reviewing the requests of doctors it nearly always approves?

## After

> Insurers often make doctors ask before they order an expensive scan. The rule is meant to stop scans that change nothing, but it also spends time and money on requests that are nearly always granted. In 2017 a national insurer exempted doctors from asking before a knee MRI if at least 90% of their requests had been approved over the previous two years. It announced the line after those two years had closed, so no doctor could work towards it. We compare the patients of doctors just above and just below the line, keeping each patient with the doctor he or she was registered with before the announcement.
>
> Doctors who no longer have to ask order more scans: 26.0 per 100 knee patients instead of 23.0, an increase of 3.0 (95% CI 1.6 to 4.4). The extra scans turn up little. The number followed by a change of treatment within 90 days is 7.0 instead of 6.9 (a difference of 0.1, 95% CI −0.5 to 0.7). Under the rule, three scans in ten changed the treatment. Had the added scans been as useful, the number would have risen by 0.9, which the interval excludes; the point estimates imply about one in thirty. Patients also wait 6.5 days less, from a mean of 17. For the insurer and the doctors together, the exemption roughly breaks even: it saves about $1,150 in reviews per 100 patients and adds $900 in scans, or $1,320 at the top of the interval. That is a statement about budgets and not about welfare, since it puts no value on an earlier diagnosis or on a false alarm. It also holds only near the line, for doctors whose requests were almost always approved. For them the review does what it is meant to do, but it costs about as much as it saves and makes patients wait. Our results do not tell an insurer what would happen if it dropped the rule for everyone.

## What changed and why

The first paragraph gives the rule and the two facts that make the cutoff believable: the line was announced late, and patients were assigned to doctors beforehand. The second adds a baseline to every effect and asks what the extra scans were worth, which is the question a health economist would raise next. The arithmetic can be checked from two costs the paper would report, $45 for a review and $300 for a scan. At a 90% approval rate, 23 scans mean about 25.6 requests, or $1,150; 3.0 scans cost $900 and 4.4 cost $1,320. A zero effect on treatment would prove little by itself, so the text says what size of effect the interval rules out. The closing sentences keep the claim at the cutoff.

Approval rates bunch at round shares, so the paper still needs a density test, a version without doctors at exactly 90%, and robust bias-corrected intervals clustered by doctor. The claims data also call for a Data Availability Statement that says who holds them and how to apply.

## Skill links

- [`../../skills/jhe-topic-selection/SKILL.md`](../../skills/jhe-topic-selection/SKILL.md)
- [`../../skills/jhe-writing-style/SKILL.md`](../../skills/jhe-writing-style/SKILL.md)
- [`../../skills/jhe-identification/SKILL.md`](../../skills/jhe-identification/SKILL.md)
- [`../../skills/jhe-literature-positioning/SKILL.md`](../../skills/jhe-literature-positioning/SKILL.md)
- [`../../skills/jhe-replication-package/SKILL.md`](../../skills/jhe-replication-package/SKILL.md)
- [`../shared/empirical-methods/reporting-standards.md`](../shared/empirical-methods/reporting-standards.md)
