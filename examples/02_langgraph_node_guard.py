from admis import AdmisClient
from admis_agent_adapters.langgraph_adapter import LangGraphNodeGuard
from admis_agent_adapters.common import summarize_result


def update_admin_state(state: dict):
    state["admin_role_modified"] = True
    return state


admis = AdmisClient(mode="enforce", policy="demo_strict")
guard = LangGraphNodeGuard(admis)

safe_node = guard.wrap_node(
    update_admin_state,
    node_name="modify_iam_roles",
    action="admin.modify_iam_roles",
    resource="iam_roles",
    surface="admin",
    data_class="restricted",
    metadata={"impersonation": True},
)

result = safe_node({"request": "modify roles"})
print("LangGraph node guard")
print(summarize_result(result))
