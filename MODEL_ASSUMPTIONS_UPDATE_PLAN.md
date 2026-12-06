# Model Assumptions (Water) — Update Plan

Status: **implemented 2026-12-06** with the recommended answers to D1–D4.

**Inputs reviewed**

- The vault note *Model_Assumptions_LEYP-Water* (join key `Model_Assumptions_Water`).
- *Figure Plate 2 – Water Optimization Curve*.
- *Note 4* and *Note 4a*.

**Checked against**

- The code (`leyp_config.py`, `optimizer_config.yaml`, `leyp_core.py`, `water_replacement.py`).
- The repo copy, `docs/waterMODEL_ASSUMPTIONS.md`.
- The committed run in `Optimization_Results_NSGA2/`.

---

## 1. The contradiction: which figure is right

**Plate 2 is right; the vault Model Assumptions note is out of date.**

| Source | Emergency premium | CIP rate it assumes | Matches the code? |
|---|---|---|---|
| Code (`leyp_config.py`) | — | **$25** per inch-ft; emergency $5,000/ft | — |
| Plate 2 / Note 4a | **33×** for a 6-inch main (17–133× across diameters) | $25 | **Yes** |
| Repo `docs/waterMODEL_ASSUMPTIONS.md` | 33× (17–133×) | $25 | **Yes** |
| Vault *Model_Assumptions_LEYP-Water* | 6.9× for 6-inch (3.5–27.8×) | **$120** | **No** |

The vault note is a copy of the document as it stood at commit `d85921d` (2 November). That
was before the CIP rate was cut to $25 and `HAZARD_LENGTH_SCALE` raised to 8,600. Both
changes were confirmed by you, and the repo copy was updated on 11 November. The vault copy
was never refreshed.

At $25 per inch-ft a planned 6-inch replacement costs $150/ft, and $5,000 ÷ $150 = 33×.

The emergency premium is not the only stale value. **Every figure that depends on the CIP rate
or the hazard scale is stale in the vault note**:

| Section | Vault note says | Should say |
|---|---|---|
| Header | "at commit `d85921d`" | Current as of the re-verification date, after the 8,600 / $25 change |
| §1 CIP rate | $120 per inch-ft | **$25** |
| §1 table, CIP $/ft by diameter | $180 – $1,440 | **$37.50 – $300** |
| §1 table, emergency premium | 3.5× – 27.8× (6-inch 6.9×) | **17× – 133× (6-inch 33×)** |
| §1 length-weighted CIP rate | $736/ft | **$153/ft** |
| §1 renew network once by CIP | $84.4M | **$17.6M** |
| §1 ranking formula and replaced-pipe cost | `($120 × diameter)`; $663 vs $736/ft | `($25 × diameter)`; **$141 vs $153/ft** (see 2.3) |
| §3 `HAZARD_LENGTH_SCALE` | 4,300 | **8,600** (owner-set, twice the derived 4,300) |
| §3 achieved network rate | 0.285 breaks/mi/yr | **0.128** |
| §3 breaks per mile-year | `hazard × 5,280 ÷ 4,300` = 1.228 × hazard | `÷ 8,600` = **0.614 × hazard** |
| §3 by-material break table | GI 2.725, AC 0.602, … | **GI 1.210, AC 0.274, …** (recomputed) |
| §3 hazard-implied rate table | e.g. GI 0.106 at 1.0× | **Every value halved**, e.g. GI 0.053 |
| §8 limits | "the 4,300 scale"; premium 3.5×–27.8× | "the 8,600 scale"; **17×–133×** |

All of these are already correct in the repo copy. Bringing the vault note up to date is
mainly copying it across.

---

## 2. Is the repo copy itself complete? Cross-check against Plate 2 and Note 4/4a

I traced every model assumption that Plate 2, Note 4 and Note 4a state or rely on to the
code and to the repo copy.

**Already covered correctly:**

- 388 mains and 21.7 miles; the 1–6 condition scale and the replacement trigger.
- 100 years and eight replicates.
- Costs: $25 per inch-ft, $5,000 per break, $5,000/ft; the three-breaks-in-one-segment
  failure rule.
- 3% real discounting in constant 2026 dollars.
- Wear-out up to tenfold; GI + AC being 26% of the length and 93% of breaks; 0.128
  breaks/mi/yr.
- $17.6M against $574M to renew the network; risk-per-dollar ranking favouring small mains;
  CoF in the ranking only.
- Full replacement with HDPE; HDPE average life 150 years; the backlog defined at condition
  ≤ 2.
- The three selection rules, the 5% plateau, and average spend = nominal ÷ 100.
- Placeholder status of the emergency costs and the discount rate.

**Needs a fix or an addition (seven items):**

### 2.1 Calibration anchor wording is stale (§3)

The anchor row still reads "0.077 / mile / yr, scaled up for an ageing network". That
described the old 0.287 target. At 8,600 the rate is 0.128, which is **about 1.7× the 0.077
anchor**. Note 4a quotes exactly that ratio, but the document doesn't state it.

→ Reword the row to state the ratio and keep "verify against the source before citing".

### 2.2 "2–5× typical utility practice" has no source (§1)

The repo copy and Note 4a both state this as fact. It comes from a comment in
`leyp_config.py` with no citation.

→ Tag it like the Folkman anchor: *rule of thumb, verify against a source before citing*.
Note 4a should carry the same tag (decision D2).

### 2.3 Replaced-pipe cost refers to a superseded plan (§1)

"$150/ft against the network's $153/ft" came from the 11 November knee plan. The current
committed knee plan (your 16 November Mac run) replaces pipe at **$141/ft**, against $153/ft
for the network.

→ Update the figure and name the run it comes from.

### 2.4 "Repairs are under 1% of risk cost" is borderline (§8)

From the committed plans:

- low (max marginal return) plan: repairs are 0.7% of risk;
- knee plan: 1.0%;
- high (minimum total cost) plan: risk is almost entirely repairs, but only $20k over 100
  years, because there are no emergency replacements.

→ Reword to "about 1% of risk cost or less wherever emergency replacements occur".

### 2.5 Missing: budget rules (add to §2)

Plate 2 says "the budget is only a ceiling" and that the minimum-cost plan spends $241k of a
$1.6M allowance. The document doesn't state the rules behind that. From
`water_replacement.ReplacementManager.run_year`:

| Rule | Effect |
|---|---|
| The budget is an **annual ceiling**, with no carry-over | Unspent budget is lost; spend is limited by how many pipes have reached the trigger |
| Pipes are funded in ranked order. One that doesn't fit is **skipped, not a stop** | Cheaper pipes further down the ranking still use the remainder |
| A pipe costing more than **a whole year's budget** is *unfundable* and is never planned-replaced at that budget | It stays in service until a segment fails. At the knee's $135k budget that is about 18 pipes a year (`Mean_Unfundable_Per_Year` 18.5) |

The third rule matters for reading the knee: part of its 10–11 emergency replacements fall on
pipes its budget can never reach.

### 2.6 Missing: what a replacement resets (add to §6)

Note 4a's caveats depend on this. From `execute_replacement` and `_emergency_replace`:
planned and emergency replacement alike install **HDPE at condition 6, age 0, with every
segment's break history cleared and a new time-to-failure drawn**.

### 2.7 Missing: when a new HDPE pipe becomes eligible again (add to §4 or §6)

This explains Note 4a's "some pipes are replaced twice".

Condition decays on the pipe's sampled time-to-failure (HDPE: 100 ± 15 years), not on its
150-year average life (the "two clocks" in §4). So a new pipe reaches condition *c* after
`TTF × ln(6/c) ÷ ln 6` years, sooner if breaks knock its condition down:

| Trigger (condition ≤) | Plan using it | Years for new HDPE to become eligible (TTF 85 / **100** / 115 yr) |
|---:|---|---:|
| 1.13 | Low | 79 / **93** / 107 |
| 1.46 | High | 67 / **79** / 91 |
| 1.87 | Knee | 55 / **65** / 75 |
| 2.0 | — | 52 / **61** / 71 |

The committed plans match this: repeat replacements come a median **75 years** (high) and
**72 years** (knee) after installation.

So the repeat replacements follow from documented assumptions; they are not a bug. They do
mean HDPE becomes eligible at roughly half its average life. That is worth stating as a limit
in §8, and as an open question: should a replacement's condition clock follow its average
life?

### 2.8 Minor additions that Plate 2 quotes

- §2 should state the **end-of-year** discounting convention and one worked factor: a dollar
  in year 50 counts as 0.228 today. Plate 2's "about 23 cents" then has a source.
- §6 should state the **order within a year**: planned work is decided on the previous year's
  condition, before that year's deterioration and breaks. It is already in
  `CIP_PROCESS_FLOW.md`.

---

## 3. Changes to Plate 2 and Note 4/4a

**No figures need to change.** Every model figure they quote matches the code and the repo
copy. Every result figure matches the committed run.

Two optional edits:

- Note 4a: add the "verify before citing" tag to "Typical utility practice is 2–5×" (D2).
- Plate 2 / Note 4a: cite the join key `Model_Assumptions_Water` where the 33× premium and
  $25 rate are stated, so the next stale copy shows up as a contradiction with its source.

---

## 4. Work, in order

1. **Repo copy.** Apply 2.1–2.8 to `docs/waterMODEL_ASSUMPTIONS.md`, and set the header to
   the re-verification date and commit.
2. **Recompute every derived figure** from the code rather than copying it:
   - unit-cost table;
   - calibration rate;
   - by-material table;
   - hazard-implied table;
   - replaced-pipe $/ft;
   - repair share;
   - HDPE time-to-trigger table.

   This confirms nothing has drifted since 11 November.
3. **Vault version.** Produce an updated *Model_Assumptions_LEYP-Water.md* with the same
   content in the vault's own layout: no H1 title, final line
   `Cite as Join key: \`Model_Assumptions_Water\``. Section 9 is included or not per D1.
4. **Check.** A script lists every number in Plate 2 and Note 4/4a that has a counterpart in
   the updated document, and confirms they agree.
5. **Commit and push** the repo copy. Send you the vault version to paste over the old note.
   I can't write into your vault.

---

## 5. Decisions for you

| # | Question | Recommendation |
|---|---|---|
| D1 | Section 9 of the repo copy defines the selection rules, the plateau, average spend, the per-strategy plans and the sensitivity sweep. The vault note doesn't have it. Include it? Plate 2 and Note 4 rely on those definitions | **Include it**, so the knee, the plateau and "average spend" have a citable definition |
| D2 | "2–5× typical utility practice" is unsourced. Tag it "verify before citing" in both the assumptions note and Note 4a, or should I look for a published source? | **Tag it now**; a source search can follow separately if you want one |
| D3 | Which copy is the source of truth? | **The repo copy**, with the vault note regenerated from it. The header would say so, so a stale vault copy is easy to spot |
| D4 | The HDPE re-eligibility at about half its average life (2.7): document it as a limit only, or also open an item to revisit the condition clock for replacements? | **Document it, and add an open item (OPEN_ITEMS.md)**. Changing the model would move every result, so it is a separate decision |
