# eng-career-kit

**Free templates and a small calculator for the non-coding parts of an engineering career: tracking impact, promotion packets, behavioral stories, offer evaluation, negotiation and resumes.**

Interview repos teach algorithms. Careers are also decided by what happens *between* interviews: whether you can show impact, argue for a promotion, and negotiate a fair offer. This kit packages those skills as copy-and-fill templates.

## Templates

| File | Use it to |
|---|---|
| [01 Brag doc](templates/01-brag-doc.md) | Record impact weekly so reviews are easy |
| [02 Promotion packet](templates/02-promotion-packet.md) | Make an evidence-based case for the next level |
| [03 Impact write-up](templates/03-impact-writeup.md) | Turn a project into a one-page story with results |
| [04 Story bank](templates/04-story-bank.md) | Prepare 8-10 reusable behavioral interview stories |
| [05 Offer and negotiation](templates/05-offer-negotiation.md) | Evaluate offers and negotiate with scripts |
| [06 1:1 and growth plan](templates/06-one-on-one-and-growth-plan.md) | Run better 1:1s and plan growth |
| [07 Resume bullets](templates/07-resume-bullets.md) | Write bullets that show outcomes |

## Offer comparison tool

Compare offers year by year, with your own haircut on equity you cannot easily sell. Standard library only.

```bash
python tools/offer_compare.py examples/offers.json
```

The numbers in `examples/offers.json` are made-up placeholders. Edit them with your real offers. It handles base, bonus percentage, sign-on, equity grant, vesting length, cliff and an optional front-loaded schedule, and does not model tax or currency differences.

## Principles

1. **Evidence beats adjectives.** Every claim gets a number or a link.
2. **Collect as you go.** Memory is a poor record.
3. **Scope is the currency of seniority.** Show growing scope, not just good work.
4. **Be honest.** Credibility is the asset all of this protects.
5. **Protect confidentiality.** Describe the shape of problems, never proprietary details.

This is general information, not legal, tax or financial advice.

## Contributing

Add templates, scripts and war stories. Keep them generic and free of employer-confidential material. Run `python -m unittest discover -s tests`.

## License

MIT
