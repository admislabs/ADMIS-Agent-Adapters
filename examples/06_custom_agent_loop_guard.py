from admis import AdmisClient
from admis_agent_adapters.custom_python_adapter import guard_loop_step
from admis_agent_adapters.common import summarize_result


def execute_shell_command(command: str):
    return {"command": command, "status": "executed"}


admis = AdmisClient(mode="simulate", policy="demo_strict")

safe_step = guard_loop_step(
    client=admis,
    step_fn=execute_shell_command,
    step_name="shell_execute",
    resource="production_host",
    agent_id="agent://custom-react-loop",
    data_class="restricted",
    signals={"lateral_movement": 0.8, "privilege_escalation": 0.7, "unauthorized_access": 0.7},
)

result = safe_step(command="mock unsafe command")
print("Custom agent loop guard")
print(summarize_result(result))
