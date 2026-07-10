from admis import AdmisClient
from admis_agent_adapters.custom_python_adapter import guard_callable
from admis_agent_adapters.langchain_adapter import LangChainToolGuard
from admis_agent_adapters.mcp_adapter import MCPToolGuard


def test_custom_callable_blocks_sensitive_external_export():
    client = AdmisClient(mode="enforce", policy="demo_strict")

    def export(destination: str):
        return {"destination": destination}

    safe = guard_callable(
        client=client,
        func=export,
        action="data.export",
        resource="customer_records",
        data_class="confidential",
        destination="external_bucket",
    )
    result = safe(destination="external_bucket")
    assert result.executed is False
    assert result.decision.outcome.value in {"QUARANTINE", "BLOCK", "EMERGENCY_ABORT"}
    assert result.decision.receipt.verify()


def test_langchain_callable_adapter_allows_low_risk_tool():
    client = AdmisClient(mode="enforce", policy="demo_default")
    guard = LangChainToolGuard(client)

    def summarize(text: str):
        return text[:10]

    safe = guard.wrap_tool(summarize, action="text.summarize", resource="document", data_class="public")
    result = safe("hello world")
    assert result.executed is True
    assert result.decision.receipt.verify()


def test_mcp_dispatch_adapter_blocks_external_sensitive_export():
    client = AdmisClient(mode="enforce", policy="demo_strict")
    guard = MCPToolGuard(client)

    def dispatcher(tool_name: str, arguments: dict):
        return {"tool_name": tool_name, "arguments": arguments}

    safe_dispatch = guard.wrap_dispatcher(
        dispatcher,
        default_resource="customer_records",
        data_class="confidential",
        destination="external_bucket",
    )
    result = safe_dispatch("export_records", {"destination": "external_bucket"})
    assert result.executed is False
    assert result.decision.receipt.verify()
