[![Ask DeepWiki](https://deepwiki.com/badge.svg)](https://deepwiki.com/OpenVoiceOS/ovos-skill-hello-world)

# Hello World

<!-- agent-hint
covers: what the skill does, how to install it, what to say and its one setting
source: ovos_skill_hello_world/__init__.py, ovos_skill_hello_world/locale/en-US/, pyproject.toml
generated: no
verify: python3 docs/check_examples.py
see: docs/index.md
-->

This [OpenVoiceOS](https://github.com/OpenVoiceOS) skill answers greetings, "How are you?" and "Thank you". It is an introductory skill for skill authors. Read its code to see the file and directory structure of an OVOS skill, and use it as a start for your own skill.

## Install

```bash
uv pip install --prerelease=allow ovos-skill-hello-world
```

The `--prerelease=allow` option is necessary because the stable release on PyPI has a different set of intents. These pages describe the prerelease.

Run the command in the Python environment that runs OpenVoiceOS. Then restart OpenVoiceOS. The skill does not need the internet, a network or a screen.

## What to say

| You say | Result | It answers |
| :--- | :--- | :--- |
| "Hello world" | The skill greets the world. | "Hello world" |
| "Say hello world" | The skill greets the world. | "Hello world" |
| "Good morning" | The skill greets you. | For example, "Hey there, friend!" |
| "Long time no see" | The skill greets you. | For example, "Nice to see you!" |
| "How are you?" | The skill tells you how it is. | For example, "I'm doing well" |
| "How has your day been?" | The skill tells you how it is. | For example, "Pretty well" |
| "Thank you" | The skill accepts your thanks. | For example, "You're welcome" |

The skill picks one reply at random when the dialog file has more than one line. Other languages have their own sentences, for example "olá mundo" (pt-PT), "bonjour le monde" (fr-FR) and "hallo welt" (de-DE).

## Settings

| Key | Default | Effect |
| :--- | :--- | :--- |
| `log_level` | `"WARNING"` | With this value, the "How are you?" handler writes a warning to the log. The key does not change the log level. |

By default the settings file is `~/.config/mycroft/skills/ovos-skill-hello-world.openvoiceos/settings.json`.

## Documentation

| Page | What you get there |
| :--- | :--- |
| [Voice commands](docs/voice-commands.md) | The three intents, their replies and the languages |
| [Skill layout](docs/skill-layout.md) | How the code and the files work, and how to make your own skill from them |
| [Skill structure (OVOS technical manual)](https://openvoiceos.github.io/beta-technical-manual/skill-structure/) | The files and parts of an OVOS skill |

## Credits

Mycroft AI (@MycroftAI)
OpenVoiceOS (@OpenVoiceOS)

## License

[Apache-2.0](LICENSE)
