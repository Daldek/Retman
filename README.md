# Retman: Polish natural-language commands for the Nogat hydrology tools

Retman turns Polish requests into checked plans for Kartograf's spatial data, Obserwator's measurements and Hydrolog's calculations. It asks for missing choices and runs the tool only after confirmation. Use it when you want a person to review a plan; if you already know the exact tool command, use that tool directly.

## Installation

1. Install Python 3.12 or newer and [uv](https://docs.astral.sh/uv/). Run an OpenAI-compatible model server separately (for example LM Studio with a loaded model); Retman includes no model server.
2. Install Retman's `develop` branch and its **pinned development commits** in one environment. Retman has no release tag yet and is **not** part of Nogat release set `v0.9.0`. Do not replace these commits with the newer release-set versions: Retman's supported ranges are Kartograf `>=0.8.0.dev0,<0.9`, Obserwator `>=3.0.0.dev0,<4` and Hydrolog `>=0.8.0.dev0,<0.9`.

   ```sh
   uv tool install "git+https://github.com/Daldek/Retman@develop" \
       --with "kartograf @ git+https://github.com/Daldek/Kartograf@c9afdd3f85b164b21e3ab2ce1b8cc02c050712f1" \
       --with "obserwator[store] @ git+https://github.com/Daldek/Obserwator@3816b3c6a4d769a62335c63f2c6d02ae5af60b8b" \
       --with "hydrolog @ git+https://github.com/Daldek/Hydrolog@e5df06d85f7ca7a0fde2547393748bc17ea3669c"
   ```

3. Check the CLI and its installed tools:

   ```sh
   retman --version
   retman doctor check
   ```

The pinned commits report Kartograf `0.8.0.dev0`, Obserwator `3.0.0.dev0` and Hydrolog `0.8.0.dev0`; these are **not** the current releases of those projects. See [installation and diagnostics](https://github.com/Daldek/Retman/blob/develop/docs/USAGE.md#1-preparation) for model and store setup. Retman is not on PyPI yet.

## First use

1. Write settings: `retman config init`. In `nogat.toml`, set `[retman.decision] model` to the name served by your model server; the template selects `openai_compatible` at `http://127.0.0.1:1234/v1`. Adjust `url` if necessary.
2. Check the settings, model and tools: `retman doctor check`.
3. Preview a Polish command without downloading anything:

   ```sh
   retman plan run --text "Pobierz NMT 1 m EVRF2007 dla arkusza N-34-130-D-d-2-4" --check
   ```

4. Run it without `--check` in a terminal to answer questions and confirm the plan. To see the catalog, use `retman commands list`; for the options of one command, use `retman commands schema --command "plan run"`.

## More

- [User guide](https://github.com/Daldek/Retman/blob/develop/docs/USAGE.md): Python use, supported operations, settings, stores, results, errors and examples.
- [Changelog](https://github.com/Daldek/Retman/blob/develop/docs/CHANGELOG.md) · [MIT licence](https://github.com/Daldek/Retman/blob/develop/LICENSE)
