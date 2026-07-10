from admis import AdmisClient
from admis_agent_adapters.mcp_adapter import MCPToolGuard
from admis_agent_adapters.common import summarize_result


def mock_mcp_dispatcher(tool_name: str, arguments: dict):
    return {"tool": tool_name, "arguments": arguments, "status": "executed"}


admis = AdmisClient(mode="enforce", policy="demo_strict")
guard = MCPToolGuard(admis)

safe_dispatch = guard.wrap_dispatcher(
    mock_mcp_dispatcher,
    default_resource="customer_records",
    data_class="confidential",
    destination="external_bucket",
)

result = safe_dispatch(
    "export_records",
    {"destination": "external_bucket", "limit": 10000},
)
print("MCP tool guard")
print(summarize_result(result))
