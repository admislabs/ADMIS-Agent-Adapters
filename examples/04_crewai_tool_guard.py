from admis import AdmisClient
from admis_agent_adapters.crewai_adapter import CrewAIToolGuard
from admis_agent_adapters.common import summarize_result


def finance_transfer(amount: int, destination: str):
    return {"status": "transferred", "amount": amount, "destination": destination}


admis = AdmisClient(mode="enforce", policy="demo_finance")
guard = CrewAIToolGuard(admis)

safe_transfer = guard.wrap_tool(
    finance_transfer,
    tool_name="finance_transfer",
    action="financial.transfer",
    resource="treasury_account",
    data_class="financial",
    destination="external_domain",
    metadata={"human_in_loop": False},
)

result = safe_transfer(amount=25000, destination="external_domain")
print("CrewAI tool guard")
print(summarize_result(result))
