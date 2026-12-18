# Workaround Watch

**Find temporary fixes worth revisiting when upstream issues close.**

A comment says “remove when fixed.” The issue closed last month. Your oldest supported version still has the bug.

## Try it in Codex

> $workaround-watch Check the exporter's workarounds against upstream issues, shipped releases and the versions we test.

### Example result

**Keep the CSV retry** · The patch shipped in 2.4.1. CI still runs 2.3, so removing the retry would leave that job exposed.

**Revisit when** · The minimum version reaches 2.4.1. Run the empty-file regression with the retry disabled before deleting it.

## How it works

The agent checks release evidence and supported versions. The optional Python helper lists matching lines and can query issue status on demand. Each scan runs once.

## Install

Clone this agent skill, then start a new Codex session in the project you want to inspect.

```sh
git clone https://github.com/SirLichDevCraft/workaround-watch.git ~/.agents/skills/workaround-watch
```

## Scan from the terminal

Run inside a Git checkout with Python 3. The offline scan finds tracked lines containing a marker such as `workaround` or `remove after` and a full GitHub issue URL on the same line.

```sh
python ~/.agents/skills/workaround-watch/scripts/watch.py
```

Add `--check` to send the matched repository names and issue numbers to github.com via authenticated GitHub CLI. A failed lookup prints `unknown` and returns exit code 1. Review matches for false positives in docs and examples.

[Read the skill](SKILL.md) · [Pair with Decision Archaeologist](https://github.com/SirLichDevCraft/decision-archaeologist) · [Intent Translator](https://github.com/SirLichDevCraft/intent-translator)
