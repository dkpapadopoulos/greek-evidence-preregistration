# M1 annotation pass protocol

This file fixes how the two annotation passes of rule §5.1 (`docs/M1_SELECTION_RULE.md` v4, SHA-256 `304fb9a187546331d08db51665cb865285ebc1efb5c343cbf3fa78a99cf2ba67`) are run. It is fixed and hashed publicly before the debate's final sitting `D`, before any minutes of the debate are read. The code that implements it is `greek_evidence/m1_pass.py` at the commit named in the public notice.

## What a pass is
A pass is one model's complete reading, in two stages:
- **Stage A, speeches (§2):** one call per sitting, with the prompt `stage_a.md` and the output schema `schema_a.json`.
  - The input is every turn of that sitting: chair turns in full, and speaker turns as their first `stage_a_excerpt_chars` characters of kept text.
  - Code then takes, for each group, the earliest sitting in which the model found the counted speech. A group found in no sitting is absent.
- **Stage B, eligibility (§3–§4):** one call per counted group, with the prompt `stage_b.md` and the output schema `schema_b.json`.
  - The input is every sentence of that group's counted speech, as **that same model's** stage A identified it, split by the deterministic §4 segmentation (`greek_evidence/m1_segment.py`).
  - With it come the sitting's date and the coverage table of that sitting (`greek_evidence/m1_coverage.py`, written by `m1-coverage` from the archived snapshots before any pass): for each query, its frequency, start period and latest period archived before 00:00 Europe/Athens on the sitting's day (rule §3, §7).
  - Every label names its matched query and period (and, for a change, its earlier period). Code checks every eligible label against the coverage table, and the passes must agree on the query and periods of each eligible proposition. An eligible label that fails the check can reach the candidate list only through an adjudication that gives its labels.
  - "Latest period" counts every cell with a value, including values Eurostat flags as estimated or provisional (for example `e`, `p`): a current level is assessed against the latest published value, whatever its flag. A rehearsal coverage file is refused for M1, and the freeze recomputes coverage from the snapshots and must find the same tables.
  - Every stage-B call records the SHA-256 of the stage-A outputs it was built from.

**Each prompt is:** the stage file, followed by the full bytes of the rule file. The input is the JSON built by the code. The models never choose the candidate: the §3 "Order" rule is applied by code to the labels.

## Models and commands
The models are fixed in `models.json`. Each call runs in a new, empty temporary directory, with the prompt and input given through standard input or a file the CLI itself reads.

**OpenAI (Codex):**
```
codex exec --ignore-user-config --ignore-rules --ephemeral --skip-git-repo-check -s read-only
  -C <empty dir> -m <model> -c model_reasoning_effort="<effort>" -c web_search="disabled"
  --disable shell_tool --disable unified_exec --disable apps --disable plugins
  --disable browser_use --disable computer_use --disable skill_search --disable tool_suggest
  --disable multi_agent --disable view_image --disable image_generation --disable sleep_tool
  --disable goals --disable hooks
  --output-schema <schema> --json -o <dir>/last_message.json -
```

**Anthropic (Claude):**
```
claude -p --safe-mode --tools "" --strict-mcp-config --mcp-config '{"mcpServers":{}}' --setting-sources ""
  --disable-slash-commands --no-session-persistence --system-prompt-file <prompt>
  --model <model> --effort <effort> --json-schema <schema> --output-format stream-json --verbose
```

## Order and isolation
1. **Codex runs first.** Its complete pass (all A calls, then all B calls) finishes before Claude's starts, so Claude's labels do not exist while Codex runs.
2. **Claude runs with no tools:** no file, shell, web or MCP access. The one exception is the CLI's own `StructuredOutput` tool, which is how the CLI returns output constrained by `--json-schema`: it carries the answer and gives no access to anything.
3. **Each run's event stream is kept.** A run fails technically if:
   - Claude's start event lists any MCP server, or any tool other than `StructuredOutput`;
   - the stream shows any tool use other than Claude handing its answer to `StructuredOutput`, or Claude's final answer differs from the last answer it handed there;
   - the stream shows any Codex item other than a message or reasoning;
   - Claude's start event names a model other than the configured one. Codex's stream does not report its model; the configured one is recorded.

**Checked before publication:** on 2026-12-01, a control run with Codex's shell on read a planted file. The same run with the switches above could not read it, ran no command, and emitted no error. Claude's start event under the command above listed no tools, MCP servers, skills or commands. **Correction, found in the rehearsal on 2026-12-01:** with Claude CLI 2.1.330 the start event lists one tool, `StructuredOutput`, and the model calls it once to return its answer. The first rehearsal run of stage A was refused for that reason, and the check was narrowed to allow that tool alone. Turning off Codex's `code_mode_host` makes it emit an error item on every run, so it is left on; any item it emitted would fail the run.

## Failures and reruns (fixed before `D`)
- **Technical failure:**
  - a non-zero exit, a timeout (`timeout_seconds`), an interrupted run, or no final message;
  - a final message that is not JSON, or JSON that does not match the schema's structure (types, required and unknown keys);
  - any tool use.
- **After a technical failure:** only then is the same call run again. Each attempt is logged with its reason, up to `max_attempts_per_part`; after that the tooling stops and the failure is disclosed.
- **A rerun of any stage-A call** voids that model's stage-B calls, which are then run again against the new stage-A outputs.
- **Substantive errors** are completed, schema-valid answers that are wrong or incomplete. They are **kept** and go to adjudication, never rerun. They include:
  - a group or sentence left out or listed twice, or one number labelled twice;
  - a speech whose turns belong to different speakers;
  - an unknown group, turn or sentence;
  - a chair turn in a speech;
  - evidence words that are not in the cited turn;
  - a number that is not in its sentence;
  - a clause that does not start with `§`.

## What is retained
Every call must have run under this protocol: a call recorded with other protocol hashes stops the tooling. An interrupted run is logged as a technical failure.

For every attempt, the record holds:
- the prompt, input, event stream, standard error and final message;
- each one's SHA-256;
- the model and effort as configured;
- the CLI version;
- the start and end times;
- the reason for any failure.

These are kept in the pass directory and listed in the freeze file. A pass's `prompt_sha256`, `input_sha256` and `output_sha256` in the freeze file are the SHA-256 of the canonical JSON list of its retained calls' hashes.
