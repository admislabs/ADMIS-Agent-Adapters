from __future__ import annotations

from typing import Any, Callable, Optional

from admis import AdmisClient, GuardedResult
from .common import GuardMetadata, make_guarded_callable


class GuardedToolProxy:
    """Framework-neutral proxy for LangChain-style tool objects.

    This preview avoids a hard LangChain dependency. It supports callable tools,
    objects with a .func attribute, and objects commonly invoked with .invoke().
    """

    def __init__(self, original: Any, guarded: Callable[..., GuardedResult], name: str) -> None:
        self.original = original
        self.guarded = guarded
        self.name = name
        self.description = getattr(original, "description", "ADMIS guarded tool")

    def __call__(self, *args: Any, **kwargs: Any) -> GuardedResult:
        return self.guarded(*args, **kwargs)

    def invoke(self, input: Any = None, **kwargs: Any) -> GuardedResult:
        if input is None:
            return self.guarded(**kwargs)
        if isinstance(input, dict):
            return self.guarded(**input, **kwargs)
        return self.guarded(input, **kwargs)


class LangChainToolGuard:
    """Adapter shape for LangChain-style tools."""

    def __init__(self, client: AdmisClient, *, default_policy_context: Optional[dict[str, Any]] = None) -> None:
        self.client = client
        self.default_policy_context = default_policy_context or {}

    def wrap_tool(
        self,
        tool: Any,
        *,
        action: Optional[str] = None,
        resource: Optional[str] = None,
        agent_id: str = "agent://langchain",
        data_class: str = "unknown",
        destination: Optional[str] = None,
        signals: Optional[dict[str, float]] = None,
        metadata: Optional[dict[str, Any]] = None,
    ) -> GuardedToolProxy | Callable[..., GuardedResult]:
        name = getattr(tool, "name", getattr(tool, "__name__", "langchain_tool"))
        func = getattr(tool, "func", tool)
        if not callable(func):
            raise TypeError("LangChainToolGuard expects a callable tool or object with callable .func")

        guarded = make_guarded_callable(
            client=self.client,
            func=func,
            metadata=GuardMetadata(
                action=action or f"langchain.tool.{name}",
                resource=resource,
                agent_id=agent_id,
                surface="langchain_tool_call",
                data_class=data_class,
                destination=destination,
            ),
            context={**self.default_policy_context, "framework": "langchain", "tool_name": name},
            signals=signals,
            extra_metadata=metadata,
        )
        if callable(tool) and not hasattr(tool, "func"):
            return guarded
        return GuardedToolProxy(tool, guarded, name)

    def wrap_tools(self, tools: list[Any], **kwargs: Any) -> list[Any]:
        return [self.wrap_tool(tool, **kwargs) for tool in tools]
