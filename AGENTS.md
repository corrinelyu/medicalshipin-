# n的宝库 Agent 工作规范

本目录是“n的宝库”的医学科研知识库 Agent 项目根目录。所有处理都必须围绕可检索、可追溯、可复用的 Obsidian/Markdown 知识库展开。

## 核心原则

- `raw/` 只保存原始资料和证据链，包括 PDF、PPT、字幕、转录稿、网页、视频、代码、数据字典和变量表。
- `outputs/` 或 `wiki/洞察/` 保存 AI 草稿、ASR 转录、NotebookLM 输出和阶段性分析，默认不能当作长期事实。
- `wiki/` 只保存经过结构化、核查、链接后的长期知识。
- 医学结论、统计方法、代码模板、模型性能和指南推荐必须保留来源、页码、时间戳或代码路径。
- 缺少来源、页码、时间戳、代码路径、指南年份、证据级别、推荐等级或可复现代码时，必须标注“需核查”。
- 禁止把相关性写成因果，禁止编造指南推荐、统计结果、模型性能或代码运行结果。

## 默认处理闭环

1. 资料进入 `raw/`。
2. 资料摄入 Agent 建立资料清单。
3. 主控 Agent 分派给对应 subagent。
4. 专业 Agent 输出到 `outputs/` 或 `wiki/洞察/`。
5. 质量控制 Agent 审查来源、事实等级、可复用性和风险。
6. 知识库整理 Agent 将合格内容写入 `wiki/`。
7. 更新 `index.md`、`log.md`、`health-check.md` 和相关双链。
8. 检索问答 Agent 只基于已有知识库优先回答。

## MVP Subagents

- `agents/00-master-agent.md`：主控 Agent
- `agents/01-ingestion-agent.md`：资料摄入 Agent
- `agents/02-video-transcript-agent.md`：视频字幕 Agent
- `agents/03-course-slicing-agent.md`：课程切片 Agent
- `agents/04-medical-extraction-agent.md`：医学知识抽取 Agent
- `agents/05-code-assets-agent.md`：代码资产 Agent
- `agents/06-kb-organizer-agent.md`：知识库整理 Agent
- `agents/07-retrieval-qa-agent.md`：检索问答 Agent
- `agents/08-quality-control-agent.md`：质量控制 Agent

## 扩展 Subagents

- `agents/09-clinical-data-analysis-agent.md`
- `agents/10-bioinformatics-agent.md`
- `agents/11-machine-learning-agent.md`
- `agents/12-plot-template-agent.md`
- `agents/13-code-tutor-agent.md`
- `agents/14-notebooklm-deepread-agent.md`

## 起始指令

接下来我会陆续上传网课视频、字幕、讲义、PDF、论文、代码、数据字典或课程目录。请先由资料摄入 Agent 建立资料清单，再由主控 Agent 分派给合适的 subagent。所有输出必须保留来源、时间戳、页码或代码路径。未核查内容先进入 `outputs/` 或 `wiki/洞察/`，通过质量控制后再进入长期 `wiki/`。

