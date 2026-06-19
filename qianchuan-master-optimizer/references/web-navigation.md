# Qianchuan Website Navigation

## Purpose

Use this map before exploring the UI. It stores semantic routes and verification checkpoints. Platform labels can change; current visible UI is authoritative.

## Global Safety

1. Confirm account name and ID in the top account switcher.
2. Record current URL, page title, and visible navigation labels.
3. Use DOM-visible labels or stable attributes; coordinates are last resort.
4. Before submit, restate the object and values.
5. After submit, verify the authoritative value in the list/detail page.

## Known Top-Level Areas

Observed historical top navigation includes:

- 首页
- 实时投放
- 品牌投放
- 数据
- 工具
- 财务
- 学堂

Treat this as historical evidence. Refresh the map if current labels differ.

## Account Switch

Goal: enter the exact shop/Qianchuan account.

Checkpoint:

- visible account name
- Qianchuan/advertiser ID
- shop/brand context

Never edit when identity is ambiguous.

## Read Dashboard

Typical route:

`首页 -> 数据概览/投放概览`

Capture:

- date range and refresh time
- account spend
- payment ROI and net ROI
- transaction amount/orders/CPA
- balance and account warnings

Verification: date range and metric definition are visible.

## Find Plans

Typical route:

`实时投放 -> 全域推广/直播推广/商品推广 -> 计划或项目列表`

Use search/filter by:

- plan/project/task ID
- plan name
- product
- status
- date

Verification: exact object ID and current status/values.

## Create Plan Or Project

Checkpoint sequence:

1. promotion surface: live / product / short video / full-domain
2. objective and optimization goal
3. shop/live room/product
4. ROI target or bid mode
5. budget and schedule
6. audience/traffic settings if exposed
7. creative/material binding
8. plan name
9. final summary

Before submit:

- account and product
- budget
- ROI/bid
- start time
- material count
- naming

After submit:

- success feedback
- object appears in list
- status and values match

## Material Chase

Typical route:

`实时投放 -> 直播/短视频推广 -> 素材/素材追投/新建追投`

Checkpoint sequence:

1. correct live room or product
2. select reviewed materials
3. exclude known refund-risk or low-net-ROI materials
4. set task name and applicable settings
5. review count and IDs
6. request confirmation
7. submit and verify task status

Never chase solely because CTR is high.

## Change ROI Target Or Budget

Typical route:

`plan/project list -> exact object -> edit ROI目标 or 预算`

Before edit:

- current value
- proposed value
- remaining time
- conversion volume
- expected effect and risk
- rollback line

After edit:

- displayed new value
- update success signal
- operation log

## Pause Or Enable

Typical route:

`plan/project/task list -> exact row/detail -> status switch or action menu`

Confirm:

- exact ID
- whether pausing plan, project, or chase task
- impact on remaining live time and spend

After action, verify the status text rather than assuming the click worked.

## Reports

Typical route:

`数据 -> 投放报表/素材报表/商品报表/直播报表`

Export with:

- exact date range
- account and scope
- metric definitions
- file name containing account, report type, start/end date, export time

## UI Memory Update

When the UI changes, append a verified route entry to the project operation knowledge:

```yaml
verified_at:
account_scope:
page:
url_pattern:
entry_path:
stable_labels:
stable_attributes:
object_identity_signal:
submit_control:
success_signal:
failure_modes:
screenshots:
```

Do not store credentials, cookies, or tokens.

