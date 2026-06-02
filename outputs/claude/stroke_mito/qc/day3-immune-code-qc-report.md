# 质量控制报告：stroke_mito day3 免疫分析代码资产

## 对象

- 代码文件：`/home/tingtinglv/n_medical/raw/作曲家 非肿瘤 stroke_mito/day3_immune.R`
- 上游依赖：`key_train_exprSet.Rdata`、`gene_rfe_rf.Rdata`
- 检查日期：2026-05-31
- 检查 Agent：n_medical 质量控制流程

## 通过项

- 脚本覆盖了 day3 免疫分析主流程：CIBERSORT、MCPcounter、mitophagy 基因与免疫细胞相关性、诊断基因与免疫细胞相关性、TOMM20 免疫细胞散点图、炎症通路相关性。
- 已使用 `IOBR::deconvo_cibersort()` 和 `IOBR::deconvo_mcpcounter()`，并在关键步骤调用 `identical()` 检查免疫输出样本 ID 与 `anno` 行名是否一致。
- 相关性分析使用 `psych::corr.test(..., method = "spearman", adjust = "fdr")`，方向上符合非参数相关和多重校正需求。
- 对 CIBERSORT 和 MCPcounter 中疑似全 0 或无效免疫细胞列做了手工删除。
- 未将结果写入长期 `wiki/`。

## 问题项

| 问题 | 风险等级 | 证据 | 修正建议 |
|---|---|---|---|
| IOBR 依赖安装不可复现 | 高 | `devtools::install_github("IOBR/IOBR")` 被注释，脚本推荐 `devtools::install_local('IOBR-master.zip')`，随后直接 `library("IOBR")` | 记录本地 `IOBR-master.zip` 路径、版本和安装日志；入库前固定 IOBR 版本或提供安装 SOP |
| 上游 Rdata 文件强依赖但未校验 | 高 | `load('key_train_exprSet.Rdata')`、`load('gene_rfe_rf.Rdata')` | 在报告/代码卡中说明这两个文件由 day2 生成；运行前检查对象名、维度、`rt` 行列含义、`anno` 行名和 `gene` 内容 |
| 样本顺序只检查不阻断 | 高 | `identical(ciber$ID,rownames(anno))`、`identical(rownames(ciber),rownames(anno))`、`identical(rownames(mcp),rownames(anno))` 仅打印 TRUE/FALSE | 若为 `FALSE` 应立即 `stop()`；相关性前必须强制按 `anno` 或表达矩阵样本顺序重排 |
| CIBERSORT 输出维度硬删列 | 高 | `ciber=ciber[,-(23:25)]` | 不应按列号删除；应按列名删除非细胞统计列或元数据列，并记录 `dim(ciber)`、`colnames(ciber)` |
| CIBERSORT 全 0 列手工删除 | 中 | 删除 `Plasma_cells_CIBERSORT`、`T_cells_follicular_helper_CIBERSORT`、`Dendritic_cells_resting_CIBERSORT` | 用 `colSums(ciber == 0) == nrow(ciber)` 或方差为 0 自动识别，并输出被删列清单 |
| MCPcounter 输出维度和列删除需确认 | 中 | `mcp=IOBR::deconvo_mcpcounter(eset=rt)` 后删除 `Endothelial_cells_MCPcounter`、`Fibroblasts_MCPcounter` | 记录 MCPcounter 输出维度和每列分布；说明删除原因是全 0、缺失、无变异还是课程选择 |
| `gene[3:31]` 硬编码 | 高 | `gene=gene[3:31,]`、`read.table('BIOCARTA_INFLAM_PATHWAY.v7.5.1.gmt')[3:31]` | 按 GMT 格式动态提取第 3 列以后全部基因；不要假设目标基因数固定为 29 |
| `mutate()` 和 `%>%` 在前半段未加载来源包 | 高 | 第一次 `heatmap=mutate(...) %>% mutate(...)` 之前仅加载 `psych`、`reshape2`，`library(tidyverse)` 到炎症部分才出现 | 在首次使用前加载 `dplyr`/`magrittr`/`tidyverse`，或改成 base R 写法 |
| 孤立的 `B` 会导致运行中断 | 高 | CIBERSORT 第一张热图后单独一行 `B` | 删除该行或明确赋值对象；否则脚本运行到此处会报 `object 'B' not found` |
| `rt` 对象被反复覆盖，后续含义易混乱 | 高 | `rt` 先为表达矩阵，再被筛为 mitophagy 基因并转置；随后 `load('gene_rfe_rf.Rdata')` 后又 `rt=rt[,colnames(rt) %in% gene]` | 使用明确对象名，如 `expr_all`、`mito_expr_t`、`diagnostic_expr_t`，避免覆盖导致维度错误 |
| 诊断基因相关性可能接错对象 | 高 | `load('gene_rfe_rf.Rdata')` 后直接 `rt=rt[,colnames(rt) %in% gene]`，依赖 `gene` 覆盖为 day2 诊断基因列表 | 读取后立即检查 `gene` 是否为预期诊断基因；不要复用 mitophagy 的 `gene` 变量名 |
| TOMM20 散点图未检查变量存在 | 中 | `ggscatterstats(data,x = 'TOMM20',y='Neutrophils_MCPcounter')`、`T_cells_MCPcounter` | 绘图前检查 `TOMM20`、目标免疫细胞列是否存在且非全 0；记录样本数和相关方法 |
| 炎症基因集读取方式不稳 | 高 | `gene=read.table('BIOCARTA_INFLAM_PATHWAY.v7.5.1.gmt')[3:31]` | 先完整读取 GMT，再转置/提取第 3 列以后；当前写法按列截取，若文件结构变化会错 |
| 炎症部分 `rt2` 未使用诊断基因 | 高 | `load('gene_rfe_rf.Rdata')` 后 `rt2=rt[rownames(rt)%in% gene,]`，此时 `gene` 是炎症基因集而非诊断基因 | 若目的是诊断基因 vs 炎症基因，应分别命名 `diagnostic_genes` 和 `inflam_genes` 并构造两个矩阵 |
| 多重校正范围需说明 | 中 | `corr.test(..., adjust = "fdr")` 分别对不同矩阵运行 | 报告 FDR 是在每个相关矩阵内校正，还是跨全部分析统一校正；正式输出需说明 |
| 依赖包过多且部分未实际使用 | 中 | `depens` 包含 `survival`、`survminer`、`DESeq2`、`biomaRt`、`caret`、`glmnet`、`timeROC` 等 | 精简 day3 免疫分析依赖；区分必需包、可选包、上游 day2 包 |
| 缺少运行记录 | 中 | 当前仅代码阅读，未执行脚本 | 在隔离 R 环境运行或分块运行，记录 R 版本、包版本、输入文件尺寸、CIBERSORT/MCPcounter 输出尺寸和报错 |

## 重点核查清单

- `key_train_exprSet.Rdata`：应包含训练表达矩阵 `rt` 和样本注释 `anno`；需要确认 `rt` 是 gene × sample，`anno` 行名与样本列名一致。
- `gene_rfe_rf.Rdata`：应包含 day2 筛出的诊断基因向量；需要确认变量名 `gene` 是否覆盖了前面 mitophagy/炎症基因集。
- CIBERSORT：运行后记录原始 `dim(ciber)`、`head(ciber$ID)`、删除元数据列后的维度、全 0 列名、最终列名。
- MCPcounter：运行后记录原始 `dim(mcp)`、删除列前后维度、被删列分布和删除理由。
- 样本顺序：相关性矩阵前必须确认 `rownames(ciber)`、`rownames(mcp)`、`rownames(rt)` 与 `anno` 或表达矩阵样本顺序完全一致。
- 统计输出：Spearman 相关系数和 FDR 校正 p 值可用，但正式报告需明确多重校正范围，避免只用星号解释显著性。

## 入库结论

- 是否允许进入长期 `wiki/`：暂不允许。
- 当前可作为 `outputs/` 中的 day3 免疫分析代码 QC 草稿。
- 入库前需要：
  - 实际运行或至少分块运行 day3 脚本，记录运行环境、输入输出维度和错误信息。
  - 修复孤立 `B`、前半段缺少 `tidyverse`/`dplyr` 加载、`gene[3:31]` 硬编码和 CIBERSORT 列号硬删。
  - 明确 `key_train_exprSet.Rdata` 与 `gene_rfe_rf.Rdata` 的来源、对象名和样本顺序。
  - 对 CIBERSORT/MCPcounter 输出列、全 0 列和删除理由形成可复现记录。
  - 将 TOMM20 和 BIOCARTA_INFLAM_PATHWAY 结果标注为探索性相关分析，不写成机制结论。

## 后续建议

- 建议先生成 day3 代码卡片草稿，但当前任务要求不修改代码卡文件，因此本次未创建或更新代码卡。
- 若后续进入课程切片，应把“免疫浸润估计”“相关性热图”“诊断基因-免疫细胞散点图”“炎症通路相关性”分成四个小节，并在每节标出上游依赖和可复现风险。
