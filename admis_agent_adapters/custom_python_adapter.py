from __future__ import annotations

from typing import Any, Callable, Optional

from admis import AdmisClient, GuardedResult
from .common import GuardMetadata, make_guarded_callable


def guard_callable(
    *,
    client: AdmisClient,
    func: Callable[..., Any],
    action: str,
    resource: Optional[str] = None,
    agent_id: str = "agent://custom-python",
    actor_type: str = "agent",
    surface: str = "tool_call",
    auth_strength: str = "mfa",
    trust_level: float = 0.75,
    data_class: str = "unknown",
    destination: Optional[str] = None,
    context: Optional[dict[str, Any]] = None,
    signals: Optional[dict[str, float]] = None,
    metadata: Optional[dict[str, Any]] = None,
) -> Callable[..., GuardedResult]:
    """Guard a plain Python callable before execution."""
    return make_guarded_callable(
        client=client,
        func=func,
        metadata=GuardMetadata(
            action=action,
            resource=resource,
            agent_id=agent_id,
            actor_type=actor_type,
            surface=surface,
            auth_strength=auth_strength,
            trust_level=trust_level,
            data_class=data_class,
            destination=destination,
        ),
        context=context,
        signals=signals,
        extra_metadata=metadata,
    )


def guard_loop_step(
    *,
    client: AdmisClient,
    step_fn: Callable[..., Any],
    step_name: str,
    resource: Optional[str] = None,
    **kwargs: Any,
) -> Callable[..., GuardedResult]:
    """Guard one step inside a custom ReAct or planner/executor loop."""
    return guard_callable(
        client=client,
        func=step_fn,
        action=f"custom_loop.{step_name}",
        resource=resource,
        surface="agent_loop",
        **kwargs,
    )
