# 质量控制报告：stroke_mito day1 代码资产

## 对象

- 代码文件：`/home/tingtinglv/n_medical/raw/作曲家 非肿瘤 stroke_mito/day1_clear.R`
- 派生草稿：`/home/tingtinglv/n_medical/outputs/claude/stroke_mito/code-assets/day1-clear-code-card.md`
- 检查日期：2026-05-26
- 检查 Agent：n_medical 质量控制流程

## 通过项

- 代码卡片保留了原始脚本路径、课程说明路径和主要输出文件。
- 已区分 `GSE16561`、`GSE58294` 两条数据整理流程。
- 已记录核心步骤：表达矩阵读取、标准化、ID 转换、共同基因合并、ComBat 去批次、PCA 检查和 mitophagy ssGSEA。
- 已明确标记硬编码路径、手工分组、平台注释列号和基因集行范围等复用风险。
- 未将草稿写入长期 `wiki/`。

## 问题项

| 问题 | 风险等级 | 证据 | 修正建议 |
|---|---|---|---|
| 工作目录和注释文件路径写死 | 高 | `setwd('d:/work/stroke_mito/')`、`d:/Rlearning/platform/GPL570-55999.txt` | 改为项目相对路径；代码卡中保留原始路径并提示用户修改 |
| 分组向量手工写死 | 高 | `group_list=c(rep('IS',39),rep('CT',24))`、`group_list2=c(rep('CT',23),rep('IS',69))` | 必须从 `pdata` 中核查样本顺序和分组含义后再生成分组 |
| 队列批次与疾病分组可能混杂 | 高 | 两个 GEO 队列被合并后用 ComBat 去批次，后续又作为训练数据做诊断模型 | 检查每个批次内病例/对照分布；后续建模需要外部验证或按队列分层验证 |
| 注释文件列号写死 | 中 | `anno = anno[,c(1,6)]`、`anno = anno[,c(1,11)]` | 每个平台先检查 `colnames(anno)`，确认探针 ID 和 symbol 列 |
| 文件名拼写异常 | 低 | 输出 `merge.normalzie.txt` | 保留原文件名以兼容脚本，但在文档中标注疑似应为 `normalize` |
| 基因集范围写死 | 中 | `gene=gene[3:31,]` | 根据 GMT 文件结构和目标基因集长度动态提取基因 |
| 缺少运行记录 | 中 | 当前仅代码阅读，未执行脚本 | 后续在隔离 R 环境运行，记录 `sessionInfo()`、输入文件尺寸、输出文件尺寸 |
| ComBat 前缺少缺失值/数值型检查 | 中 | 合并矩阵由 `matrix(as.numeric(...))` 强制转换 | 增加 NA 数量检查、表达值分布检查和样本列名检查 |
| PCA 只按数据集着色 | 低 | `Type=Project` | 建议同时按疾病分组、批次、样本来源画图，判断是否过度校正 |

## 入库结论

- 是否允许进入长期 `wiki/`：暂不允许。
- 当前可作为 `outputs/` 中的 day1 代码资产草稿。
- 入库前需要：
  - 对照 `day1_clear.mp4` 补充视频时间戳。
  - 至少运行一次脚本或关键片段，记录 R 版本、包版本、输入输出文件和错误信息。
  - 核查 `GSE16561`、`GSE58294` 的 `pdata` 与 `group_list` 是否完全一致。
  - 检查批次与疾病分组是否混杂，并说明后续建模验证策略。
- 需要更新的索引/日志：`log.md`、`projects/000-first-course-run.md`、`health-check.md`。
