from __future__ import annotations

from typing import Any, Callable, Optional

from admis import AdmisClient, GuardedResult
from .common import GuardMetadata, make_guarded_callable


class CrewAIToolGuard:
    """Adapter shape for CrewAI-style tools or task functions."""

    def __init__(self, client: AdmisClient) -> None:
        self.client = client

    def wrap_tool(
        self,
        tool: Callable[..., Any],
        *,
        tool_name: Optional[str] = None,
        action: Optional[str] = None,
        resource: Optional[str] = None,
        agent_id: str = "agent://crewai",
        data_class: str = "unknown",
        destination: Optional[str] = None,
        signals: Optional[dict[str, float]] = None,
        metadata: Optional[dict[str, Any]] = None,
    ) -> Callable[..., GuardedResult]:
        name = tool_name or getattr(tool, "__name__", "crewai_tool")
        return make_guarded_callable(
            client=self.client,
            func=tool,
            metadata=GuardMetadata(
                action=action or f"crewai.tool.{name}",
                resource=resource,
                agent_id=agent_id,
                surface="crewai_tool_call",
                data_class=data_class,
                destination=destination,
            ),
            context={"framework": "crewai", "tool_name": name},
            signals=signals,
            extra_metadata=metadata,
        )
