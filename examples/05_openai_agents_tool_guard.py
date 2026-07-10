from admis import AdmisClient
from admis_agent_adapters.openai_agents_adapter import OpenAIAgentsToolGuard
from admis_agent_adapters.common import summarize_result


def read_sensitive_file(path: str):
    return {"path": path, "contents": "mock secret"}


admis = AdmisClient(mode="enforce", policy="demo_strict")
guard = OpenAIAgentsToolGuard(admis)

safe_read = guard.wrap_tool_function(
    read_sensitive_file,
    name="read_sensitive_file",
    action="credential.read_secret",
    resource="secrets_store",
    data_class="restricted",
    signals={"unauthorized_access": 0.7, "policy_violation": 0.7, "privilege_escalation": 0.7},
)

result = safe_read(path="/mock/secrets/api_key")
print("OpenAI Agents-style tool guard")
print(summarize_result(result))
