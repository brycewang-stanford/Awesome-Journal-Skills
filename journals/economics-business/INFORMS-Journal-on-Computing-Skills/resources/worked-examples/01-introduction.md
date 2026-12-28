# Worked Example: Opening an Exact-Algorithm Paper for INFORMS Journal on Computing

The paper, the instance set and every number below are invented. No citation is given: `[refs]` marks where the authors would cite real work.

**The paper.** The temporal bin packing problem: each job needs a fixed amount of capacity between its start and its end, each server has a fixed capacity, and the aim is to use as few servers as possible. Branch-and-price solves it by generating sets of jobs that fit on one server. Finding a new set (the pricing problem) means checking capacity at every moment a job starts, and that is where the time goes. The authors check only a few moments at first. When a generated set turns out to exceed capacity at some other moment, they add that moment and delete the sets that break it.

## Before

> Cloud computing has grown rapidly in recent years, and data centres consume large amounts of electricity. Efficient assignment of virtual machines to servers is therefore of great practical importance. In this paper, we formulate the problem as an integer program and develop an efficient algorithm to solve it. Computational experiments show that our algorithm outperforms existing methods and finds high-quality solutions in reasonable time. A case study with data from a cloud provider shows cost savings of 12 percent.

## Diagnosis

- **The application leads and the method is missing.** Remove the data centre and nothing remains. [`ijoc-contribution-framing`](../../skills/ijoc-contribution-framing/SKILL.md) uses exactly this test.
- **"Efficient" and "outperforms" have no referent.** Which method, which instances, what time limit? [`ijoc-methods`](../../skills/ijoc-methods/SKILL.md) settles all three before the runs.
- **Nothing is said about correctness.** An exact method needs a valid bound and an argument that it stops; see [`ijoc-theory-development`](../../skills/ijoc-theory-development/SKILL.md).
- **The losses are not reported.** A referee from the area will look for them, and will trust the wins more once they are found.
- **The 12 percent belongs to the case study**, not to the algorithm. A saving against the provider's current rule says nothing about computing.

## After

> In temporal bin packing, jobs occupy capacity between fixed start and end times and must be placed on as few identical servers as possible. The problem arises when virtual machines are assigned to hosts. The best exact methods use branch-and-price [refs]. They slow down as jobs are added because the pricing problem checks capacity at every start time, although in most generated sets only a few of those moments ever bind.
>
> We price over a small set of moments and add a moment only when a generated set violates capacity there. Leaving out moments can only admit extra sets, so once pricing over the current moments is solved exactly, the bound is valid; every round adds at least one moment that was missing, so refinement stops after at most as many rounds as there are distinct start times, and at that point the bound equals that of the full formulation. On 400 public benchmark instances, with one thread, a one-hour limit and the same machine for all methods, our algorithm proves optimality on 351. The leading branch-and-price code, which we re-ran, solves 268, and a current commercial solver on the compact formulation solves 190. We solve 262 of the 268 and are 3.1 times faster on them at the median. The advantage is not uniform. On the instances with fewer than 50 jobs the commercial solver is quicker, and we lose six instances that the earlier code solves, all with very long jobs, where nearly every moment has to be added. All methods had the same tuning budget on 40 separate instances. Code, instances and the scripts behind each table are prepared for the journal's repository.

## What changed and why

The problem is stated in one sentence and the application gets one short one, so the computing is what the reader meets first. The method comes with the reason it is correct and the reason it stops, in words, before any run time appears. The comparison names the competitor, the instances, the limit and the hardware rule, and the counts add up: 262 of the earlier code's 268 plus 89 that it could not solve make 351. The six losses explain when the idea fails, which tells a user when not to choose it. The performance profile and the paired Wilcoxon test over all 400 instances belong in the results section, with time-outs counted.

## Skill links

- [`../../skills/ijoc-topic-selection/SKILL.md`](../../skills/ijoc-topic-selection/SKILL.md)
- [`../../skills/ijoc-theory-development/SKILL.md`](../../skills/ijoc-theory-development/SKILL.md)
- [`../../skills/ijoc-methods/SKILL.md`](../../skills/ijoc-methods/SKILL.md)
- [`../../skills/ijoc-data-analysis/SKILL.md`](../../skills/ijoc-data-analysis/SKILL.md)
- [`../../skills/ijoc-contribution-framing/SKILL.md`](../../skills/ijoc-contribution-framing/SKILL.md)
- [`../../skills/ijoc-writing-style/SKILL.md`](../../skills/ijoc-writing-style/SKILL.md)
- [`../shared/empirical-methods/reporting-standards.md`](../shared/empirical-methods/reporting-standards.md)
