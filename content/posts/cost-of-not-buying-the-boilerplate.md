---
title: "The Ten Weeks Nobody Measured: What a SaaS Boilerplate Actually Saves"
translationKey: "cost-of-not-buying-the-boilerplate"
date: 2026-12-02T13:00:00+08:00
lastmod: 2026-12-02T13:00:00+08:00
draft: false
tags: ["saas boilerplate", "build vs buy", "starter kit", "solo builder", "opportunity cost", "indie hacker", "shipfast", "makerkit"]
description: "Every starter-kit vendor quotes the same ten-to-sixteen-week figure for building auth and billing yourself. None of them measure it. Here is what the number actually rests on."
cover:
  image: "cover-cost-of-not-buying-the-boilerplate.png"
  alt: "A wooden workbench with a stopwatch, a receipt, and a partially assembled clock mechanism"
---

Search "SaaS boilerplate vs build from scratch" and the first page is unusually consistent. Every result concludes you should buy the kit. Every result quotes a number in the same range. And every result is published by someone selling a kit.

That last point is not an accusation — it is a disclosure the pages themselves leave out. This post is not sponsored by a vendor and I do not sell a starter kit. What I can do is the thing none of those pages do: take the number they all repeat and ask where it came from.

## The claim, in the vendors' own figures

Four sources published by kit sellers, checked on their pages in December 2026:

| Source | Claims | Price quoted |
|---|---|---|
| supastarter | Auth 2–4 weeks, payments 2–3 weeks, multi-tenancy 2–3 weeks. **"Total infrastructure: 10–16 weeks"** from scratch vs "1 day" with a kit | $200–400 |
| TurboStarter | **"~10–16 weeks"** from scratch vs **"~1–3 weeks"** with a boilerplate | $249 one-time |
| ShipFast / MakerKit (via roundups) | **"The right one saves 6 to 10 weeks"** | $199–$299 / $226.85–$421.85 |
| boilerplatehub | Time to trustworthy base: **"2–6 weeks of hardening"** for a generated scaffold vs "included" | $100–300 |

Read the four side by side and two things happen. First, the totals agree closely enough to feel verified — 10 to 16 weeks, repeated four times, is the kind of number that stops sounding like an estimate. Second, the components do not add up the way the totals imply.

supastarter's own itemisation is the clearest case. Auth is quoted at 2–4 weeks, payments at 2–3, multi-tenancy at 2–3, email at 1, admin at 1–2, landing page at 1, i18n at 1. Add the low ends: **10 weeks.** Add the high ends: **16 weeks.** The "total" is not a measurement of anything. It is the sum of eight independent guesses, and the range is exactly as wide as adding eight ranges makes it.

⚠️ **A range that is the sum of eight guesses is not a measurement.** It is an opinion with arithmetic applied to it. That is fine as a heuristic. It is not fine as the number that decides a $249 purchase — or, more importantly, a three-month delay in talking to customers.

## What the number decides, and why the direction of the error matters

Here is the part the vendor pages cannot say, because it is against their interest and also because it is not their question.

The boilerplate-versus-scratch decision does not really balance $249 against ten weeks. It balances **$249 against whatever you would have done with ten weeks** — and the honest answer for a pre-revenue solo builder is: not ten weeks of auth and billing. Ten weeks of *validation*, or shipping the thing customers asked for, or ten weeks of nothing because you ran out of momentum in week six.

That asymmetry is the whole case, and it holds regardless of what the true build time is. Which means the debate about whether it is 10 weeks or 16 weeks is somewhat beside the point.

But it matters in one direction more than the other. If you buy a kit believing it saves ten weeks and it actually saves three, you have spent $249 and lost a weekend. If you *build* believing you will be done in ten weeks and it takes sixteen, you have spent six weeks of runway you may not have had. **The error is symmetrical in the estimate and completely asymmetrical in the consequence.**

⚠️ **So the correct use of a 10–16 week figure is not "the build takes ten weeks". It is "the build is unpredictable by a factor of nearly two, and I am holding the risk."**

## Where the estimate breaks against reality

The component list is also missing the parts that actually take the time, and every one of them is a known-name problem rather than an unknown one.

**The integration seams.** Each feature is quoted as if it is built once. In practice auth, billing, and multi-tenancy are built three times: once each, then again where they meet. Invite flow ⇒ team membership ⇒ per-seat billing ⇒ plan-gated routes is one feature chain spread across four line items on the estimate above.

**Production edge cases.** Failed payments. Dunning. Seat limits. Session expiry mid-checkout. Webhook idempotency — the same Stripe event delivered twice, which happens and which you will not have written a test for. These are not features. They are the difference between a working demo and a working product, and no vendor table lists them as a line item because they are the reason you are being sold the table in the first place.

**The hardening gap, which is the real one.** boilerplatehub is the most honest of the four and says it in passing: **2–6 weeks to go from generated scaffold to trustworthy base.** That is not build time. That is the tax on not buying, and it is the number that makes the comparison fair or unfair. A generated scaffold and a purchased kit both produce code you did not write. Only one of them arrives with other people's production incidents already baked in as patches.

## The honest scorecard

If I had to put this on one page rather than four, it would look like this:

| | Buy a kit | Build it |
|---|---|---|
| Cash | $199–$421 | ~$0 |
| Calendar to first billable MVP | 1–3 weeks | 10–16 weeks, ± a wide margin |
| Who holds the schedule risk | The vendor, partly | **You, entirely** |
| Code you can read on day one | Usually yes | Yes, by definition |
| What you learn | The kit's architecture | Auth, billing, and why people buy kits |
| When it is the right answer | Your advantage sits above the infrastructure | The infrastructure **is** the product |

That last row is the only one that should decide it, and it is a question about your product rather than about the kit. If you are building a different way to run auth, build it. If you are building a product for a specific kind of customer and auth is the toll to reach them, the kit is not a shortcut — it is the correct scope decision.

## The one thing to take away

Every "saves X weeks" number on the internet is downstream of somebody's estimate, and estimate-shaped claims are the easiest kind to market. The question that survives all of them is not the size of the saving.

It is: **who holds the risk if the estimate is wrong?** Buy a kit and the answer is shared. Build it and the answer is you. That is the actual trade, and the $249 is the smallest part of it.

## Sources

- **supastarter, "SaaS Boilerplate vs Building from Scratch — What's Better?"** Component table quoted verbatim: authentication 2–4 weeks, OAuth 1–2, 2FA/passkeys 1–2, payments/subscriptions 2–3, multi-tenancy 2–3, email 1, admin 1–2, landing page 1, i18n 1; "Total infrastructure: 1 day" with boilerplate vs "10–16 weeks" from scratch. Price range $200–400 one-time. The page is published by the vendor selling the boilerplate.
- **TurboStarter, "SaaS boilerplate vs building from scratch: costs, timelines, and how to decide."** Time-to-billable-MVP table quoted: paid boilerplate ~1–3 weeks, free starter + glue ~4–8 weeks, full scratch ~10–16 weeks. Core Kit $249 one-time. Published by the vendor.
- **Achromatic, "SaaS Boilerplate vs Building From Scratch: The Real 2026 Cost."** Used for the "a boilerplate is a foundation, not a completed company" list of what remains to be built: customer problem, domain data model, onboarding, brand/copy, product integrations, analytics, compliance, deployment, distribution.
- **boilerplatehub, "Build vs Buy: Should You Scaffold Your Own Boilerplate With AI in 2026?"** Quoted for the "time to trustworthy base: 2–6 weeks of hardening" comparison and the $100–$300 purchased-kit range. Its claim that "around 45% of AI-generated code carries security flaws" is **not verified here** and is not relied on in this post — it is the vendor's figure with no primary study cited on the page.
- **thefrontkit, "Best SaaS Starter Kits 2026: 12 Next.js Boilerplates Compared"** (updated 22 September 2026). Source of the "the right one saves 6 to 10 weeks; the wrong one saves 2 and costs you a migration later" framing.
- **Vendor list prices checked December 2026:** ShipFast $199 Starter / $249 All-in / $299 with course; MakerKit Pro $226.85 and Teams $421.85; TurboStarter $249.

*All four vendor sources are published by companies selling the thing being compared, and each reaches "buy the kit". The arithmetic in the component-versus-total section is mine and can be checked against their own tables. I have deliberately not repeated any single-source figure as fact — the "45% of AI-generated code" number in particular is quoted as a vendor claim, not a finding. If you are making this decision this month, the prices and the ranges will have moved; check them on the vendors' pages rather than trusting this table.*
