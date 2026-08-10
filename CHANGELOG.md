# Changelog（更新记录）

All notable changes to this project are documented here, following Keep a Changelog with semver versioning. / 本文件按 Keep a Changelog 规范记录本项目所有重要变更。

## [1.1.1] - 2026-08-11

### Patch Changes / 补丁

- [`f40da19`](https://github.com/billyzhou0-0/verifiable-agent-skills-multi-source-project-recovery/commit/f40da19) Add `CHANGELOG.md` and `CONTRIBUTING.md`; add an **Example usage（使用示例）** section to `SKILL.md` (scenario → steps → expected output). / 添加更新记录与贡献指南；SKILL.md 新增使用示例（场景→步骤→输出）。

## [1.1.0] - 2026-08-11

### Minor Changes / 次要版本：发布打磨（Release polish）

- [`ef58b71`](https://github.com/billyzhou0-0/verifiable-agent-skills-multi-source-project-recovery/commit/ef58b71), [`a16203f`](https://github.com/billyzhou0-0/verifiable-agent-skills-multi-source-project-recovery/commit/a16203f) — README overhaul: / README 改造：
  - Description rewritten pain-point-first (EN+CN) / 描述痛点驱动（双语）
  - Topics tags added / 添加 Topics 标签
  - License + Stars badges / License 和 Stars 徽章
  - 'Why this exists' pain-point story / '为什么做这个'痛点故事
  - README fully bilingual (native-level EN + CN, every paragraph and table cell) / README 全面中英双语

## [1.0.0] - 2026-08-11

### Initial open-source release / 初始开源发布

- [`2ab89e4`](https://github.com/billyzhou0-0/verifiable-agent-skills-multi-source-project-recovery/commit/2ab89e4) — Initial release. / 初始发布。

- **8-stage recovery pipeline** — evidence inventory → raw dialogue extraction → artifact inspection → knowledge-base check → multi-source matching → conflict audit → user confirmation → authoritative files (charter, requirements ledger with 4 mandatory lists, task ledger, decision record, handoff package, read-me-first entry). / 8 阶段恢复流程——证据盘点→对话抽取→产物检查→知识库检查→多源匹配→冲突审计→用户确认→权威文件（宪章/需求账本四类清单/任务账本/决策记录/交接包/先读我）。
- **Message triage / 消息三分类** — user messages classified as direct speech (highest evidence) vs forwarded execution results (proves execution, not intent) vs attachment placeholders; requirement references programmatically verified to point at direct speech. 用户消息分三类：原话（最高证据）/转发的执行结果/附件占位；需求引用程序化验证 0 指向转发。
- **Programmatic landing verification / 声称落地必验** — any 'implemented/fixed/completed' claim is scanned against actual artifacts before entering a report. Born from the 0/451 fake-completion incident. 任何「已落地」声称写进报告前程序化扫描；源自 0/451 假完成事件。
- **Real-incident documentation / 真实事件记录** — compaction memory loss recovery (212/245 turns), OpenAI official export as master evidence (restored 47 user + 119 AI messages + 43 attachments), forwarded-result misquotation. 记录上下文压缩丢消息恢复（212/245）、官方导出母带验证（找回 47+119+43）、转发误引等真实事件。
- **Included script / 附带脚本** — `restore_openai_export_attachments.py` (stdlib, restores .dat attachments to originals). 附件还原脚本（纯标准库）。

> Background / 背景：The methodology was forged in real recovery projects (including a project rebuilt from 14 chat volumes with 451 messages) and evolved through V01→V02 with two independent audit rounds before open-sourcing. / 方法论在真实恢复项目中成型（含 14 卷 451 条消息的项目重建），开源前经 V01→V02 演进与两轮独立审计。
