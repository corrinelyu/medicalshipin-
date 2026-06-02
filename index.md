# n的宝库

创建日期：2026-05-18  
定位：个人医学科研知识库 Agent，用于网课消化、论文/指南深读、代码复用、课题分析和知识问答。

## 快速入口

- [[AGENTS]]：项目级 Agent 工作规范
- [[log]]：处理日志
- [[health-check]]：知识库健康检查
- [[projects/000-first-course-run]]：第一门课程跑通清单
- [[wiki/index]]：长期知识层索引
- `agents/`：subagent 提示词
- `templates/`：知识卡片与流程模板
- `raw/`：原始资料层
- `outputs/`：AI 草稿与中间输出层
- `wiki/`：长期知识层

## 当前 MVP

- 主控 Agent
- 资料摄入 Agent
- 视频字幕 Agent
- 课程切片 Agent
- 医学知识抽取 Agent
- 代码资产 Agent
- 知识库整理 Agent
- 检索问答 Agent
- 质量控制 Agent

## 第一阶段目标

1. 跑通一门课程或一个小项目。
2. 建立资料清单。
3. 生成带来源的转录、切片、知识卡片和代码卡片。
4. 完成质量控制。
5. 将合格内容升级到 `wiki/`。

## 当前课程项目

- `stroke_mito`：当前 `raw/` 中的真实第一门课程，课程名为“生信作曲家非肿瘤暑期创新发文计划 ultra”。已生成资料摄入清单、课程概览、day0 代码资产草稿、R 包安装 SOP、ASR 尝试记录和质控报告。
- `sc_NMF`：历史中间产物，已有资料摄入清单、视频检查、`pre1.mp4` ASR、课程切片草稿和 ASR 质控报告。
- 当前状态：草稿保留在 `outputs/`，尚未进入长期 `wiki/`。
