# Metrics And Economics

## Core Formulas

Use the platform's exact displayed definitions where available.

```text
CTR = clicks / impressions
CVR = transactions / qualified clicks
CPA = spend / transactions
payment_ROI = attributed_payment_GMV / spend
net_ROI = attributed_net_GMV / spend
refund_rate = refunded_GMV / payment_GMV
settlement_rate = settled_GMV / payment_GMV
```

Approximate break-even ROI:

```text
contribution_margin_rate =
  (recognized_revenue
   - product_cost
   - logistics
   - commission
   - platform/payment_fees
   - expected_after_sales_cost) / recognized_revenue

break_even_net_ROI = 1 / contribution_margin_rate
```

If margin is 40%, break-even net ROI is approximately 2.5. This is an economic scenario, not a platform target recommendation.

## Attribution Discipline

Before comparison record:

- payment vs net/settled conversion
- click/view/live attribution
- same-day vs delayed attribution
- reporting timezone
- data refresh delay
- live-session boundary
- account vs plan vs material scope

Do not compare a real-time payment ROI with a settled historical net ROI without adjustment.

## Marginal Decisions

Average ROI can hide deterioration. For a change:

```text
marginal_ROI = incremental_net_GMV / incremental_spend
```

Prefer controlled observation around a change. Record pre/post windows and confounders such as host change, SKU change, coupon, stock, or material rotation.

## Confidence

Raise confidence when:

- multiple transactions support the signal
- the signal repeats across comparable periods
- net and payment quality agree
- the result survives a moderate spend increase
- creative diagnosis agrees with behavioral data

Lower confidence when:

- only one order drives ROI
- reporting is delayed
- live-room state changed
- mixed products/materials obscure attribution
- refund data is immature
- a plan was edited multiple times in one window

