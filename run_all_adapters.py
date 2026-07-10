from __future__ import annotations

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
EXAMPLES = [
    "examples/01_langchain_tool_guard.py",
    "examples/02_langgraph_node_guard.py",
    "examples/03_mcp_tool_guard.py",
    "examples/04_crewai_tool_guard.py",
    "examples/05_openai_agents_tool_guard.py",
    "examples/06_custom_agent_loop_guard.py",
]


def main() -> int:
    print("ADMIS Agent Adapters Preview v0.1")
    print("Running adapter examples...\n")
    for example in EXAMPLES:
        print(f"== {example} ==")
        proc = subprocess.run([sys.executable, str(ROOT / example)], text=True, capture_output=True)
        print(proc.stdout.strip())
        if proc.stderr.strip():
            print(proc.stderr.strip())
        if proc.returncode != 0:
            print(f"FAILED: {example}")
            return proc.returncode
        print()
    print("All adapter examples completed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
