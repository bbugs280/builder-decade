---
title: "Payback Math Is Not a Business Case: The Number Hardware Sellers Never Multiply"
translationKey: "ai-hardware-payback-math"
date: 2026-11-30T11:30:00+08:00
lastmod: 2026-11-30T11:30:00+08:00
draft: false
tags: ["hardware", "payback period", "cash flow", "unit economics", "solo builder", "hardware economics", "laser engraver", "3d printing"]
description: "A payback period tells you how long until the machine has paid for itself. It does not tell you whether you can survive until then. The two numbers are computed from the same inputs and one of them can kill you."
cover:
  image: "cover-ai-hardware-payback-math.png"
  alt: "A desktop laser engraver beside a stack of finished wooden boards, a calculator, and a folded notebook on a workbench"
---

Every machine purchase comes with a payback number. Somebody has already worked it out, and it is almost always impressive — a few months, sometimes less than one.

The arithmetic is usually correct. What is missing is a second number, computed from the same inputs, that answers a different question: **how much of your money has to be gone before the payback period begins.**

That number is not on the product page. It is the one that decides whether you are still operating when the machine finishes paying for itself.

## The two calculations, and why only one gets advertised

Take a realistic machine purchase. €3,399 desktop laser engraver, selling a €42 personalised chopping board at €26.50 gross margin per unit. This is the worked example a machine vendor published.

The payback period is:

```
payback (months)  =  machine price  ÷  (monthly units × margin per unit)
```

At 35 boards a week that returns 0.85 months. At 15 a week, 1.97 months. I have checked this arithmetic and it holds — the vendor did not fudge it.

Now the second calculation, using the same units and the same margin:

```
cash committed before payback  =  units you must produce  ×  cost per unit
```

To reach payback at 15 boards a week you must sell roughly 65 boards. At €15.50 of variable cost each, that is about **€1,000 of materials and fees paid out** before the machine has earned back its purchase price.

€3,399 + €1,000 = **€4,399 out of pocket at the moment payback completes.**

The payback period says 1.97 months. It does not say you must fund €4,399 for those two months. Those are different facts about the same decision, and only the first one is printed on the box.

## When the two numbers disagree

For a small purchase the second number is trivial and you can ignore it. For a real one it becomes the actual constraint, and the way it does that is worth stating plainly.

**Payback period assumes you can wait.** It is a duration. It says nothing about your ability to fund the duration.

If your available capital is €2,000 and the machine plus the materials needed to reach payback is €4,399, the business is not slow. It is **unfundable as designed**, regardless of how good the payback period looks. The arithmetic is not wrong. It is answering a question you did not ask.

This is the same failure that kills first-time hardware builders generally — [hardware pays before it earns](/posts/ai-hardware-isnt-sold-it-moves/), in a direction software never imposes. But the machine case has a specific shape worth naming, because the payback number makes it invisible.

## The three-line version

Before any machine purchase, write down three numbers rather than one:

```
1  PAYBACK      price ÷ (units/month × margin)          ← what the vendor gives you
2  FUNDING      (units to reach payback × unit cost)    ← what they omit
                + machine price
3  GAP          funding − your available cash           ← the real decision
```

If line 3 is positive, the purchase is not a calculation problem. It is a capital problem, and no amount of extra demand research fixes it. You either need more capital, a smaller machine, a cheaper process, or a pre-order book that funds the run.

## What actually buys you the machine

There are only two honest reasons to buy a machine, and neither is a payback period.

**You already have more demand than process.** You are turning work away, paying someone else to cut, or waiting two weeks on an outsourced job and losing orders to the delay. In that case the payback arithmetic is real, because the volume is already on your books. This is the assumption the vendor formula makes silently and never states.

**You are buying a tool, not an investment.** You want to make things, and €3,399 buys a machine you will enjoy using. That is a hobby-budget decision, and it is completely legitimate. The only mistake is telling yourself afterwards that it was a 0.85-month payback, because it was not, and by month four you will not be able to keep saying it.

What is missing from both is the same thing: **a demand that exists before the machine does.** A machine removes a bottleneck you already have. If you have no orders, the bottleneck is not cutting speed, and nothing you can buy will fix it.

## If you are building the machine, not buying it

The vendor example above is a buyer's calculation. If you are the one building hardware — a device, a batch, a run of your own — the same two numbers apply and the second one gets much larger.

You are not committing €3,399. You are committing tooling, a minimum order quantity, components, assembly, and warehousing, all paid before the first unit sells, with retailer terms holding your revenue another 30 to 90 days after that. The payback period of a hardware run is measured in quarters. The funding requirement is the whole run, in advance.

The formula does not change. Only the magnitude does, and the failure mode is exactly the same: a good payback period attached to a business that cannot fund its own duration.

## The habit that generalises

Any number of the form *"this pays for itself in X"* is a **duration**. Durations are only useful next to a **capacity** — how long you can fund them.

Ask for the second number every time, and ask it before you ask about margin. Margin tells you whether the thing is worth doing. Funding tells you whether you get to find out.

The payback period is a real number. It is just not the decision. It is half of the decision, and it is the half that gets printed.

## Sources

- **xTool, "Best Laser Engraver for Etsy Sellers 2026" (Alyssa YE, 29 May 2026).** Worked example: €42.00 sale price, €15.50 variable cost per unit, €26.50 gross margin, €3,399 machine, 0.85-month payback at 35 units/week and 1.97-month at 15/week. Quoted from the vendor's own buyer guide — the page is published by the company selling the machine.
- **Etsy, Inc. Form 10-K for the fiscal year ended 31 December 2025.** 2025 Etsy marketplace GMS US$10.4607bn; 5.6m active marketplace sellers at 31 December 2025.
- **Etsy fees and payments policy (updated 5 October 2026).** Listing fee US$0.20, transaction fee 6.5%, payment processing fee by seller location.
- Payback-period and working-capital mechanics — standard capital-budgeting and inventory accounting.

*The vendor's payback figures and Etsy's company figures are quoted from their respective publishers and can be checked line by line at source. The funding calculation and the argument about capacity are mine, not theirs. The funding figure is deliberately simple — it counts materials and fees paid before payback and ignores financing cost, storage, and your own hours. A more complete version would be larger, not smaller, so treat €4,399 as a floor on the real number. Your own volume and your own cash position are the only figures that matter, and only you have them.*
