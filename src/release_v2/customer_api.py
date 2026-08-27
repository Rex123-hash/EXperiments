"""Candidate V2 customer request normalization."""

from __future__ import annotations


def resolve_account_id(payload: dict[str, str]) -> str | None:
    """Resolve the V2 account identifier accepted by this candidate."""

    return payload.get("accountId") or payload.get("customerId")
