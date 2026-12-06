# Reading the Optimisation Curve

Accompanying text for `Optimization_Results_NSGA2/optimization_curve.png`. Figures are from
the committed run (`selected_strategies.csv`, `nsga2_results.csv`); model values are from
`docs/waterMODEL_ASSUMPTIONS.md`.

---

## What the figure shows

The optimiser searched two settings for Louisa's 388 water mains (21.7 miles):

- **annual CIP budget**: a ceiling on planned replacement spend each year;
- **replacement trigger**: a pipe becomes eligible for replacement once its condition, on
  a 1 (failed) to 6 (new) scale, falls to this value or below.

Each combination was simulated over 100 years, eight times with different random breaks, and
scored on two costs:

- **investment**: planned replacement, at $25 per inch of diameter per foot;
- **risk**: $5,000 to repair each break, plus $5,000 per foot to replace any pipe that fails.
  A pipe fails when one of its four segments reaches three breaks.

The figure plots the **Pareto front**: the strategies for which no other strategy is cheaper
on both counts. **Each point on the curves is one complete 100-year strategy, not a year.**

## How to read it

- **Horizontal axis:** what a strategy invests in planned replacement over 100 years.
- **Vertical axis:** what that strategy costs. Read the three lines straight up from any
  investment level:
  - **Investment** (blue, dashed) is the same number again, a diagonal.
  - **Risk** (red, dashed) is the cost of the breaks and failures the strategy still incurs.
    It falls as investment rises.
  - **Total** (black, solid) is the two added together. This is the line to judge a strategy
    by.
- **Moving right**, each extra dollar of planned replacement avoids some risk. The total
  falls for as long as a dollar invested avoids more than a dollar of risk. It bottoms out
  where the two are equal (the red star), and climbs again beyond it, because further
  spending buys almost nothing.

**Both axes are present values at a 3% real discount rate, in constant 2026 dollars.** A
dollar spent in year 50 counts as about 23 cents today. The axis figures are therefore much
smaller than the cash a plan actually spends: the knee's 100-year investment is $4.3M on the
axis but $13.4M in undiscounted dollars. Do not divide the axis by 100 to get an annual
budget.

**The call-outs give the cash figure.** "Average spend" is the strategy's undiscounted
100-year investment ÷ 100: the average yearly planned-replacement spend a utility would
actually budget for.

Average spend is not the same as the budget setting:

- The **budget** is only a ceiling. Spending is also limited by how many pipes have reached
  the trigger.
- The minimum-total strategy allows up to $1.60M a year but spends $241k on average, because
  that is all the eligible work there is.
- The knee strategy is budget-bound: it allows $135k and spends 99.5% of that.

**The grey band** marks strategies whose total is within 5% of the minimum. Usually it spans
a range of budgets that are economically interchangeable. On this run it is a **single
strategy**: the next-lowest totals are 15–17% higher. The minimum is sharp on this front, so
it should not be read as one point on a broad, flat optimum.

## Low, medium and high investment

The three marked strategies span the useful range of the front.

| | **Low** — Max marginal return | **Medium** — Knee (balanced) · *selected* | **High** — Minimum total cost |
|---|---:|---:|---:|
| **Average spend** (cash) | **$53k/yr** | **$134k/yr** | **$241k/yr** |
| Budget setting | $67k/yr | $135k/yr | $1.60M/yr (a ceiling, not reached) |
| Replacement trigger (condition ≤) | 1.13 | 1.87 | 1.46 |
| Investment, present value | $1.8M | $4.3M | $8.9M |
| Risk, present value | $35.9M | $14.9M | $0.8M |
| **Total, present value** | **$37.7M** | **$19.2M** | **$9.7M** |
| Breaks over 100 years | 143 | 63 | 13 |
| Pipes emergency-replaced over 100 years | 33 | 10.5 | 0.4 |
| Risk avoided per extra dollar invested, at this point | $32.6 | $4.4 | $1.3 |
| Length replaced by CIP over 100 years | ~36% of the network | ~83% | ~138% |

Breaks and emergency replacements are means over the eight simulations. Lengths come from each
strategy's exported action plan.

### Low — Max marginal return ($53k/yr)

This is the steepest part of the curve: the first dollars of planned replacement buy the most
risk reduction. Each extra dollar invested here avoids about $33 of risk.

It is **a measure of value, not a recommended budget**. At this spend:

- 33 pipes fail and are emergency-replaced over the century, at $5,000/ft.
- Risk dominates a total cost almost four times the minimum.

Its use is to show that even a small programme, aimed by the model's ranking at the pipes
with the most risk per dollar, pays for itself many times over.

### Medium — Knee (balanced) ($134k/yr, the selected plan)

The knee is the point closest to the ideal corner (least investment and least risk) once both
costs are scaled to the same range. It is where the curve visibly turns. To its left, risk
climbs steeply as spending is cut; to its right, each further dollar avoids less, about $3 per
dollar between the knee and the minimum.

The plan:

- spends its whole budget every year;
- replaces roughly 83% of the network's length over the century;
- works off the inherited backlog, 128 pipes already at condition 2 or below in year 1, by
  about year 86 (118 by planned replacement, 10 by failure);
- accepts about 63 breaks and 10–11 emergency replacements.

**"Balanced" is a geometric idea, not an economic one.** Under this model's costs the knee's
total ($19.2M) is about twice the minimum ($9.7M). The difference, about $9.4M in present
value, is the expected cost of failures accepted in exchange for a cash programme about 45%
smaller. Choosing the knee is a policy judgement about affordability, not the lowest-cost
answer.

### High — Minimum total cost ($241k/yr)

This is the economic optimum under the model's assumptions. Here one more dollar of planned
replacement avoids about one dollar of risk (the windowed estimate is $1.3).

The plan:

- removes almost all risk: 13 breaks and fewer than one emergency replacement in 100 years;
- needs about $241k a year in cash, roughly 1.8× the knee.

Strategies to its right spend more and save almost nothing. For example, raising the trigger
to 1.76 adds $2M of present-value investment and avoids about $0.5M of risk.

## Why the curve has this shape

These model assumptions set the shape. Change any of them and the marked points move.

- **Failure is very expensive compared with planned work.** Emergency replacement costs
  $5,000/ft against $150/ft for a planned 6-inch replacement, a 33× premium (17–133× across
  diameters).
  - A premium of 2–5× is often quoted as typical of utility practice (rule of thumb,
    unsourced: verify against a source before citing). This premium is the main reason the
    cost minimum lies at high investment.
  - With a smaller premium, the red star would move left.
  - Renewing the whole network once costs $17.6M by planned work against $574M by emergency
    replacement.
- **Risk is concentrated in old pipes.** Past its expected life a pipe's break rate rises up
  to tenfold (wear-out). Galvanised iron and asbestos-cement mains are 26% of the length but
  produce 93% of today's breaks. Early, targeted spending removes the most risk, hence the
  steep left-hand side.
- **Planned work is ranked by risk removed per dollar.** That ranking favours small-diameter
  mains, since planned cost rises with diameter but emergency cost does not.
  Consequence-of-failure scores set the ranking only; they never change a cost.
- **The discount rate shapes the trade-off.** At 3%, failures avoided late in the century
  count for little today. A lower rate values them more and supports higher spending; a
  higher rate supports lower spending. The discount-rate sensitivity table
  (`discount_sensitivity.csv`, `--sensitivity-only`) shows how the knee changes at 0% and 5%.

## Caveats

- **The results are simulated, not observed.** The break rate is set so the untreated network
  produces 0.128 breaks per mile per year, about 1.7× a national average for this mix of
  materials. It is not fitted to Louisa's own break records.
  - Both emergency costs and the discount rate are placeholders, not Louisa figures.
- **The curve is noisy.** Each point is the average of eight simulations, and the knee's total
  varies by about ±$4M (one standard deviation) between simulations. That gives the average a
  standard error of about $1.4M, so steps of a few million between neighbouring points are
  within noise.
  - The minimum-total point's risk ($0.8M) is far below that of its neighbours at similar
    investment (about $4.5M). Some of its advantage may be a favourable draw.
- **Every planned intervention is a full replacement** with HDPE. The model has no relining or
  rehabilitation option, so it cannot weigh a cheaper life extension against replacement.
- **Some pipes are replaced twice.** About half the pipes the high plan replaces, and a third
  of those the knee replaces, are replaced a second time, typically 60–85 years after being
  installed new, although HDPE's expected life is 150 years. That repeat spending is part of each plan's investment, and the
  more so the higher the plan sits on the curve. This follows from the model's condition
  clock: new HDPE becomes eligible again after about 65 years at the knee's trigger and 79 at
  the minimum-total plan's (`docs/waterMODEL_ASSUMPTIONS.md` §6; `OPEN_ITEMS.md` MOD-5). It
  deserves review before the high-investment figures are quoted.
