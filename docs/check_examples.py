#!/usr/bin/env python3
"""Compare the tables and code blocks of the docs with the source files.

It reads the files as text or as an AST, imports nothing from the package and
exits 1 on a difference.
"""
import ast
import json
import re
import sys
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PACKAGE = ROOT / "ovos_skill_hello_world"
LOCALE = PACKAGE / "locale"
UNSUPPORTED = {"hi-IN", "bn-IN", "mwr"}
errors = []


def check(ok, message):
    if not ok:
        errors.append(message)


def text(path):
    return (ROOT / path).read_text(encoding="utf-8")


def lines(lang, kind, name):
    raw = (LOCALE / lang / kind / name).read_text(encoding="utf-8").splitlines()
    return [line.strip() for line in raw if line.strip() and not line.startswith("#")]


def table(page, header):
    """The body rows of the table whose header row starts with `header`."""
    rows, inside = [], False
    for line in text(page).splitlines():
        if line.startswith(header):
            inside = True
        elif inside and not line.startswith("|"):
            break
        elif inside and not line.startswith("| :"):
            rows.append([cell.strip() for cell in line.strip("|").split("|")])
    check(rows, f"{page}: no table '{header}'")
    return rows


def plain(sentence):
    return re.sub(r"[.!?;]+$", "", sentence.strip()).lower()


def intent_of(lang, sentence):
    return [p.name for p in (LOCALE / lang / "intents").glob("*.intent")
            if plain(sentence) in map(plain, lines(lang, "intents", p.name))]


def names_world(lang, sentence):
    return any(re.search(rf"\b{re.escape(word)}\b", sentence, re.IGNORECASE)
               for word in lines(lang, "vocab", "hello_world_keyword.voc"))


# the code
source = text("ovos_skill_hello_world/__init__.py")
tree = ast.parse(source)
defaults = next(ast.literal_eval(node.value) for node in tree.body
                if isinstance(node, ast.Assign) and node.targets[0].id == "DEFAULT_SETTINGS")
handlers = {}
events = []
for function in (n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef)):
    for decorator in function.decorator_list:
        if isinstance(decorator, ast.Call) and decorator.func.id == "intent_handler":
            handlers[decorator.args[0].value] = function
for call in (n for n in ast.walk(tree) if isinstance(n, ast.Call)):
    if getattr(call.func, "attr", "") == "add_event":
        events.append(call.args[0].value)


def dialogs(function):
    return {n.args[0].value for n in ast.walk(function)
            if isinstance(n, ast.Call) and getattr(n.func, "attr", "") == "speak_dialog"}


spoken = {intent: dialogs(function) for intent, function in handlers.items()}
spoken["greetings.intent"] |= {"hello_world"}

# README: sentences, answers and settings
said = table("README.md", "| You say |")
for sentence, result, answer in said:
    sentence = sentence.strip('"')
    found = intent_of("en-US", sentence)
    check(len(found) == 1, f"README: '{sentence}' is in {found}")
    if len(found) != 1:
        continue
    dialog = next(iter(spoken[found[0]]))
    if found[0] == "greetings.intent":
        dialog = "hello_world" if names_world("en-US", sentence) else "hello"
        check(("world" in result) == (dialog == "hello_world"), f"README: result of '{sentence}'")
    replies = lines("en-US", "dialog", f"{dialog}.dialog")
    quoted = re.findall(r'"([^"]+)"', answer)
    check(len(quoted) == 1 and quoted[0] in replies, f"README: '{sentence}' does not answer {quoted}")
    check(answer.startswith("For example") == (len(replies) > 1), f"README: answer of '{sentence}'")
for lang, sentence in [(lang, s) for s, lang in re.findall(r'"([^"]+)" \((\w\w-\w\w)\)', text("README.md"))]:
    check(intent_of(lang, sentence) == ["greetings.intent"], f"README: '{sentence}' ({lang})")

settings = {key.strip("`"): json.loads(value.strip("`"))
            for key, value, _ in table("README.md", "| Key |")}
check(settings == defaults, f"README settings {settings} != {defaults}")

# voice-commands.md: intents, replies and languages
page = "docs/voice-commands.md"
documented = {}
for intent, _, dialog in table(page, "| Intent file |"):
    documented.setdefault(intent.strip("`"), set()).add(dialog.strip("`"))
check(documented == spoken, f"{page}: intents {documented} != {spoken}")

replies = {d.strip("`"): re.findall(r'"([^"]+)"', cell) for d, cell in table(page, "| Dialog |")}
shipped = {p.stem: lines("en-US", "dialog", p.name) for p in (LOCALE / "en-US" / "dialog").glob("*.dialog")}
check(replies == shipped, f"{page}: the replies differ from the en-US dialog files")

rows = table(page, "| Language |")
locales = {p.name for p in LOCALE.iterdir() if p.is_dir()}
check({r[0] for r in rows if r[1] != "not supported"} == locales, f"{page}: the languages differ from locale/")
check({r[0] for r in rows if r[1] == "not supported"} == UNSUPPORTED - locales, f"{page}: unsupported rows")
expected = ["greetings.intent", "greetings.intent", "how_are_you.intent", "thank_you_intent.intent"]
for lang, *sentences in rows:
    if sentences[0] == "not supported":
        continue
    for index, (sentence, intent) in enumerate(zip(sentences, expected)):
        check(intent in intent_of(lang, sentence), f"{page}: {lang} '{sentence}' is not in {intent}")
        if index < 2:
            check(names_world(lang, sentence) == (index == 0), f"{page}: {lang} '{sentence}' and the world keyword")

blacklists = {str(p.relative_to(LOCALE)) for p in LOCALE.rglob("*.blacklist")}
check(blacklists == {"es-CO/intents/how_are_you.blacklist"}, f"{page}: blacklist files {blacklists}")
blacklist_line = next(line for line in text(page).splitlines() if "how_are_you.blacklist" in line)
words = re.findall(r'"([^"]+)"', blacklist_line)
check(words == lines("es-CO", "intents", "how_are_you.blacklist"), f"{page}: blacklist words {words}")

intent_count = len(handlers)
check(f"has {intent_count} intents and locale files for {len(locales)} languages" in text("docs/index.md"),
      "docs/index.md: the counts differ")

# skill-layout.md: files, entry point, code blocks and bus messages
page = "docs/skill-layout.md"
for path, _ in table(page, "| Path |"):
    check((ROOT / path.strip("`")).exists(), f"{page}: no {path}")
for part, _ in table(page, "| Part |"):
    check(list(LOCALE.glob(f"*/{part.strip('`')}")), f"{page}: no locale file {part}")
project = tomllib.loads(text("pyproject.toml"))["project"]
(skill_id, target), = project["entry-points"]["opm.skill"].items()
check(f'"{skill_id}" = "{target}"' in text(page), f"{page}: the entry point differs")
blocks = re.findall(r"```python\n(.*?)```", text(page), re.S)
check(len(blocks) == 2, f"{page}: two python blocks expected")
for block in blocks:
    check(block in source, f"{page}: a python block is not in __init__.py:\n{block}")
messages = {m.strip("`") for m, direction, _ in table(page, "| Message |") if "receives" in direction}
check(messages == set(events), f"{page}: bus messages {messages} != {set(events)}")

print(f"compared: {len(said)} README sentences, {len(settings)} settings, {len(documented)} intents, "
      f"{len(replies)} dialogs, {len(rows)} language rows, {len(blocks)} code blocks, {len(messages)} bus messages")
for error in errors:
    print("FAIL", error)
sys.exit(1 if errors else 0)
