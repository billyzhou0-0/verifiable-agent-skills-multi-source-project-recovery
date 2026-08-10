# Multi-Source Project Recovery

**Rebuild an AI project's true state from fragmented historical evidence — without trusting model memory, and without fabricating anything.**

When you hand a project to a new AI agent (or come back to it months later), the agent's memory is empty and the chat archive is messy. This skill is a complete recovery methodology: it reconstructs the project's real requirements, tasks, decisions, and status from original dialogues, actual artifacts, git state, and the knowledge base — then produces a self-contained recovery package a new agent can read to be fully briefed.

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![GitHub stars](https://img.shields.io/github/stars/billyzhou0-0/verifiable-agent-skills-multi-source-project-recovery.svg)](https://github.com/billyzhou0-0/verifiable-agent-skills-multi-source-project-recovery/stargazers)
## Why this exists（为什么做这个）

The trigger was an audit that found **451 records claiming a field was added — none of them actually existed**. The method was described on paper, but nothing had landed. When a project's history lives only in chat archives, the next agent starts blind: it quotes forwarded execution logs as user intent, marks abandoned requirements as current, and reports "done" with nothing to show.

This skill is the fix: rebuild the true state from evidence — chat logs, git, artifacts, knowledge base — and make every claim carry its source. No guessing, no fabrication, and "done" means verifiable evidence exists.

## What problem it solves

- A new AI takes over a project and **doesn't know what was agreed, what was abandoned, and what is actually done**.
- An AI claims "already implemented" but **nothing was ever landed** (a real incident: 451 claimed fields, 0 present).
- Conversation archives mix **user's own words** with **forwarded execution results** — quoting the wrong one corrupts the requirements ledger.

## Core rules (non-negotiable)

1. **Never complete from model memory** — information absent from the source archives is marked "not found / cannot judge".
2. **Every conclusion must carry its source** — conversation volume/turn, file path, git commit, hash.
3. **Message classification**: user messages are classified into A) direct user speech (highest evidence), B) forwarded execution results (proves execution, not intent), C) attachment placeholders. Mixing B into A is the most expensive mistake in this work.
4. **Requirement status judged from the LATEST dialogue evidence** — current / abandoned (with user's exact words) / deferred (with words + resume conditions). User silence ≠ acceptance.
5. **"Landing" must be programmatically verified** — any claim of "implemented / fixed / completed" is scanned against the actual artifacts before it enters a report.
6. **Infer what can be strongly inferred** — decisions clearly implied by context (user complained about X → later banned X → don't re-add X) are inferred and labeled 【inferred】with evidence, not punted back to the user.
7. **Confirm the output plan with the user before generating final files** — file list + directory, in self-explanatory language.

## Pipeline

1. **Evidence inventory** — list all sources (chat archives, git, artifacts, knowledge base, old summaries) with types/sizes/hashes; register branch, HEAD, reflog, uncommitted changes; never modify repository state.
2. **Raw dialogue extraction** — read every volume in order, keep user messages verbatim, classify msg_type at extraction time, verify classification with spot checks + full review of forwarded messages.
3. **Artifact inspection** — git reality (branch/HEAD/working tree/reflog), file existence, test logs vs `__pycache__` residue (the latter proves "ran once", not "passed").
4. **Knowledge base check** — 14 checks: requirements present in dialogue but missing from KB, KB claims unsupported by dialogue, AI suggestions mislabeled as user decisions, plans recorded as done, stale references, orphan pages, duplicates, versions, etc.
5. **Multi-source matching** — fact matrix: each fact × 5 evidence classes × current validity × confidence.
6. **Conflict audit** — conflict registry (subject / source A / source B / description / evidence strength / recommendation / needs-user-decision).
7. **User confirmation of output plan** (mandatory gate).
8. **Authoritative files** — project charter, requirements ledger (with 4 mandatory lists: current / abandoned with quotes / deferred with quotes / pending user decision), task ledger, decision record, handoff package, and a "read me first" entry file so a fresh agent can restore context by reading one index.

## Real incidents that shaped this method

- **0/451 fake completion**: a pipeline claimed "msg_type field added" in 451 records — none existed. Rule: every "landed" claim is programmatically scanned before reporting.
- **Forwarded result quoted as user intent**: execution reports pasted back by the user were cited as user requirements, corrupting the requirements ledger. Rule: A/B/C classification + programmatic verification that 0 requirement references point at forwarded messages.
- **Compaction ate the chat history**: a session lost 212 of 245 user turns to context compression — recovered from pre-update backups by content signature, and the "task panorama ledger" (what was assigned / how far it got / which prompt assets survive) rebuilt from git + subagent logs. Never assert "you didn't send that" based on a truncated database.
- **OpenAI official export as master evidence**: recovery packages were validated against the official export (conversations JSON + attachments) — matching by minute-level time buckets + content fingerprints, restoring 47 user messages, 119 AI messages, and 43 attachments.

## Files

- `SKILL.md` — the full methodology (Chinese).
- `scripts/restore_openai_export_attachments.py` — restores original attachments from an OpenAI official export (`.dat` files → original files, docx extraction without dependencies).
- `LICENSE` — MIT.

## Related

This skill pairs with [verifiable-agent-skills-ai-rule-enforcement](../verifiable-agent-skills-ai-rule-enforcement) (machine-enforced "no fake completion" checks) and the hub [verifiable-agent-skills](../verifiable-agent-skills).
