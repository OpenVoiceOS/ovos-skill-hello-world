# ovos-skill-hello-world

This repository holds the introductory OpenVoiceOS skill. Skill authors copy it, so keep the code small and readable.

## Map

| Path | What it holds |
| :--- | :--- |
| `ovos_skill_hello_world/__init__.py` | `HelloWorldSkill`: settings, the `hello.world` bus handler and three intent handlers |
| `ovos_skill_hello_world/locale/<lang>/` | `intents/`, `dialog/`, `vocab/` and `skill.json` |
| `pyproject.toml` | Dependencies, the `opm.skill` entry point, the `test` and `end2end` extras |
| `test/unittests/` | Plugin discovery, skill load, locale layout, "world" keyword |
| `test/end2end/` | Intent tests with golden and negative utterances |
| `docs/` | User and author documentation. `docs/check_examples.py` compares it with the code |

## Test and lint

Make a virtual environment first:

```bash
uv venv
```

Unit tests (`.github/workflows/build-tests.yml` and `coverage.yml`):

```bash
uv pip install --python .venv/bin/python --prerelease=allow -e '.[test]'
.venv/bin/python -m pytest test/unittests
```

End-to-end tests (`.github/workflows/ovoscope.yml`):

```bash
uv pip install --python .venv/bin/python --prerelease=allow -e '.[end2end]'
.venv/bin/python -m pytest test/end2end/
```

Lint (`.github/workflows/lint.yml`). CI installs ruff in its own step, at the release that the shared `gh-automations` workflow pins. No extra holds ruff:

```bash
uv pip install --python .venv/bin/python ruff==0.15.22
.venv/bin/ruff check .
```

Documentation:

```bash
python3 docs/check_examples.py
```

## Rules that tests and workflows enforce

- A language directory has only the subdirectories that `en-US` has (`test_locale_layout.py`).
- The base name of each `.intent`, `.voc`, `.dialog` and `.entity` file matches `^[a-z0-9_]+$` (`test_locale_layout.py`).
- Each language has each `.intent` file that `en-US` has (`test_golden_utterances.py`).
- Each language with intent files has a `test/end2end/golden_utterances_<lang>.jsonl` file (`test_golden_utterances.py`).
- `hello_world_keyword.voc` matches the requests that name the world. It does not match the plain greetings (`test_world_keyword.py`).
- A golden or negative utterance that routes wrong skips its test (`test_golden_utterances.py`, `ovoscope.routing`).
- The end-to-end run fails when the share of right routes is below `ovoscope_min_routing_rate` (`pyproject.toml`).
- The `en-US` locale directory must exist (`skill-check.yml`).

## Versions

The release workflows write `ovos_skill_hello_world/version.py`. Do not edit it.
