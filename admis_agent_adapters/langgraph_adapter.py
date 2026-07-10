from __future__ import annotations

from typing import Any, Callable, Optional

from admis import AdmisClient, GuardedResult
from .common import GuardMetadata, make_guarded_callable


class LangGraphNodeGuard:
    """Adapter shape for guarding LangGraph-style nodes or execution steps."""

    def __init__(self, client: AdmisClient) -> None:
        self.client = client

    def wrap_node(
        self,
        node_fn: Callable[..., Any],
        *,
        node_name: str,
        action: Optional[str] = None,
        resource: Optional[str] = None,
        agent_id: str = "agent://langgraph",
        surface: str = "langgraph_node",
        data_class: str = "unknown",
        destination: Optional[str] = None,
        signals: Optional[dict[str, float]] = None,
        metadata: Optional[dict[str, Any]] = None,
    ) -> Callable[..., GuardedResult]:
        return make_guarded_callable(
            client=self.client,
            func=node_fn,
            metadata=GuardMetadata(
                action=action or f"langgraph.node.{node_name}",
                resource=resource,
                agent_id=agent_id,
                surface=surface,
                data_class=data_class,
                destination=destination,
            ),
            context={"framework": "langgraph", "node_name": node_name},
            signals=signals,
            extra_metadata=metadata,
        )
