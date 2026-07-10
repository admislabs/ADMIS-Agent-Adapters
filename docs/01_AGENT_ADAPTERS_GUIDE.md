# ADMIS Agent Adapters Guide

ADMIS Agent Adapters Preview shows how to insert ADMIS Action Guard into agent execution surfaces.

## Core idea

Most agent frameworks eventually execute a tool, node, task, or Python callable. ADMIS adapters wrap that execution point so the proposed action is evaluated before the underlying function runs.

## Security control point

The adapter should sit immediately before execution:

```text
Agent reasoning
  -> proposed tool call
  -> ADMIS adapter
  -> ADMIS Action Guard decision
  -> execute, constrain, escalate, quarantine, block, or abort
```

## Design principle

The adapter should be thin. It should convert framework-native calls into ADMIS action metadata, then delegate security decisioning to ADMIS Action Guard or future hosted ADMIS services.
