#!/usr/bin/env python3
"""Produce evidence-aware Qianchuan bottleneck candidates from JSON metrics."""

from __future__ import annotations

import argparse
import json
from pathlib import Path


def value(data: dict, key: str):
    raw = data.get(key)
    return None if raw in ("", None) else float(raw)


def add(findings: list[dict], stage: str, signal: str, action: str, confidence: str):
    findings.append(
        {
            "stage": stage,
            "signal": signal,
            "recommended_investigation": action,
            "confidence": confidence,
        }
    )


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("metrics", type=Path, help="JSON file with current and optional baseline metrics")
    args = parser.parse_args()
    data = json.loads(args.metrics.read_text(encoding="utf-8"))
    current = data.get("current", data)
    baseline = data.get("baseline", {})
    findings: list[dict] = []
    warnings: list[str] = []

    spend = value(current, "spend") or 0
    orders = value(current, "orders") or 0
    acceptable_cpa = value(current, "acceptable_cpa")
    exposure = spend / acceptable_cpa if acceptable_cpa else None
    payment_roi = value(current, "payment_roi")
    net_roi = value(current, "net_roi")
    cvr = value(current, "cvr")

    transaction_fields_trusted = True
    if orders == 0 and any(metric not in (None, 0) for metric in (cvr, payment_roi, net_roi)):
        warnings.append(
            "orders is 0 while CVR/ROI is non-zero; verify scope, attribution window, "
            "refresh time, and metric definitions before transaction diagnosis"
        )
        transaction_fields_trusted = False

    for key, stage, action in [
        ("hold_3s", "attention", "inspect and replace the first 0-3 seconds"),
        ("ctr", "intent", "check product recognition, buyer qualification, and CTA"),
        ("cvr", "transaction", "inspect offer, product page/live acceptance, price, SKU, and trust"),
        ("net_roi", "profit", "inspect refunds, settlement, SKU economics, and misleading promise"),
    ]:
        if key in {"cvr", "net_roi"} and not transaction_fields_trusted:
            continue
        cur = value(current, key)
        base = value(baseline, key)
        if cur is not None and base and cur < base * 0.8:
            add(
                findings,
                stage,
                f"{key} is {cur:.4g}, below 80% of comparable baseline {base:.4g}",
                action,
                "medium" if orders < 5 else "high",
            )

    if transaction_fields_trusted and payment_roi and net_roi and net_roi < payment_roi * 0.8:
        add(
            findings,
            "quality",
            f"net ROI {net_roi:.3g} materially trails payment ROI {payment_roi:.3g}",
            "inspect refund timing, settlement, promise accuracy, product quality, and fulfillment",
            "high" if orders >= 10 else "medium",
        )

    if orders == 0 and exposure is not None and exposure >= 1:
        add(
            findings,
            "transaction",
            f"no orders after {exposure:.2f}x acceptable-CPA exposure",
            "stop or remake candidate unless attribution is delayed or downstream intent is strong",
            "high" if exposure >= 1.5 else "medium",
        )

    output = {
        "input": str(args.metrics.resolve()),
        "economic_exposure_multiple": exposure,
        "data_warnings": warnings,
        "findings": findings,
        "note": "These are diagnostic candidates, not automatic spend actions. Validate context and request confirmation before write actions.",
    }
    print(json.dumps(output, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
