# Copies of the Nogat standard

Verbatim copies (ERR-3, AGI-4.1) of the files below. `commands-1.schema.json` and
`error_registry.json` come from the standard 1.4 on the `develop` branch of the
[Nogat](https://github.com/Daldek/Nogat) repository at commit `920603b`;
`result-1.schema.json` and `error-1.schema.json` from the standard 1.0 at commit `55a191a`:

- `error_registry.json` (Nogat `standards/error_registry.json`): error codes, exit
  codes and HTTP statuses. `src/retman/_errors.py` is generated from it with
  `uv run scripts/generate_errors.py`.
- `result-1.schema.json`, `error-1.schema.json`, `commands-1.schema.json` (Nogat
  `schemas/agent/`): the schemas of the result envelope, the error document and the
  command catalog. `tests/contract/` validates Retman's documents against them.

Do not edit these files; copy them again when the standard changes.
