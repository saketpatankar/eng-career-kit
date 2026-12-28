# Impact write-up (one page per project)

Use this for reviews, promotion packets, interviews and resumes. Aim for one page that a stranger can read in two minutes.

## Formula: Context, Action, Result (CAR) plus scope

**Context:** What was broken or missing, and for whom? Why did it matter to the business?
**Action:** What did *you* do? Include the hard decision and the alternatives you rejected.
**Result:** What changed, measured how, over what period?
**Scope:** How many people, systems or dollars were affected?

## Skeleton

```
Title: <verb + outcome, e.g. "Halved CI wait time for 2,000 engineers">

Context (2-3 sentences)

What I did
- Decision 1, and why (alternatives considered)
- Decision 2
- How I got others on board

Results
- Metric 1: before -> after (source, period)
- Metric 2
- Second-order effects (adoption, reuse, fewer incidents)

What I learned / would do differently (1-2 lines)

Links: design doc, dashboard, announcement
```

## Turning activity into impact

| Weak (activity) | Strong (impact) |
|---|---|
| Worked on the build system | Cut median build time from 14 to 9 minutes for 300 engineers |
| Led a migration | Moved 120 services to the new platform with zero customer-visible incidents |
| Mentored two juniors | Both reached independent ownership in under 6 months; one now leads the on-call rotation |
| Improved reliability | Reduced pages by 60% over two quarters by fixing the top three noisy alerts |

## If you do not have numbers

Estimate transparently ("about", with your method), use proxies (tickets closed, hours saved, adoption), or quote a stakeholder. Never invent precision.

## Quantifying time saved

`people affected x minutes saved per occurrence x occurrences per month`. Show the formula in a footnote so readers can trust or adjust it.
