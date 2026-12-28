# Worked Example: Reframing an Introduction for Journal of Management Information Systems

**Everything here is invented:** the paper, the company, the experiment and every number. Nothing below is evidence about real security tools. The example shows how to rewrite an opening, not what the answer is.

**The invented paper.** A logistics company has a "report phishing" button in its mail program. Does it matter what the button answers, and how fast? In a field experiment, 214 teams (5,920 employees) were assigned at random to one of three versions of the button for six months.

## Before

> Phishing is one of the most serious cybersecurity threats facing organizations today, costing firms billions every year. Prior research [4, 11, 17, 23] has examined training, awareness and individual susceptibility. However, little is known about reporting behavior. Drawing on feedback theory, we conduct a field experiment with 5,920 employees and find that feedback significantly increases phishing reports (p < 0.01). The study contributes to the information security literature and offers implications for practice.

## Diagnosis

- **The technology is scenery.** "Feedback" could come from a manager or a poster. JMIS wants the feature that does the work: an automatic verdict, returned within the hour (`jmis-theory-development`).
- **An absence, not a tension.** "Little is known" gives the IS field nothing to change its mind about (`jmis-literature-positioning`).
- **No managerial stake.** More reports also means more false alarms, and analysts must read them all. The draft does not mention the cost (`jmis-contribution-framing`).
- **Significance without magnitude**, and no word on the unit of randomization, which a referee will look for (`jmis-data-analysis`).
- **"Billions every year" is unsourced** and could open any security paper.

## After

> An employee who reports a suspicious e-mail does a small service to colleagues and usually hears nothing back. Security managers treat silence as harmless and spend on awareness training instead. We show that the answer the system gives, and above all how soon it gives it, changes how many attacks are caught early. In a six-month field experiment at a logistics company, 214 teams were randomly assigned to one of three versions of the same reporting button: one that says thank you, one that returns an automatic verdict (phishing or safe) within the hour, and one that returns the same verdict the next working day. Employees with the one-hour verdict reported 24.3 percent of simulated attacks within 60 minutes, against 18.0 percent with a thank-you alone, a gain of 6.3 percentage points (s.e. 1.6, clustered by team). The next-day verdict gained 1.9 points (s.e. 1.6). The information was identical; the 4.4-point difference between the two (s.e. 1.6) comes from its timing.
>
> This matters for how the field explains reporting. Most accounts turn on what employees know and how much they care. We argue that reporting is also a habit, kept up by seeing that the last report led to something, and that a system can build it only while the employee still remembers the message. That is a claim about a design feature, and we registered the prediction that delay would remove most of the gain before the trial began. A habit also predicts more reports of every kind, not better judgment, and that is what we find. Employees with the one-hour verdict sent in 0.4 more harmless messages each month than those with a thank-you (s.e. 0.1, on a base of 1.1), a rise of about a third, as for simulated attacks. This sets a price: for the roughly 1,960 employees in that group it is about 39 extra hours of analyst time a month at three minutes a message. Whether the trade is worth making depends on what an earlier warning saves, and we give the calculation so that a manager can put in local figures. Two limits apply. The attacks were drills at one company, and the one-hour verdict did not reduce the share of employees who clicked on them (−0.5 points, s.e. 0.6, on a base of 9 percent): the system improves detection, not resistance.

In a real manuscript the paragraph after this names the closest IS studies, by number in square brackets, and says what each could not show. No study is cited here because the example is invented.

## What changed and why

Take the button out and the rewritten opening collapses, which is the test JMIS papers have to pass. The one-hour and next-day versions carry the same information, so the comparison isolates the feature the theory is about. The rise in harmless reports is used as a test of that theory instead of being left for a referee to find. The standard errors follow the unit that was randomized. The managerial claim comes with its cost and with the outcome that did not improve, which makes it something a security manager can act on.

## Skill links

- [`../../skills/jmis-topic-selection/SKILL.md`](../../skills/jmis-topic-selection/SKILL.md)
- [`../../skills/jmis-writing-style/SKILL.md`](../../skills/jmis-writing-style/SKILL.md)
- [`../shared/empirical-methods/reporting-standards.md`](../shared/empirical-methods/reporting-standards.md)
- [`../../skills/jmis-theory-development/SKILL.md`](../../skills/jmis-theory-development/SKILL.md)
- [`../../skills/jmis-literature-positioning/SKILL.md`](../../skills/jmis-literature-positioning/SKILL.md)
- [`../../skills/jmis-data-analysis/SKILL.md`](../../skills/jmis-data-analysis/SKILL.md)
- [`../../skills/jmis-contribution-framing/SKILL.md`](../../skills/jmis-contribution-framing/SKILL.md)
