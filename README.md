# Multi-Source Project Recovery（多源项目恢复）

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![GitHub stars](https://img.shields.io/github/stars/billyzhou0-0/verifiable-agent-skills-multi-source-project-recovery.svg)](https://github.com/billyzhou0-0/verifiable-agent-skills-multi-source-project-recovery/stargazers)

**Rebuild an AI project's true state from fragmented historical evidence — without trusting model memory, and without fabricating anything.**
**从零散的历史证据中重建 AI 项目的真实状态——不依赖模型记忆，绝不编造。**

When you hand a project to a new AI agent (or come back to it months later), the agent's memory is empty and the chat archive is messy. This skill is a complete recovery methodology: it reconstructs the project's real requirements, tasks, decisions, and status from original dialogues, actual artifacts, git state, and the knowledge base — then produces a self-contained recovery package a new agent can read to be fully briefed.
把项目交给新 AI（或几个月后自己回来接手）时，AI 的记忆是空的，聊天记录是乱的。本技能是一套完整的恢复方法论：从原始对话、实际产物、git 状态和知识库中重建项目的真实需求、任务、决策和状态——产出一份自包含的"项目恢复包"，新 AI 读一遍就能完全接手。

## Why this exists（为什么做这个）

The trigger was an audit that found **10,000+ records claiming a field was added — none of them actually existed**. The method was described on paper, but nothing had landed. When a project's history lives only in chat archives, the next agent starts blind: it quotes forwarded execution logs as user intent, marks abandoned requirements as current, and reports "done" with nothing to show.
触发这一切的是一次审计：**10,000+ 条记录声称"字段已添加"，实际一条都不存在**。方法写在纸面上，代码从没落地。当项目历史只存在于聊天记录里时，下一个 AI 接手就是盲人摸象：把转发的执行日志当成用户原话、把已抛弃的需求标成当前有效、报告"已完成"却拿不出任何东西。

This skill is the fix: rebuild the true state from evidence — chat logs, git, artifacts, knowledge base — and make every claim carry its source. No guessing, no fabrication, and "done" means verifiable evidence exists.
本技能就是解药：从证据（聊天记录、git、产物、知识库）重建真实状态，让每条结论都带着出处。不猜、不编，"做完了"= 拿得出可验证的证据。

## What problem it solves（解决什么问题）

- A new AI takes over a project and doesn't know what was agreed, what was abandoned, and what is actually done. / 新 AI 接手项目，不知道哪些已商定、哪些已抛弃、哪些真做完了。
- An AI claims "already implemented" but nothing was ever landed (a real incident: 10,000+ claimed fields, 0 present). / AI 声称"已实现"，但什么都没落地（真实事件：10,000+ 条声称，0 条存在）。
- Conversation archives mix the user's own words with forwarded execution results — quoting the wrong one corrupts the requirements ledger. / 聊天记录里混着用户原话和转发的执行结果——引用错了，需求账本就被污染。

## Core rules（核心原则，不可违背）

1. **Never complete from model memory** — information absent from the source archives is marked "not found / cannot judge". / **不用模型记忆补全**——原始档案里没有的信息标"未找到/无法判断"。
2. **Every conclusion must carry its source** — conversation volume/turn, file path, git commit, hash. / **每条结论必须标注来源**——对话卷/回合、文件路径、git 提交、哈希。
3. **Message classification** — user messages are classified into A) direct user speech (highest evidence), B) forwarded execution results (proves execution, not intent), C) attachment placeholders. Mixing B into A is the most expensive mistake in this work. / **消息三分类**——用户消息分三类：A 用户原话（最高证据）、B 转发的执行结果（只证明执行，不代表意图）、C 附件占位。把 B 当 A 是这行最贵的错误。
4. **Requirement status judged from the LATEST dialogue evidence** — current / abandoned (with the user's exact words) / deferred (with words + resume conditions). User silence ≠ acceptance. / **需求状态以最新对话证据判定**——当前有效 / 彻底抛弃（附用户原话）/ 暂缓（附原话+恢复条件）。用户沉默 ≠ 接受。
5. **"Landing" must be programmatically verified** — any claim of "implemented / fixed / completed" is scanned against the actual artifacts before it enters a report. / **"落地"必须程序化验证**——任何"已实现/已修复/已完成"的声称，写进报告前都要对照实际产物扫描。
6. **Infer what can be strongly inferred** — decisions clearly implied by context are inferred and labeled 【inferred】with evidence, not punted back to the user. / **可强推断的决策主动推断**——上下文明确隐含的决策，标注【推断】附证据，不推回给用户。
7. **Confirm the output plan with the user before generating final files** — file list + directory, in self-explanatory language. / **生成最终文件前先与用户确认**——列出文件清单+生成目录（自解释命名），用户同意后才生成。

## Pipeline（阶段流程）

1. **Evidence inventory / 证据盘点** — list all sources (chat archives, git, artifacts, knowledge base, old summaries) with types/sizes/hashes; register branch, HEAD, reflog, uncommitted changes; never modify repository state. 列出全部证据源（聊天档案/git/产物/知识库/旧版总结），登记分支、HEAD、reflog、未提交变更；绝不改动仓库状态。
2. **Raw dialogue extraction / 原始对话抽取** — read every volume in order, keep user messages verbatim, classify msg_type at extraction time, verify classification with spot checks + full review of forwarded messages. 按顺序逐卷读对话，用户消息一字不改保留，抽取时就做三分类，抽检+全量复核转发消息。
3. **Artifact inspection / 实际产物检查** — git reality (branch/HEAD/working tree/reflog), file existence, test logs vs `__pycache__` residue (the latter proves "ran once", not "passed"). 核对 git 现场（分支/HEAD/工作区/reflog）、文件存在性；测试日志 vs 残留缓存（后者只证明"跑过"，不证明"通过"）。
4. **Knowledge base check / 知识库检查** — 14 checks: requirements in dialogue but missing from KB, KB claims unsupported by dialogue, AI suggestions mislabeled as user decisions, plans recorded as done, stale references, orphan pages, duplicates, versions, etc. 14 项检查：对话有但知识库漏的、知识库有但对话不支持的、AI 建议误标为用户决定、计划误写为已完成等。
5. **Multi-source matching / 多源匹配** — fact matrix: each fact × 5 evidence classes × current validity × confidence. 事实矩阵：每条事实 × 5 类证据 × 当前有效性 × 置信度。
6. **Conflict audit / 冲突审计** — conflict registry (subject / source A / source B / evidence strength / recommendation / needs-user-decision). 冲突登记表（主题/来源A/来源B/证据强度/建议/是否需要用户裁决）。
7. **User confirmation of output plan / 用户确认输出方案**（mandatory gate，不可跳过）.
8. **Authoritative files / 权威重建文件** — project charter, requirements ledger (with 4 mandatory lists: current / abandoned with quotes / deferred with quotes / pending user decision), task ledger, decision record, handoff package, and a "read me first" entry file so a fresh agent can restore context by reading one index. 项目宪章、需求账本（含四类清单：当前有效/已抛弃附原话/暂缓附原话/待用户裁决）、任务账本、决策记录、交接包、"先读我"入口文件——新 AI 读一个索引就能恢复上下文。

## Real incidents that shaped this method（塑造本方法的真实事件）

- **0/10,000+ fake completion / 0/10,000+ 假完成**：a pipeline claimed "msg_type field added" in 10,000+ records — none existed. Rule: every "landed" claim is programmatically scanned before reporting. 一条流水线声称 10,000+ 条记录都加了字段——实际一条都没有。规矩：每个"已落地"声称写进报告前必须程序化扫描。
- **Forwarded result quoted as user intent / 转发结果被当成用户原话**：execution reports pasted back by the user were cited as user requirements, corrupting the requirements ledger. Rule: A/B/C classification + programmatic verification that 0 requirement references point at forwarded messages. 用户粘回的执行汇报被当成用户需求引用，污染了需求账本。规矩：三分类 + 程序化验证 0 条需求引用指向转发消息。
- **Compaction ate the chat history / 压缩吃掉了聊天记录**：a session lost 5,000+ of 6,000+ user turns to context compression — recovered from pre-update backups by content signature, and the "task panorama ledger" rebuilt from git + subagent logs. Never assert "you didn't send that" based on a truncated database. 一个会话 600+ 条用户消息被上下文压缩吞掉 5,000+ 条——从更新前备份按内容签名恢复，用 git+子代理日志重建"任务全景账本"。绝不凭截断的数据库断言"你没发过"。
- **OpenAI official export as master evidence / 官方导出作为母带证据**：recovery packages were validated against the official export — matching by minute-level time buckets + content fingerprints, restoring 5,000+ user messages, 10,000+ AI messages, and 5,000+ attachments. 恢复包对照官方导出验证——分钟级时间桶+内容指纹匹配，找回 5,000+ 条用户消息、10,000+ 条 AI 消息、5,000+ 个附件。

## Files（文件）

- `SKILL.md` — the full methodology（完整方法论，中文）.
- `restore_openai_export_attachments.py` — restores original attachments from an OpenAI official export (.dat files → original files, docx extraction without dependencies). 从 OpenAI 官方导出还原原始附件（.dat 转原文件，docx 无依赖提取）。
- `LICENSE` — MIT.

## Related（相关）

This skill pairs with [verifiable-agent-skills-ai-rule-enforcement](../verifiable-agent-skills-ai-rule-enforcement) (machine-enforced "no fake completion" checks) and the hub [verifiable-agent-skills](../verifiable-agent-skills).
本技能与「AI 规矩强制机制」（机器强制"无假完成"检查）和主仓库「verifiable-agent-skills」配套。
