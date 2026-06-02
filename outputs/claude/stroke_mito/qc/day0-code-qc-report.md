# 质量控制报告：stroke_mito day0 代码资产

## 对象

- 代码文件：`/home/tingtinglv/n_medical/raw/作曲家 非肿瘤 stroke_mito/day0_预习.R`
- 派生草稿：`/home/tingtinglv/n_medical/outputs/claude/stroke_mito/code-assets/day0-prestudy-code-card.md`
- 检查日期：2026-05-24
- 检查 Agent：n_medical 质量控制流程

## 通过项

- 代码卡片保留了原始脚本路径和课程说明路径。
- 已列出主要依赖包、输入文件、输出文件、核心流程和常见报错。
- 已明确标记路径、分组、注释列号、基因集行范围等硬编码风险。
- 未将草稿写入长期 `wiki/`。

## 问题项

| 问题 | 风险等级 | 证据 | 修正建议 |
|---|---|---|---|
| 工作目录写死 | 高 | `setwd('D:/work/stroke_mito/')` | 改为项目相对路径或在卡片中明确要求用户修改 |
| 分组向量手工写死 | 高 | `group_list=c(rep('CT',23),rep('IS',69))` 等 | 必须根据 `pdata` 核查样本顺序和分组含义 |
| 注释文件列号写死 | 中 | `anno = anno[,c(1,11)]` | 每个平台先检查 `colnames(anno)`，再选择 ID 和 symbol 列 |
| 基因集范围写死 | 中 | `gene=gene[3:31,]` | 根据 GMT 文件结构和目标基因集长度调整 |
| 缺少可复现运行记录 | 中 | 当前只读取代码，未实际运行脚本 | 后续在隔离目录运行小样本或完整脚本并记录 sessionInfo |
| 热图输入可能为空 | 中 | `allDiff[rownames(allDiff) %in% gene,]` | 增加交集数量检查和空结果提示 |

## 入库结论

- 是否允许进入长期 `wiki/`：暂不允许。
- 当前可作为 `outputs/` 中的代码资产草稿。
- 入库前需要：
  - 对照 day0 视频补充时间戳。
  - 至少运行一次脚本或关键片段，记录 R 版本、包版本和输出文件。
  - 将硬编码路径、分组、平台注释列号写成可复用说明。
