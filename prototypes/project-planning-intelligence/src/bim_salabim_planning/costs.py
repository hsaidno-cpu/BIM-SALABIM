# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from decimal import Decimal
from .models import CostEstimate, CostLine


def estimate_cost(lines: tuple[CostLine, ...] | list[CostLine], *, expected_currency: str,
                  expected_region: str | None = None) -> CostEstimate:
    """Price only source-backed lines; unknown rates are explicitly unpriced."""
    currencies = {line.currency for line in lines}
    if currencies and currencies != {expected_currency}:
        raise ValueError(f"Mixed or unexpected currencies: {sorted(currencies)}; expected {expected_currency}")
    unpriced: list[str] = []
    total = Decimal("0")
    dates: set[str] = set()
    for line in lines:
        valid_source = bool(line.price_source and line.price_source.locator and line.price_source.evidence_state.value in {"SOURCE_VERIFIED", "OBSERVED"})
        valid_region = bool(line.region and (expected_region is None or line.region == expected_region))
        valid_date = bool(line.price_date)
        if line.unit_rate is None or not (valid_source and valid_region and valid_date):
            unpriced.append(line.item_id)
            continue
        total += line.quantity * line.unit_rate
        dates.add(line.price_date or "")
    status = "UNPRICED" if lines and not total and unpriced else ("PARTIAL" if unpriced else "PRICED_WITH_SOURCE_BASIS")
    return CostEstimate(
        status=status,
        currency=expected_currency,
        priced_subtotal=total,
        unpriced_item_ids=tuple(unpriced),
        priced_line_count=len(lines) - len(unpriced),
        total_line_count=len(lines),
        price_region=expected_region,
        price_dates=tuple(sorted(d for d in dates if d)),
    )
