# Worked Example: Reframing an Introduction for Journal of International Money and Finance

**Everything here is invented:** the paper, the data, the sample and every number. Nothing below is evidence about real sovereign bonds. The example shows how to rewrite an opening, not what the answer is.

**The invented paper.** Do US monetary policy surprises raise sovereign risk more where more foreign-currency debt is about to fall due? The data are five-year credit default swap (CDS) spreads for 34 emerging economies around scheduled US policy announcements, 2004 to 2023, matched to bond-by-bond redemption schedules.

## Before

> Sovereign risk has attracted considerable attention from academics and policymakers since the global financial crisis. A large literature studies the determinants of sovereign spreads, but the role of debt structure remains underexplored. In this paper we use a panel of 34 emerging economies and find that foreign-currency debt is positively and significantly associated with CDS spreads, especially when US interest rates rise. The results are robust to a wide range of controls and alternative specifications. Our findings have important implications for policymakers in emerging markets.

## Diagnosis

- **The international mechanism is missing.** US rates appear as a condition at the end of a sentence. JIMF needs the cross-border shock and the channel (refinancing in foreign currency) in the first lines (`jimf-topic-selection`).
- **The claim is a correlation that a referee can explain twice.** Weak governments borrow in foreign currency and also pay high spreads; and everything moves with the global financial cycle. The paragraph answers neither point (`jimf-identification`).
- **"Foreign-currency debt" is not pinned down.** A stock, a share or the amount due next year would give different papers (`jimf-empirical-design`).
- **No number, no units.** "Positively and significantly" tells a central-bank reader nothing (`jimf-writing-style`).
- **"Underexplored" is not a contribution.** The gap has to be a step past two or three named papers (`jimf-literature-positioning`).

## After

> When the United States tightens monetary policy, sovereign spreads rise across emerging markets, but by very different amounts. We show that part of the difference is fixed years earlier, by the dates on which foreign-currency bonds fall due. A surprise US tightening of 25 basis points raises a country's five-year CDS spread by 3.2 basis points more (s.e. 1.1) for each additional percentage point of GDP in foreign-currency redemptions due over the next twelve months. Between a country at the 25th percentile of redemptions (0.6 percent of GDP) and one at the 75th (2.8 percent), that is a gap of 7 basis points. Redemptions in local currency show no such pattern (0.3, s.e. 0.9; the difference between the two is 2.9, s.e. 1.3). The pressure comes from refinancing in foreign currency, not from refinancing as such.
>
> Two objections come first. Governments with heavy redemptions may simply be weak borrowers, and spreads everywhere follow the global financial cycle. We therefore count only bonds issued at least three years before the announcement, so that a government that has just been forced into short maturities does not look exposed for that reason. Announcement fixed effects absorb whatever is common to all 34 countries, so the estimate compares countries with more and with less falling due at the same announcement. We measure the surprise in a 30-minute window and keep the 112 announcements at which US share prices moved against it, setting aside those that may have carried news about the economy. The estimate is 3.0 (s.e. 1.2) when the surprise is also interacted with each country's total public debt, reserves and credit rating at the end of the previous year, and 2.9 (s.e. 1.2) without 2008 and 2009. Standard errors are clustered by country and by announcement. With only 34 countries we also report a wild cluster bootstrap by country; its 95 percent interval for the main estimate runs from 0.8 to 5.7. Our estimates show which sovereigns are hit harder within two days of an announcement. They do not measure the average effect of US policy on spreads, which the announcement effects absorb, or say how long the gap lasts. For a debt office the lesson is limited but usable: with the same total debt, bunched foreign-currency redemptions leave a country more exposed to US policy.

In a real manuscript the next paragraph names the two or three closest papers and says what they could not separate. No paper is named here because the example is invented.

## What changed and why

The opening now starts from the foreign shock and gives a magnitude per 25 basis points, so a reader at a central bank can use it and a referee can see the paper is international. The second paragraph takes up the global cycle and weak-borrower objections before a referee can, and says which variation is left. The last sentences claim less than the draft did, which is what announcement fixed effects and a two-day window allow.

## Skill links

- [`../../skills/jimf-topic-selection/SKILL.md`](../../skills/jimf-topic-selection/SKILL.md)
- [`../../skills/jimf-writing-style/SKILL.md`](../../skills/jimf-writing-style/SKILL.md)
- [`../shared/empirical-methods/reporting-standards.md`](../shared/empirical-methods/reporting-standards.md)
- [`../../skills/jimf-identification/SKILL.md`](../../skills/jimf-identification/SKILL.md)
- [`../../skills/jimf-empirical-design/SKILL.md`](../../skills/jimf-empirical-design/SKILL.md)
- [`../../skills/jimf-robustness/SKILL.md`](../../skills/jimf-robustness/SKILL.md)
- [`../../skills/jimf-literature-positioning/SKILL.md`](../../skills/jimf-literature-positioning/SKILL.md)
