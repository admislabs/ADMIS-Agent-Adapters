# ADMIS Agent Adapters Preview v0.1

**Security adapters for guarding AI agent tool calls where developers already build.**

ADMIS Agent Adapters is the third ADMIS SDK drop. It shows how ADMIS Action Guard can be inserted into common agent execution surfaces so proposed tool calls are evaluated before execution.

This preview assumes **ADMIS Action Guard Preview v0.1** is installed first.

## Relationship to prior drops

| Drop | Name | Purpose |
|---:|---|---|
| 01 | ADMIS Action Guard Preview | Core SDK for pre-execution authorization of AI agent tool calls |
| 02 | ADMIS Threat Scenarios Preview | Safe breach-pattern simulations showing why action control matters |
| 03 | ADMIS Agent Adapters Preview | Security adapter patterns for plugging ADMIS into agent frameworks |

Drop 1 proves the wrapper works.
Drop 2 proves the security relevance.
Drop 3 proves ADMIS can sit inside the agent stacks developers already use.

## What this preview includes

- LangChain-style tool adapter
- LangGraph-style node adapter
- MCP-style tool dispatch adapter
- CrewAI-style tool/task adapter
- OpenAI Agents-style tool adapter
- Custom Python loop adapter
- Six runnable examples
- Adapter matrix
- Integration docs
- Safety guidance
- Basic tests

These adapters are intentionally lightweight and local. They demonstrate the insertion pattern while keeping production risk intelligence and enterprise connectors server-side for future drops.

## Install prerequisites

Install Drop 01 first:

```bash
git clone https://github.com/admislabs/ADMIS-Action-Guard.git
cd ADMIS-Action-Guard
python -m pip install -e .
```

Then install this adapter preview:

```bash
git clone https://github.com/admislabs/ADMIS-Agent-Adapters.git
cd ADMIS-Agent-Adapters
python -m pip install -e .
```

## Run all adapter examples

```bash
python run_all_adapters.py
```

## Run individual examples

```bash
python examples/01_langchain_tool_guard.py
python examples/02_langgraph_node_guard.py
python examples/03_mcp_tool_guard.py
python examples/04_crewai_tool_guard.py
python examples/05_openai_agents_tool_guard.py
python examples/06_custom_agent_loop_guard.py
```

## Core pattern

```python
from admis import AdmisClient
from admis_agent_adapters.custom_python_adapter import guard_callable

admis = AdmisClient(mode="enforce", policy="demo_strict")

def export_customers(destination: str):
    return {"status": "exported", "destination": destination}

safe_export = guard_callable(
    client=admis,
    func=export_customers,
    action="data.export",
    resource="customer_records",
    data_class="confidential",
    destination="external_bucket",
)

result = safe_export(destination="external_bucket")
print(result.executed)
print(result.decision.outcome.value)
print(result.decision.receipt.receipt_id)
```

## Security positioning

This is still a security drop. It is not a generic framework-integration release.

**ADMIS Agent Adapters Preview** demonstrates security insertion points across agent frameworks. The purpose is to show where ADMIS can intercept proposed tool calls before agents execute them.

Category line:

> Security adapters for agent tool execution.

Differentiation:

> Observability tells you what an agent did. ADMIS adapters help decide whether the agent is allowed to do it before it happens.
