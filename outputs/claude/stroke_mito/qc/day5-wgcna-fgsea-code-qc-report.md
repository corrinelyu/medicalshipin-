# 质量控制报告：stroke_mito day5 WGCNA/FGSEA/Proteomaps 代码资产

## 对象

- 代码文件：`/home/tingtinglv/n_medical/raw/作曲家 非肿瘤 stroke_mito/day5_WGCNA.R`
- 派生草稿：`/home/tingtinglv/n_medical/outputs/claude/stroke_mito/code-assets/day5-wgcna-fgsea-code-card.md`
- 上游依赖：`key_train_exprSet.Rdata`、`cluster.txt`
- 主要输出：`turquoise.txt`、`alldiff_cluster.Rdata`、`prote_c2.tsv`、`prote_c3.tsv`
- 检查日期：2026-05-31
- 检查 Agent：n_medical 质量控制流程

## 通过项

- 脚本覆盖 day5 主流程：WGCNA 共表达模块、module-trait 相关、turquoise 模块导出、cluster1/2/3 vs other 差异分析、GO BP FGSEA、NES 热图和 Proteomaps 输入表导出。
- 已明确依赖 day2 的 `key_train_exprSet.Rdata` 和 day4 的 `cluster.txt`，并围绕 day4 的三个 cluster 构造 `Cluster1`、`Cluster2`、`Cluster3` 三个 0/1 trait。
- WGCNA 关键参数在脚本中可见：top MAD 2000、`goodSamplesGenes()`、`cutHeight = 60`、`powers = 1:30`、`softPower = sft$powerEstimate`、`TOMType = "unsigned"`、`minModuleSize = 30`、`mergeCutHeight = 0.25`。
- FGSEA 使用 `msigdbr` 的 Homo sapiens C5 GO BP 基因集，三组 cluster 分别通过 limma 形成 preranked 输入。
- Proteomaps 部分将 cluster2/cluster3 上调差异基因从 SYMBOL 转为 UNIPROT，并写出 `prote_c2.tsv`、`prote_c3.tsv`。
- 未将结果写入长期 `wiki/`。

## 问题项

| 问题 | 风险等级 | 证据 | 修正建议 |
|---|---|---|---|
| `key_train_exprSet.Rdata` 对象名和矩阵方向未校验 | 高 | `load('key_train_exprSet.Rdata')` 后直接使用 `rt` | 运行前检查 `exists("rt")`、`is.matrix/data.frame(rt)`、`rt` 是否为 gene x sample、是否全为数值 |
| `cluster.txt` 与表达矩阵样本强绑定但未阻断检查 | 高 | `rt = rt[, rownames(cluster)]` | 先检查 `all(rownames(cluster) %in% colnames(rt))`、样本唯一性、是否只含 IS 样本；不满足时 `stop()` |
| cluster trait 只支持三类分型 | 高 | 手工构造 `Cluster1`、`Cluster2`、`Cluster3` | 若 day4 聚类数改变，应自动按 `unique(cluster$Cluster)` 构造设计矩阵 |
| WGCNA top MAD 2000 硬编码 | 中 | `order(apply(rt,1,mad), decreasing = T)[1:2000]` | 参数化基因数，并记录实际可用基因数；不足 2000 时避免越界或 NA |
| `goodSamplesGenes()` 结果只部分记录 | 中 | 只打印被移除基因/样本，未保存清单 | 保存 QC 表，记录删除前后样本数、基因数、被删 ID |
| 样本离群 `cutHeight = 60` 主观指定 | 高 | `cutreeStatic(sampleTree, cutHeight = 60, minSize = 10)` | 根据样本树图说明阈值依据；输出保留/剔除样本清单；敏感性比较不同阈值 |
| 注释写“不丢样本”但代码会丢样本 | 中 | 注释为“我们不丢样本了”，但执行 `datExpr0[keepSamples, ]` | 修正注释；若确实不丢样本，应设置全部保留并说明原因 |
| `softPower` 可能为 `NA` | 高 | `softPower = sft$powerEstimate` 后直接用于 `adjacency()` 和 `blockwiseModules()` | 若 `is.na(softPower)`，需要手工选择并记录 scale-free R2、mean connectivity 和选择依据 |
| `adjacency` 对象计算后未使用 | 低 | `adjacency = adjacency(datExpr, power = softPower)`，后续直接 `blockwiseModules()` | 若不用于后续分析可删除，减少内存占用；或保存/解释用途 |
| `blockwiseModules()` 参数未做敏感性分析 | 中 | 固定 `unsigned`、`minModuleSize = 30`、`mergeCutHeight = 0.25` | 比较 signed/unsigned、不同模块大小和合并阈值对模块和 trait 相关的影响 |
| TOM 输出会污染当前工作目录 | 中 | `saveTOMs = TRUE`、`saveTOMFileBase = "PRTOM"` | 使用显式输出目录和文件前缀；记录 `PRTOM-block.*.RData` 是否应保留 |
| turquoise 模块选择缺少依据 | 高 | `module = c('turquoise')` | 根据 module-trait heatmap 的相关系数、p 值和研究问题选择模块；不要只因颜色选择 |
| module-trait 相关未校正多重检验 | 中 | `corPvalueStudent()` 后直接展示 p 值 | 对模块 x trait 的 p 值做 FDR 校正，并报告样本数和相关方法 |
| FGSEA 使用 `pval` 而不是 `padj` 筛选 | 高 | `filter(abs(NES)>1 & pval<0.01)` | 正式结果优先使用 `padj`/FDR；若使用 nominal p 值，应明确为探索性 |
| `fgsea(..., nperm = 1000)` 可复现性和版本风险 | 中 | `fgsea(pathways = BP, stats = ranks, ..., nperm = 1000)` | 固定 fgsea 版本；考虑 `fgseaMultilevel()`；记录随机种子和 sessionInfo |
| cluster1/2/3 差异分析没有协变量 | 中 | `design = model.matrix(~ group_list)` | 如样本来自不同 GEO 队列，需评估批次、年龄、性别、卒中时间等混杂；至少说明未调整 |
| limma 输入用全量 `rt`，但 cluster 只含聚类样本 | 高 | WGCNA 前过滤过样本，FGSEA 前只检查 `identical(colnames(rt), rownames(cluster))` | 确认 FGSEA 使用的 `rt` 与 `cluster` 行名完全一致；若 WGCNA 过滤了样本，不要混用过滤前后对象 |
| 通路热图随机抽 20 条不可复现且可能报错 | 高 | `sample(1:nrow(sig_BP_cX), 20)` | 改为按 `padj` 或 `abs(NES)` 选 top N；若不足 20 条用 `min(20, nrow(...))`；保存抽样 seed |
| 合并通路后 NA 填 0 可能误导 | 中 | `merged3[is.na(merged3)] <- 0` | 将未显著/未抽中的通路与真实 NES=0 区分；热图中可用 NA 颜色或显式标注缺失 |
| `alldiff_cluster.Rdata` 只保存差异结果，不保存 FGSEA 结果 | 中 | `save(c1_allDiff,c2_allDiff,c3_allDiff,file='alldiff_cluster.Rdata')` | 同步保存 `BP_c1/2/3`、`sig_BP_c1/2/3`、`merged3` 和参数，便于复现图形 |
| Proteomaps 只导出 cluster2/3，未说明 cluster1 | 中 | 只创建 `prote_c2.tsv`、`prote_c3.tsv` | 说明 cluster1 未导出的原因；若无特殊原因，应统一输出 cluster1/2/3 |
| SYMBOL 到 UNIPROT 映射未记录丢失比例 | 高 | `bitr()` 后直接 `distinct()` 和 `merge()` | 输出输入基因数、成功映射数、去重后 UNIPROT 数、未映射 SYMBOL 清单 |
| Proteomaps 输入未校验格式 | 中 | `write.table(..., col.names = F)` | 上传前确认 Proteomaps 当前要求：物种、ID 类型、是否无表头、数值列含义和分隔符 |
| 缺少运行验证 | 中 | 当前仅代码阅读，无 R 控制台日志或输出尺寸记录 | 在隔离 R 环境分块运行，记录 `sessionInfo()`、输入维度、模块数量、FGSEA 结果行数和导出表行数 |

## 重点核查清单

- 上游文件：确认 `key_train_exprSet.Rdata` 来自 day2，`cluster.txt` 来自 day4，且两者样本 ID 完全一致。
- WGCNA 输入：记录 top MAD 2000 前后的基因数、样本数、缺失值、零方差基因和 `goodSamplesGenes()` 结果。
- 样本过滤：保存 `cutHeight = 60` 下被保留/剔除的样本；确认后续 module-trait、FGSEA 使用的是同一批样本。
- 软阈值：记录 `powers = 1:30` 的 fitIndices 图和表；如果 `softPower` 手动指定，必须写明原因。
- 模块识别：记录 `table(net$colors)`、模块颜色、模块基因数、`blockwiseModules()` 参数和 TOM 文件名。
- module-trait：报告 `moduleTraitCor`、`moduleTraitPvalue`、FDR 校正结果；解释为什么关注 turquoise。
- FGSEA：保存每个 cluster 的全量 `BP_cX` 和显著 `sig_BP_cX`，优先以 `padj` 判断显著性。
- 热图：避免随机通路抽样；若保留随机抽样，必须设置 seed 并保存被选 pathway 清单。
- Proteomaps：记录 cluster2/3 上调基因数、UNIPROT 映射成功率、去重规则和最终 `prote_c2.tsv`/`prote_c3.tsv` 行数。

## 入库结论

- 是否允许进入长期 `wiki/`：暂不允许。
- 当前可作为 `outputs/` 中的 day5 WGCNA/FGSEA/Proteomaps 代码资产草稿。
- 入库前需要：
  - 实际运行或分块运行 day5 脚本，记录 R 版本、包版本、输入输出维度、模块数量、FGSEA 行数和 Proteomaps 导出行数。
  - 修复 `cluster.txt` 样本顺序校验、top MAD 2000、`cutHeight = 60`、`softPower`、turquoise 模块选择和随机 sample 20 通路热图的硬编码问题。
  - 将 FGSEA 显著性从 nominal `pval` 切换或补充为 `padj`，并保存全量 FGSEA 结果。
  - 对 `alldiff_cluster.Rdata`、`prote_c2.tsv`、`prote_c3.tsv` 增加对象和行数核查。
  - 将 WGCNA 模块、FGSEA 通路和 Proteomaps 图全部标注为探索性发现，不能写成机制结论。

## 后续建议

- 建议把 day5 拆成三个可复用脚本或章节：`WGCNA_module_trait`、`cluster_fgsea_go_bp`、`proteomaps_export`。
- 正式课程笔记中应保留参数表、输入输出维度表和运行日志；当前版本只适合代码学习，不适合直接入 wiki。
