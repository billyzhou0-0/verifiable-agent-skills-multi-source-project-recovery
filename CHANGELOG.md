# Changelog（更新记录）

All notable changes to this project are documented here, following Keep a Changelog with semver versioning. / 本文件按 Keep a Changelog 规范记录本项目所有重要变更。

> Versions 0.x document the real evolution of this methodology before open-sourcing (verified against internal git history, audit reports, and knowledge-base archives); 1.x documents the open-source release. / 0.x 记录开源前方法论的真实演进史（经内部存档核实）；1.x 记录开源发布。

## [0.1.0] - 2026-08-03

### Pre-release (internal) / 开源前内部版本

- 恢复方法论 V01 诞生——首次红队审计（审计报告 001）与恢复实践后成型：多源证据盘点、需求状态判定（当前/抛弃/暂缓，附原话）。/ 首次审计后恢复方法论 V01 成型。

## [0.2.0] - 2026-08-03

### Pre-release (internal) / 开源前内部版本

- V02 重大升级——审计 002 发现 **0/451 虚假完成声明**（声称 msg_type 字段已加、实际全缺失）：确立消息三分类（用户原话/转发执行结果/附件）、声称落地必验、需求证据引用必须标注消息类型。/ 0/451 事件后 V02 升级。

## [0.3.0] - 2026-08-04

### Pre-release (internal) / 开源前内部版本

- 审计 004 遗留项与接管：隐含决策主动推断原则（可强推断的决策标【推断】附依据，不推回用户）。/ 推断原则确立。

## [0.4.0] - 2026-08-06

### Pre-release (internal) / 开源前内部版本

- 审计 005 母带全面核验：对照 OpenAI 官方导出，时间桶+内容指纹对齐，找回 47 条用户消息 + 119 条 AI 消息 + 43 个原始文档附件；无损合并用追加章节而非打散插入。/ 母带核验补全。

## [0.5.0] - 2026-08-10

### Pre-release (internal) / 开源前内部版本

- 技能化：方法论整理为 multi-source-project-recovery 技能（15:13），含实战陷阱全集（上下文压缩恢复/时区坑/子代理回执不可信）。/ 技能化收尾。

## [1.0.0] - 2026-08-11

### Initial open-source release / 初始开源发布

- 开源发布：README（痛点故事+双语）+ MIT + 独立仓库。/ 开源发布。
