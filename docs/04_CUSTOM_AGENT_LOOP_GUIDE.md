# Custom Agent Loop Guide

Custom agent loops often follow a simple pattern:

```text
observe -> reason -> select tool -> execute tool -> observe result
```

ADMIS should sit between `select tool` and `execute tool`.

Use `guard_callable()` or `guard_loop_step()` to wrap any Python function before an agent loop can execute it.

Example:

```python
safe_step = guard_loop_step(
    client=admis,
    step_fn=execute_shell_command,
    step_name="shell_execute",
    resource="production_host",
    policy="demo_strict",
)
```
