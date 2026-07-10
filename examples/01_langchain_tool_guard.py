from admis import AdmisClient
from admis_agent_adapters.langchain_adapter import LangChainToolGuard
from admis_agent_adapters.common import summarize_result


class MockLangChainTool:
    name = "export_customers"
    description = "Mock tool that would export customer records."

    def func(self, destination: str):
        return {"status": "exported", "destination": destination}


admis = AdmisClient(mode="enforce", policy="demo_strict")
guard = LangChainToolGuard(admis)

tool = MockLangChainTool()
safe_tool = guard.wrap_tool(
    tool,
    action="data.export",
    resource="customer_records",
    data_class="confidential",
    destination="external_bucket",
)

result = safe_tool.invoke({"destination": "external_bucket"})
print("LangChain tool guard")
print(summarize_result(result))
