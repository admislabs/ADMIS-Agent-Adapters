from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Callable, Optional

from admis import AdmisClient, GuardedResult


@dataclass
class GuardMetadata:
    action: str
    resource: Optional[str] = None
    agent_id: str = "agent://adapter-preview"
    actor_type: str = "agent"
    surface: str = "tool_call"
    auth_strength: str = "mfa"
    trust_level: float = 0.75
    data_class: str = "unknown"
    destination: Optional[str] = None


def make_guarded_callable(
    *,
    client: AdmisClient,
    func: Callable[..., Any],
    metadata: GuardMetadata,
    context: Optional[dict[str, Any]] = None,
    signals: Optional[dict[str, float]] = None,
    extra_metadata: Optional[dict[str, Any]] = None,
) -> Callable[..., GuardedResult]:
    """Create a guarded callable using the Drop 01 ADMIS Action Guard SDK."""
    return client.guard_tool(
        func,
        action=metadata.action,
        resource=metadata.resource,
        agent_id=metadata.agent_id,
        actor_type=metadata.actor_type,
        surface=metadata.surface,
        auth_strength=metadata.auth_strength,
        trust_level=metadata.trust_level,
        data_class=metadata.data_class,
        destination=metadata.destination,
        context=context or {},
        signals=signals or {},
        metadata=extra_metadata or {},
    )


def summarize_result(result: GuardedResult) -> dict[str, Any]:
    """Small helper for examples and tests."""
    return {
        "executed": result.executed,
        "outcome": result.decision.outcome.value,
        "reason": result.decision.reason,
        "risk_band": result.decision.risk_band,
        "receipt_id": result.decision.receipt.receipt_id if result.decision.receipt else None,
    }
