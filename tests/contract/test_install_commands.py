"""Install commands are exact: the Git address with a release tag or a commit.

No project of the ecosystem is on PyPI under its own name (Nogat REL-5.1), so a command
or a requirement with a bare name does not install it, and one without a tag or a commit
installs a different program from day to day. These tests read every install command of
the messages, the catalog, the agent guides, the metadata and the documents; the
CHANGELOG and the decision records keep what they said when they were written.
"""

from __future__ import annotations

import re
import tomllib
from pathlib import Path

import pytest

from retman.registry.loader import discover_manifests

ROOT = Path(__file__).resolve().parents[2]
PROJECTS = (
    "archiwista|goniec|hydraulik|hydrograf|hydrolog|kartograf|koga|latarnik|meteorolog"
    "|nogat|obserwator|oceanolog|retman|statystyk|szkarpawa|tuga"
)
HISTORY = ("docs/DECISIONS.md", "docs/CHANGELOG.md")
SUFFIXES = {".html", ".js", ".json", ".md", ".mjs", ".py", ".sh", ".toml", ".txt"}

# A command, its options (`--python 3.12`), then a project without ` @ <address>`.
_BARE = re.compile(
    r"(?:pip3? install|uv add|uv tool install|uvx|pipx (?:install|run)|--from|--with)"
    r"(?:\s+--?[a-z][\w-]*(?:[ =]\d[\d.]*)?)*"
    rf"[\s\"'`,\\]+(?:{PROJECTS})(?:\[[^\]]*\])?(?![\w.\[-])(?!\s*@)"
)
# The repository of a project without a tag, a commit or a placeholder for one.
_LOOSE = re.compile(
    r"git\+https://github\.com/Daldek/\w+(?:\.git)?(?![\w.])"
    r"(?!@(?:v\d+\.\d+\.\d+|[0-9a-f]{40}|v?[<{]))"
)
# Two literals of Python that make one text.
_JOINED = re.compile(r"[\"']\s*\n\s*f?[\"']")


def problems(text: str) -> list[str]:
    """Return the install commands of ``text`` that do not name one exact version."""
    text = _JOINED.sub("", text)
    return [
        text[match.start() : match.end() + 40].split("\n")[0]
        for pattern in (_BARE, _LOOSE)
        for match in pattern.finditer(text)
    ]


def _text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def _files() -> list[Path]:
    found = [path for path in ROOT.iterdir() if path.suffix in {".md", ".txt"}]
    for folder in ("src", "docs"):
        found += (ROOT / folder).rglob("*")
    return sorted(
        path
        for path in found
        if path.suffix in SUFFIXES
        and path.is_file()
        and not path.relative_to(ROOT).as_posix().startswith(HISTORY)
    )


@pytest.mark.parametrize(
    "text",
    [
        'pip install "retman[all]"',
        "uv add 'retman'",
        "uv tool install --python 3.12 retman",
        '["--from", "retman[mcp]", "retman"]',
        'hint = (\n    "uv add "\n    "retman"\n)',
        "uv tool install git+https://github.com/Daldek/Retman",
        'pip install "retman @ git+https://github.com/Daldek/Retman.git@develop"',
    ],
)
def test_the_check_finds_an_inexact_command(text: str) -> None:
    assert problems(text) != []


def test_every_install_command_is_exact() -> None:
    files = _files()
    found = {path.relative_to(ROOT).as_posix(): problems(_text(path)) for path in files}

    assert {"README.md", "AGENTS.md", "llms.txt"} <= found.keys()
    assert {name: commands for name, commands in found.items() if commands} == {}


def test_the_metadata_names_other_projects_by_address() -> None:
    project = tomllib.loads(_text(ROOT / "pyproject.toml"))["project"]
    extras = project.get("optional-dependencies", {}).values()
    named = [
        requirement
        for requirement in [*project["dependencies"], *(r for e in extras for r in e)]
        if re.match(rf"(?!retman\b)(?:{PROJECTS})\b", requirement)
    ]

    assert [r for r in named if " @ git+" not in r or problems(r)] == []


def test_the_tools_of_the_manifests_are_the_pinned_ones() -> None:
    """``retman doctor check`` names the commits the ``tools`` group is tested with."""
    group = tomllib.loads(_text(ROOT / "pyproject.toml"))["dependency-groups"]["tools"]
    sources = [manifest["source"] for manifest, _ in discover_manifests()]

    assert sorted(sources) == sorted(group)
