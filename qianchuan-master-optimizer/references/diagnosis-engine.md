# Diagnosis Engine

## Contents

1. Data contract
2. Funnel tree
3. Evidence thresholds
4. Action priority
5. Material grading
6. Common false diagnoses

## Data Contract

Capture when available:

- identity: account, advertiser/Qianchuan ID, shop, product/SKU, plan/project/task/material IDs
- context: date range, live session, promotion product, attribution window, refresh time
- delivery: status, budget, ROI target/bid, spend, impressions, reach, frequency
- creative: video ID/name, duration, 2s/3s/5s hold, completion, CTR
- acceptance: live entry, stay, interaction, product exposure/click, page engagement
- transaction: orders, GMV, AOV, CPA, CVR, payment ROI
- quality: net GMV, net ROI, refund rate, one-hour refund, settlement rate
- economics: gross/contribution margin, logistics, commission, platform fees

Mark missing fields. Do not silently substitute payment ROI for net ROI.

## Funnel Tree

Diagnose the earliest broken stage:

1. **Eligibility/state**
   - live started, product available, stock, coupon, review, account balance, plan enabled, schedule active.
2. **Delivery**
   - spending pace, learning status, ROI/bid constraint, budget constraint, audience/material supply.
3. **Attention**
   - opening hold, meaningful watch, CTR.
4. **Intent quality**
   - qualified clicks, room entry quality, product interest.
5. **Acceptance**
   - room stay, host/product match, page clarity, price and offer.
6. **Transaction**
   - CVR, orders, CPA, payment ROI.
7. **Quality/profit**
   - net ROI, refund, settlement, contribution profit.

Never repair a later stage when an earlier stage is clearly broken.

## Evidence Thresholds

Avoid universal percentage cutoffs. Use:

- account historical baseline
- same product and traffic mode
- comparable time slot/live session
- mature winners vs current candidate
- minimum economic exposure

Evidence states:

- `insufficient`: too little spend/events or conversion delay.
- `directional`: enough for a cautious creative or room adjustment.
- `actionable`: repeated signal or loss exceeds agreed stop threshold.
- `confirmed`: stable across time, cohorts, or repeated tests.

Default economic exposure for a no-order stop candidate:

`spend / acceptable_CPA`

Interpret cautiously:

- below 0.5x: usually observe unless obvious compliance/state failure.
- 0.5-1.0x: directional.
- 1.0-1.5x: strong warning.
- above 1.5x with no qualified downstream signal: actionable stop/remake candidate.

Use user economics when available. Do not treat this as a platform rule.

## Action Priority

Rank actions by:

`expected profit impact x confidence x reversibility / implementation cost`

Priority order often becomes:

1. broken stock/coupon/product/live state
2. misleading or weak creative
3. live-room/page acceptance
4. wasteful material/task isolation
5. ROI/budget/bid setting
6. audience expansion
7. large-scale structural rebuild

## Material Grading

Grade by role and maturity, not one global S/A/B/C line.

- `Scout`: low spend, promising attention; needs conversion test.
- `Converter`: proven transaction efficiency.
- `Scaler`: proven net ROI and spend capacity.
- `Support`: improves room entry, trust, or retargeting but is not a direct scaler.
- `Refund risk`: payment conversion exists but net/settlement quality is weak.
- `Fatigued`: historical winner with deteriorating marginal efficiency.
- `Reject`: structurally weak, misleading, noncompliant, or repeatedly unprofitable.

For each material state:

- evidence
- current job
- next action
- maximum test exposure
- remake instruction

## Common False Diagnoses

- “CTR low, increase bid”: attention failure is not fixed by paying more.
- “CTR high, scale”: high CTR can be curiosity or wrong-buyer traffic.
- “ROI high, add budget”: low spend/high ROI may be sparse conversions.
- “GMV increased, optimization worked”: verify incrementality, net ROI, and refund.
- “Plan cannot spend, lower ROI target”: first inspect live state, material supply, eligibility, and conversion delay.
- “One material is best”: isolate product, placement, task, and attribution effects.
- “Live room is weak”: distinguish bad traffic from bad acceptance using organic vs paid cohorts when possible.

