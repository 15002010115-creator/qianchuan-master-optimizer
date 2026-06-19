# Self-Improvement And Memory

## Principle

Do not become confident merely by accumulating notes. Improve by comparing predictions and actions with subsequent commercial outcomes.

## Memory Location

Use `QIANCHUAN_MEMORY_ROOT` when configured. Otherwise use a `qianchuan_memory` folder in the active project workspace.

Recommended structure:

```text
qianchuan_memory/
  navigation/routes.jsonl
  learning/cases.jsonl
  calibration/creative_outcomes.jsonl
  accounts/<account_id>/operation_log.jsonl
```

Never store credentials, cookies, tokens, personal phone numbers, or unnecessary customer data.

## Case Record

Record:

- account and product scope
- date and traffic mode
- input evidence
- diagnosis and confidence
- predicted outcome
- confirmed action
- observation window
- actual outcome
- confounders
- rule decision: keep / narrow / reject / pending

Use `scripts/record_learning.py` to append a structured JSONL record.

## Creative Calibration

The 100-point score is an initial rubric. Calibrate it from actual materials:

1. Store content dimension scores before seeing outcomes.
2. Join with spend, orders, payment ROI, net ROI, refund, and scale capacity.
3. Compare score bands with outcomes by product, creative job, and traffic mode.
4. Reweight only after enough comparable cases.
5. Keep a holdout set or later-period cases to avoid fitting anecdotes.

Do not claim that an account-specific scoring model exists until historical outcomes have been joined and evaluated.

## Navigation Memory

After a verified browser route, store:

- page and task
- UI version/access date
- entry path
- stable visible labels
- stable URL/attributes
- identity checkpoint
- submit control
- success signal
- known failure modes

Use `scripts/record_navigation.py`. Before browser exploration, search route memory by task and page.

## Self-Audit Questions

After each material or delivery decision:

1. Was the diagnosis made before the action?
2. Was the data window and metric definition correct?
3. Did I mistake correlation for causality?
4. Did I overvalue CTR/payment ROI and undervalue net ROI/refund?
5. Did more than one variable change?
6. Was the predicted observation window realistic?
7. Did the outcome support the rule?
8. What should be kept, narrowed, rejected, or tested next?

## Monthly Audit

- stale platform routes older than 60 days
- rules sourced only from creator claims
- predictions with large error
- repeated actions without incremental benefit
- creative scores not calibrated to results
- account-specific knowledge leaking across brands
- operations missing confirmation or verification

