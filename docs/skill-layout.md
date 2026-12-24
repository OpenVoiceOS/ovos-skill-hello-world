# Skill layout

<!-- agent-hint
covers: the files of the skill, how the code works and how to make a new skill from it
source: ovos_skill_hello_world/__init__.py, pyproject.toml, MANIFEST.in, test/
generated: no
verify: python3 docs/check_examples.py
see: voice-commands.md
-->

This page shows skill authors how the files of this skill work together. It also gives the steps to make your own skill from them.

## The files

| Path | What it holds |
| :--- | :--- |
| `pyproject.toml` | The package name, the dependencies and the entry point |
| `MANIFEST.in` | The rule that puts the locale files in the source package |
| `ovos_skill_hello_world/__init__.py` | The skill class |
| `ovos_skill_hello_world/version.py` | The version, which the release workflows write |
| `ovos_skill_hello_world/locale/` | One directory for each language |
| `test/unittests/` | Tests of the plugin entry point, the skill load, the locale layout and the "world" keyword |
| `test/end2end/` | Tests that send utterances through the intent pipeline |

Each language directory has these parts:

| Part | What it holds |
| :--- | :--- |
| `intents/*.intent` | The example sentences of each intent |
| `intents/*.blacklist` | Words that suppress an intent, in es-CO only |
| `dialog/*.dialog` | The replies, one on each line |
| `vocab/*.voc` | Keyword lists |
| `skill.json` | The skill name, the description, the tags and the example sentences |

The code reads `hello_world_keyword.voc`. It does not read `thank_you_keyword.voc`.

## The entry point

OpenVoiceOS finds the skill through this entry point in `pyproject.toml`:

```toml
[project.entry-points."opm.skill"]
"ovos-skill-hello-world.openvoiceos" = "ovos_skill_hello_world:HelloWorldSkill"
```

The name on the left, `ovos-skill-hello-world.openvoiceos`, is the skill ID.

## The skill class

`HelloWorldSkill` is a subclass of `OVOSSkill`.

### Runtime requirements

The `runtime_requirements` property says that the skill needs no internet, no network and no GUI. Without this property, the base class assumes that a skill needs the internet and a network.

### Setup

The `initialize` method does three things:

1. It adds the default value of `log_level` to the settings. It does not overwrite a value that exists.
2. It sets `settings_change_callback`. The callback writes "Settings changed!" to the log.
3. It adds a handler for the `hello.world` bus message.

### Intents

The `intent_handler` decorator connects an intent file to a method. The greetings handler selects the reply with a keyword:

```python
    @intent_handler("greetings.intent")
    def handle_greetings(self, message):
```

```python
        if self.voc_match(message.data.get("utterance", ""), "hello_world_keyword"):
            self.speak_hello_world()
        else:
            self.speak_dialog("hello")
```

Each language has its own word for "world" in `hello_world_keyword.voc`, so the code is the same for all languages.

`speak_hello_world` calls `speak_dialog` with `wait=True`, so the method waits for the speech to end, for 15 seconds at most.

## Bus messages

| Message | Direction | Effect |
| :--- | :--- | :--- |
| `hello.world` | The skill receives it | The skill speaks the `hello_world` dialog. |
| `homescreen.register.examples` | The base class sends it | It carries the `examples` list of `skill.json` for each loaded language. |

## Make your own skill from this one

1. Copy the repository.
2. Rename the `ovos_skill_hello_world` directory and the `HelloWorldSkill` class.
3. In `pyproject.toml`, change the package name, the entry point, the package list, the package data, the version attribute and the URL.
4. In `MANIFEST.in`, change the directory name.
5. In each `skill.json`, change `skill_id`, `source`, the name, the description, the examples and the tags.
6. In the workflow files `coverage.yml`, `publish_stable.yml`, `release-preview.yml`, `release_workflow.yml` and `repo-health.yml`, change the directory name.
7. In `test/`, change the skill ID, the package name and the class name.
8. Replace the intent files, the dialog files, the keyword files and the handlers with your own.
9. Replace the utterance files and the tests that use the intents of this skill.

The [test commands](../AGENTS.md#test-and-lint) show how to run the tests.

---
[← Prev](voice-commands.md) · [Home](index.md)
