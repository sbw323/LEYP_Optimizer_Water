# Figure Plate 2 - Water Optimization Curve
![[optimization_curve 1.png]]
## What the figure shows

The optimiser searched two settings for Louisa's 388 water mains (21.7 miles):

- **annual CIP budget**: a ceiling on planned replacement spend each year;
- **replacement trigger**: a pipe becomes eligible for replacement once its condition, on a 1 (failed) to 6 (new) scale, falls to this value or below.

Each combination was simulated over 100 years, eight times with different random breaks, and scored on two costs:

- **investment**: planned replacement, at $25 per inch of diameter per foot (`Model_Assumptions_Water` §1);
- **risk**: $5,000 to repair each break, plus $5,000 per foot to replace any pipe that fails. A pipe fails when one of its four segments reaches three breaks.

The figure plots the **Pareto front**: the strategies for which no other strategy is cheaper on both counts. **Each point on the curves is one complete 100-year strategy, not a year.**

## How to read it

- **Horizontal axis:** what a strategy invests in planned replacement over 100 years.
- **Vertical axis:** what that strategy costs. Read the three lines straight up from any investment level: - **Investment** (blue, dashed) is the same number again, a diagonal. - **Risk** (red, dashed) is the cost of the breaks and failures the strategy still incurs. It falls as investment rises. - **Total** (black, solid) is the two added together. This is the line to judge a strategy by.
- **Moving right**, each extra dollar of planned replacement avoids some risk. The total falls for as long as a dollar invested avoids more than a dollar of risk. It bottoms out where the two are equal (the red star), and climbs again beyond it, because further spending buys almost nothing.

**Both axes are present values at a 3% real discount rate, in constant 2026 dollars.** A dollar spent in year 50 counts as about 23 cents today. The axis figures are therefore much smaller than the cash a plan actually spends: the knee's 100-year investment is $4.3M on the axis but $13.4M in undiscounted dollars. Do not divide the axis by 100 to get an annual budget.

**The call-outs give the cash figure.** "Average spend" is the strategy's undiscounted 100-year investment ÷ 100: the average yearly planned-replacement spend a utility would actually budget for.

Average spend is not the same as the budget setting:

- The **budget** is only a ceiling. Spending is also limited by how many pipes have reached the trigger.
- The minimum-total strategy allows up to $1.60M a year but spends $241k on average, because that is all the eligible work there is.
- The knee strategy is budget-bound: it allows $135k and spends 99.5% of that.

**The grey band** marks strategies whose total is within 5% of the minimum. Usually it spans a range of budgets that are economically interchangeable. On this run it is a **single strategy**: the next-lowest totals are 15–17% higher. The minimum is sharp on this front, so it should not be read as one point on a broad, flat optimum.

Please see **Note 4 - Water Optimization Curve Additional Explanations** for additional information.

Cite in text as join key: `water_cip_results`