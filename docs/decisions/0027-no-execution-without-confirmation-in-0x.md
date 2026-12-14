# ADR-027: No execution without confirmation in 0.x

**Date:** 2026-10-11
**Status:** accepted

**Recorded:** retroactively on 2026-11-10 (decided 2026-11-09). The record of the decision
names only the choice; the options below are the
alternatives it rules out.

## Context

W-05 requires a human to approve a plan. The question was whether a mode that runs a plan without
confirmation is excluded for good or only while the product is refined.

## Options considered

- A) excluded in the 0.x versions, not permanently (chosen);
- B) excluded permanently.

## Decision

A: every execution in 0.x needs confirmation; the exclusion is not a permanent design rule.

## Consequences

[PRD 7.3](../PRD.md#73-out-of-scope) (today: "before version 1.0"), [ARCHITECTURE 1.1](../ARCHITECTURE.md#11-principles), 1.2, 6.3 and chapter 10.
