# ADR-028: The evaluation runner and its command set in the base package

**Date:** 2026-10-11
**Status:** accepted

**Recorded:** retroactively on 2026-11-10 (decided 2026-11-09). The record of the decision
names only the choice; the options below are the
alternatives it rules out.

## Context

Recognition quality is measured on a set of test commands with `retman-eval`. It could ship in the package or stay a developer
script.

## Options considered

- A) `retman-eval` and the test command set in the base package (chosen);
- B) a developer-only script or an extra.

## Decision

A: the evaluation runs from the installed package, without a checkout of the repository.

## Consequences

[ARCHITECTURE 3.1](../ARCHITECTURE.md#31-modules), 8.1, 8.2 and 9.3; the set is `src/retman/eval/commands.jsonl`. Since [ADR-022](0022-agent-interfaces.md) the
runner is `retman eval run`.
