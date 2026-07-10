# Package Manifest

## Package

**ADMIS Agent Adapters Preview v0.1**

## Purpose

This package provides lightweight security adapter patterns for integrating ADMIS Action Guard with common AI agent frameworks and custom agent loops.

## Included files

```text
admis_agent_adapters_preview_v0_1/
  README.md
  PACKAGE_MANIFEST.md
  ADAPTER_MATRIX.md
  SAFETY.md
  pyproject.toml

  admis_agent_adapters/
    __init__.py
    common.py
    langchain_adapter.py
    langgraph_adapter.py
    mcp_adapter.py
    crewai_adapter.py
    openai_agents_adapter.py
    custom_python_adapter.py

  examples/
    01_langchain_tool_guard.py
    02_langgraph_node_guard.py
    03_mcp_tool_guard.py
    04_crewai_tool_guard.py
    05_openai_agents_tool_guard.py
    06_custom_agent_loop_guard.py

  docs/
    01_AGENT_ADAPTERS_GUIDE.md
    02_FRAMEWORK_INTEGRATION_PATTERNS.md
    03_ADAPTER_DESIGN_CONTRACT.md
    04_CUSTOM_AGENT_LOOP_GUIDE.md

  tests/
    test_adapters.py

  run_all_adapters.py
```

## Assumption

This package assumes **ADMIS Action Guard** is installed first.

