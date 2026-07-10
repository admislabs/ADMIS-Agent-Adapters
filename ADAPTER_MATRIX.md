# Adapter Matrix

| Adapter | Purpose | Security insertion point | Status |
|---|---|---|---|
| LangChain Adapter | Wrap LangChain-style tools | Before tool invocation | Preview |
| LangGraph Adapter | Wrap graph nodes or tool execution steps | Before node execution | Preview |
| MCP Adapter | Wrap MCP-style tool dispatch | Before tool dispatch | Preview |
| CrewAI Adapter | Wrap CrewAI-style tools/tasks | Before task/tool execution | Preview |
| OpenAI Agents Adapter | Wrap OpenAI Agents-style tool functions | Before tool call execution | Preview |
| Custom Python Adapter | Wrap any Python callable | Before function execution | Preview |

## Common control flow

1. Agent proposes a tool call or execution step.
2. Adapter converts the framework-native call into an ADMIS action request.
3. ADMIS Action Guard evaluates identity, scope, context, policy, data class, destination, and sanitized risk signals.
4. ADMIS returns an outcome.
5. Adapter either executes the underlying tool or stops the action.
6. Decision receipt is returned to the developer.
