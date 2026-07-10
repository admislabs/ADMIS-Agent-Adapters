from __future__ import annotations

from typing import Any, Callable, Optional

from admis import AdmisClient, GuardedResult


class MCPToolGuard:
    """Adapter shape for guarding MCP-style tool dispatch.

    The dispatch function should accept tool_name and arguments, or any custom
    signature chosen by the developer. This preview keeps the pattern local and
    framework-neutral.
    """

    def __init__(self, client: AdmisClient) -> None:
        self.client = client

    def wrap_dispatcher(
        self,
        dispatcher: Callable[..., Any],
        *,
        agent_id: str = "agent://mcp-client",
        default_resource: Optional[str] = None,
        data_class: str = "unknown",
        destination: Optional[str] = None,
    ) -> Callable[..., GuardedResult]:
        def guarded_dispatch(tool_name: str, arguments: Optional[dict[str, Any]] = None, **kwargs: Any) -> GuardedResult:
            arguments = arguments or {}
            action = f"mcp.tool.{tool_name}"
            safe_dispatch = self.client.guard_tool(
                lambda **inner_kwargs: dispatcher(tool_name, inner_kwargs),
                action=action,
                resource=default_resource or tool_name,
                agent_id=agent_id,
                surface="mcp_tool_dispatch",
                data_class=data_class,
                destination=kwargs.get("destination", destination),
                context={"framework": "mcp", "tool_name": tool_name, "argument_keys": list(arguments.keys())},
                signals=kwargs.get("signals", {}),
                metadata=kwargs.get("metadata", {}),
            )
            return safe_dispatch(**arguments)
        return guarded_dispatch
