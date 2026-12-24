# ADR-035: Retman paused: no PMAXTP, Obserwator held to its pin

**Date:** 2026-12-24
**Status:** accepted; amends [ADR-017](../DECISIONS.md#adr-017-all-of-imgwtools-in-v01-and-two-stage-recognition)

## Context

Retman works with the commits of Kartograf, Obserwator and Hydrolog of November 2026 that its
`tools` group pins. The names of the tools' commands and of the fields in their results are still
changing, so a move to the newer tools now would have to be repeated. Two things are wrong
meanwhile:

- IMGW-PIB replaced the PMAXTP atlas in November 2026. The former address, which the pinned
  Obserwator asks, goes on answering with the values of 1986–2015, so Retman would give a
  superseded design rainfall without saying so.
- The declared range of Obserwator, `<4`, accepted 3.12.0, whose provider names Retman does not
  know. The ranges of Kartograf and Hydrolog, `<0.9`, already refuse the newer tools.

## Options considered

- A) Follow the newer tools now, and again after each change of names.
- B) A notice alone.
- C) A pause: a notice, no PMAXTP, and only the versions Retman was written for.
- D) An archived repository.

## Decision

C.

1. The README, `AGENTS.md` and `llms.txt` begin with the notice of the pause. Nogat's registry
   gives the project the status `paused`.
2. No operation calls a `pmaxtp` command of Obserwator, not even to read a stored cell, which is
   of the same atlas, and the store description offers no kind for the cells.
3. A command that asks for PMAXTP is recognised in code before any question to the model: with no
   such operation in the list, the model could take the nearest one. The error is `unsupported`,
   and its text and hint name `obserwator pmaxtp fetch` of a version newer than 3.12.0.
4. The range of Obserwator is `>=3.0.0.dev0,<3.1`. The pins stay.

## Consequences

- 18 operations of Obserwator in four categories; 14 of its 35 commands are excluded with a
  reason ([ARCHITECTURE 3.2.11](../ARCHITECTURE.md#3211-obserwator-300-operations)). The evaluation set has 719 commands.
- The extractors `point` and `grid_cell` stay for the return of the operations; none reads them now.
- A plan saved with a PMAXTP operation no longer runs. Results saved earlier stay as they are, with
  the values of the atlas of 1986–2015.
- On the return the operations come back against the present atlas, with its edition in the result
  (Nogat DEV-20.2).
