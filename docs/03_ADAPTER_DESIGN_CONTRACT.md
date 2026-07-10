# Adapter Design Contract

Each adapter should implement the same security contract.

## Required inputs

- action
- agent_id
- resource
- actor_type
- surface
- auth_strength
- trust_level
- data_class
- destination
- context
- signals
- metadata

## Required behavior

1. Do not execute the tool before an ADMIS decision.
2. Return a `GuardedResult` or equivalent object.
3. Preserve the ADMIS decision outcome.
4. Preserve the decision receipt.
5. Avoid exposing production thresholds, weights, or scoring logic.
6. Avoid real external mutation in preview examples.

## Preview guarantee

This preview demonstrates adapter shape, not production-grade framework certification.
