# Changelog（更新记录）

## Open-source release / 开源发布

- Rebuild a project's true state from scattered evidence — message classification, evidence-sourced conclusions, programmatic landing verification. / 从零散证据重建项目真实状态：消息三分类、结论带出处、落地程序化验证。

## Initial version / 最初版本

- The recovery methodology took shape in a real project: an audit found 10,000+ records claiming "landed" with zero actually present — the AI's "done" had no evidence behind it. Fix: message triage (user speech / forwarded execution results / attachments), every conclusion carries its source, every "landed" claim is programmatically verified before it enters a report. / 从证据恢复方法论在真实项目中成型：审计发现 10,000+ 条声称「已落地」的记录实际全部查无实据——AI 的「已完成」没有任何证据支撑。修复：消息三分类（用户原话/转发结果/附件）、每条结论必须带出处、任何「已落地」声称写进报告前程序化验证。

## Second update / 第二次更新

- User speech got mixed with forwarded execution results, polluting the requirements ledger → requirement references are now programmatically verified; context compression swallowed 5,000+ user messages → recovered from pre-update backups by content signature, rebuilt the task panorama ledger from git and sub-agent logs; the recovery package had gaps vs the official export (thousands of messages and hundreds of attachments missing) → the official export became the master evidence, aligned by time-bucket + content fingerprint. / 出现用户原话与执行结果混淆、污染需求账本的问题 → 需求引用程序化验证；上下文压缩吞掉 5,000+ 条用户消息 → 从备份按内容签名恢复、用 git 与子代理日志重建任务全景账本；恢复包与官方导出存在缺口（数千条消息与数百个附件缺失）→ 以官方导出为母带、时间桶+内容指纹对齐补全。

## Third update / 第三次更新

- Inferable decisions were being punted back to the user → a proactive-inference rule was added: decisions with complete evidence and a single conclusion are inferred directly and labeled 【inferred】 with evidence; only genuinely ambiguous ones go to the user. / 可强推断的决策被推回用户 → 新增主动推断原则：证据链完整、结论唯一的决策直接推断并标注【推断】附依据，只有证据不足才交用户裁决。
