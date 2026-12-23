# Voice commands

<!-- agent-hint
covers: the intents, the reply dialogs and the sentences in each language
source: ovos_skill_hello_world/__init__.py, ovos_skill_hello_world/locale/
generated: no
verify: python3 docs/check_examples.py
see: skill-layout.md
-->

This page lists what you can say to the skill and what it answers. It also lists the languages of the skill.

## Intents

| Intent file | When it matches | Dialog that the skill speaks |
| :--- | :--- | :--- |
| `greetings.intent` | You greet the skill and name the world. | `hello_world` |
| `greetings.intent` | You greet the skill and do not name the world. | `hello` |
| `how_are_you.intent` | You ask how the skill is. | `how_are_you` |
| `thank_you_intent.intent` | You thank the skill. | `welcome` |

Each `.intent` file holds example sentences. An intent engine that learns from example sentences matches them. The Adapt keyword matcher does not match these intents.

The file `hello_world_keyword.voc` holds the word for "world" in each language. The skill looks for that word in your utterance to select `hello_world` or `hello`.

## Replies in en-US

The skill picks one line of the dialog file at random.

| Dialog | Lines |
| :--- | :--- |
| `hello_world` | "Hello world" |
| `hello` | "Hello again!", "Hello!", "Hey there, friend!", "Hey!", "Hey! Good to hear from you.", "Hey, how’s it going?", "Hi there!", "Hi to you too!", "Hi! What’s up?", "Nice to see you!" |
| `how_are_you` | "Could be better", "I'm doing excellent", "I'm doing very well", "I'm doing well", "Not bad", "Pretty well" |
| `welcome` | "Any time", "Glad to be of service", "Glad to help", "My Pleasure", "No problem", "You're welcome" |

## Languages

Each sentence in this table comes from the intent files of that language.

| Language | Hello world | Greeting | How are you | Thank you |
| :--- | :--- | :--- | :--- | :--- |
| pt-PT | olá mundo | bom dia | como estás | obrigado |
| pt-BR | olá mundo | bom dia | como você está | obrigado |
| es-CO | hola mundo | buenos días | cómo estás hoy | gracias |
| fr-FR | bonjour le monde | bonjour | comment vas-tu | merci |
| it-IT | ciao mondo | buongiorno | come stai | grazie |
| de-DE | hallo welt | Guten Morgen | Wie geht es dir | danke |
| nl-NL | hallo wereld | goedemorgen | hoe gaat het met je | dank je wel |
| da-DK | hej verden | godmorgen | hvordan har du det | mange tak |
| kab | azul ay amaḍal | azul | amek i tettiliḍ | tanemmirt |
| hi-IN | not supported | | | |
| bn-IN | not supported | | | |
| mwr | not supported | | | |
| ca-ES | hola món | bon dia | com estàs | gràcies |
| cs-CZ | ahoj světe | Dobré ráno | jak se máš | děkuji |
| el-GR | γεια σου κόσμε | Καλημέρα | πώς είσαι | ευχαριστώ |
| en-US | hello world | good morning | how are you | thank you |
| es-ES | hola mundo | buenos días | cómo estás hoy | gracias |
| eu-ES | kaixo mundua | egun on | zer moduz | eskerrik asko |
| fa-IR | سلام دنیا | صبح بخیر | چطوری | ممنون |
| gl-ES | ola mundo | bos días | como estás | grazas |
| hu-HU | helló világ | Jó reggelt | hogy vagy | köszönöm |
| oc-FR | adieu mond | bon jorn | cossí va | mercés |
| pl-PL | witaj świecie | Dzień dobry | jak się masz | dziękuję |
| ro-RO | salut lume | Bună dimineața | ce mai faci | mulțumesc |
| ru-RU | привет мир | Доброе утро | как твои дела | спасибо |
| sv-SE | hallå världen | god morgon | hur mår du | tack |
| tr-TR | merhaba dünya | Günaydın | nasılsın | teşekkürler |

The skill registers its intents for the `lang` value and the `secondary_langs` values in `mycroft.conf`.

In es-CO, the file `how_are_you.blacklist` lists words that suppress the how-are-you intent: "clima", "temperatura", "lluvia" and "pronóstico".

---
[Home](index.md) · [Next →](skill-layout.md)
