# Changelog（更新记录）

All notable changes to this project are documented here, following Keep a Changelog with semver versioning. / 本文件按 Keep a Changelog 规范记录本项目所有重要变更。

## [1.0.0] - 2026-08-11

### Initial open-source release / 初始开源发布

- Rebuild a project's true state from scattered evidence - chat logs, git, artifacts, knowledge base. Message triage, evidence-sourced conclusions, programmatic landing verification. / 从零散证据重建项目真实状态：消息三分类、结论带出处、落地程序化验证。

## Pre-release evolution（开源前演进史）

Each fix below was proven in real production. / 以下每条修复均在真实生产中验证。

### 1. AI 声称完成但没有证据

- **Fix / 修复**：一次审计发现 451 条声称已落地的记录实际 0 条存在。修复：任何「已落地」声称写进报告前必须程序化扫描验证；汇报中的自我统计只作线索不作结论。

### 2. 用户原话与执行结果混淆

- **Fix / 修复**：用户粘回的执行汇报被当成用户需求引用，污染需求账本。修复：消息三分类（原话/转发结果/附件），需求引用程序化验证 0 条指向转发消息。

### 3. 上下文压缩丢消息

- **Fix / 修复**：一个会话 245 条用户消息被压缩吞掉 212 条。修复：从更新前备份按内容签名恢复；用 git+子代理日志重建「任务全景账本」；绝不凭截断的数据库断言用户没发过。

### 4. 恢复包与官方导出有缺口

- **Fix / 修复**：声称「全量抽取」实际缺 47 条用户消息 + 119 条 AI 消息 + 43 个附件。修复：以官方导出为母带，时间桶+内容指纹对齐补全。

### 5. 可推断的决策被推回用户

- **Fix / 修复**：用户不满「这一点应该根据上下文判断出来」。修复：证据链完整、结论唯一的决策主动推断并标【推断】附依据，只有证据不足才交用户裁决。
