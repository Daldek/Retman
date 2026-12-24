# Retman: Polish natural-language commands for the Nogat hydrology tools

> **Paused since 2026-12.** Retman works only with the versions of Kartograf, Obserwator and
> Hydrolog of November 2026 that its installation names, and those lack later corrections of
> data and formulas. Do not use its results for a design. Use the tools directly; Retman
> returns when the names of their commands and results have settled.

## What it is

Retman turns a request written in Polish into a checked plan for Kartograf (spatial data),
Obserwator (measurements) or Hydrolog (hydrological calculations). It asks for the choices
the request leaves open, shows the plan and runs the tool only after you confirm it. It is
for people who want to describe a task in their own words and review the plan before
anything is downloaded or computed.

## Installation

Prerequisites: Git, [uv](https://docs.astral.sh/uv/) and an OpenAI-compatible model server
such as [LM Studio](https://lmstudio.ai/).

```sh
uv tool install "git+https://github.com/Daldek/Retman@ee3937cb35eb5741cf52cd897b0129c9447804bb" \
    --with "kartograf @ git+https://github.com/Daldek/Kartograf@c9afdd3f85b164b21e3ab2ce1b8cc02c050712f1" \
    --with "obserwator[store] @ git+https://github.com/Daldek/Obserwator@3816b3c6a4d769a62335c63f2c6d02ae5af60b8b" \
    --with "hydrolog @ git+https://github.com/Daldek/Hydrolog@e5df06d85f7ca7a0fde2547393748bc17ea3669c"
retman --version
```

## First use

1. Write the settings with `retman config init`, then set `[retman.decision] model` in
   `nogat.toml` to the model your server serves.
2. Check the settings, the model and the tools: `retman doctor check`.
3. Preview a plan without downloading anything:
   `retman plan run --text "Pobierz NMT 1 m EVRF2007 dla arkusza N-34-130-D-d-2-4" --check`
4. Run the same command without `--check` to answer questions and confirm the plan.
5. List the commands Retman offers: `retman commands list`.

## More

- [User guide](https://github.com/Daldek/Retman/blob/main/docs/USAGE.md)
- [Changelog](https://github.com/Daldek/Retman/blob/main/docs/CHANGELOG.md)
- [Licence](https://github.com/Daldek/Retman/blob/main/LICENSE)

MIT licence · Author: Piotr de Bever
