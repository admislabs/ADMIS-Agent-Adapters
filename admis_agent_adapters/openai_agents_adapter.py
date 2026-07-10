from __future__ import annotations

from typing import Any, Callable, Optional

from admis import AdmisClient, GuardedResult
from .common import GuardMetadata, make_guarded_callable


class OpenAIAgentsToolGuard:
    """Adapter shape for OpenAI Agents-style tool functions.

    This preview does not depend on the OpenAI Agents SDK. It demonstrates how
    a tool function can be wrapped before registration with an agent runtime.
    """

    def __init__(self, client: AdmisClient) -> None:
        self.client = client

    def wrap_tool_function(
        self,
        tool_fn: Callable[..., Any],
        *,
        name: Optional[str] = None,
        action: Optional[str] = None,
        resource: Optional[str] = None,
        agent_id: str = "agent://openai-agents",
        data_class: str = "unknown",
        destination: Optional[str] = None,
        signals: Optional[dict[str, float]] = None,
        metadata: Optional[dict[str, Any]] = None,
    ) -> Callable[..., GuardedResult]:
        tool_name = name or getattr(tool_fn, "__name__", "openai_agents_tool")
        return make_guarded_callable(
            client=self.client,
            func=tool_fn,
            metadata=GuardMetadata(
                action=action or f"openai_agents.tool.{tool_name}",
                resource=resource,
                agent_id=agent_id,
                surface="openai_agents_tool_call",
                data_class=data_class,
                destination=destination,
            ),
            context={"framework": "openai_agents", "tool_name": tool_name},
            signals=signals,
            extra_metadata=metadata,
        )
