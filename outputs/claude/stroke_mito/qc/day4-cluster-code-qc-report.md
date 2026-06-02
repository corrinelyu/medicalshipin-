# 质量控制报告：stroke_mito day4 聚类代码资产

## 对象

- 代码文件：`/home/tingtinglv/n_medical/raw/作曲家 非肿瘤 stroke_mito/day4_cluster.R`
- 上游依赖：`key_train_exprSet.Rdata`、`GSE16561.Rdata`、`GSE58294.Rdata`、`pred_logistic.Rdata`
- 检查日期：2026-05-31
- 检查 Agent：n_medical 质量控制流程

## 通过项

- 脚本覆盖 day4 主流程：IS 样本 mitophagy 基因共识聚类、聚类热图、临床信息合并、诊断概率组间比较、mitophagy 基因表达箱线图、MCPcounter 免疫评分组间比较、炎症通路基因表达组间比较。
- 聚类使用 `ConsensusClusterPlus`，参数在脚本中可见：`maxK=10`、`reps=100`、`pItem=0.8`、`pFeature=1`、`clusterAlg="km"`、`distance="euclidean"`、`seed=123456`。
- 聚类结果写出为 `cluster.txt`，后续热图、临床合并、免疫和炎症分析均围绕该文件展开。
- 热图使用 `pheatmap::pheatmap()` 并设置 `annotation_col`，可以呈现 cluster 与临床/预测概率注释。
- 未将结果写入长期 `wiki/`。

## 问题项

| 问题 | 风险等级 | 证据 | 修正建议 |
|---|---|---|---|
| `key_train_exprSet.Rdata` 上游依赖未校验 | 高 | 多处 `load('key_train_exprSet.Rdata')` 后直接使用 `rt`、`anno` | 运行前检查对象是否存在、`rt` 是否为 gene × sample、`anno$group` 是否存在、`colnames(rt)` 是否与 `rownames(anno)` 一致 |
| 只保留 IS 样本但未记录样本数 | 高 | `rt=rt[,anno$group=='IS']` | 输出 IS 样本数、来源队列构成和样本 ID；确认 `anno$group` 顺序与 `rt` 列顺序一致 |
| REACTOME_MITOPHAGY 基因范围硬编码 | 高 | `gene=gene[3:31,]` | 按 GMT 格式动态提取第 3 列以后全部基因，不要假设 mitophagy 基因数固定为 29 |
| 共识聚类参数缺少敏感性分析 | 中 | `maxK=10`、`reps=100`、`pItem=0.8`、`pFeature=1`、`clusterAlg="km"`、`distance="euclidean"`、`seed=123456` | 记录选择依据；至少比较不同 `reps`、距离、聚类算法或 seed 下结果稳定性 |
| `clusterNum=3` 主观选择 | 高 | `clusterNum=3 #分几类，根据判断标准判断` | 根据 CDF、delta area、ICL、consensus matrix 和组内样本数说明 K=3 依据；不要只手工指定 |
| `setwd('calscore')` 改工作目录有副作用 | 中 | `dir.create('calscore')`、`setwd('calscore/')`、`setwd('..')` | 使用显式输出路径或 `withr::with_dir()`；避免中途报错后工作目录停在 `calscore/` |
| `cluster.txt` 样本顺序需要强校验 | 高 | `write.table(cluster, file="cluster.txt"... )` 后多处 `rt=rt[,rownames(cluster)]`、`mcp=mcp[cluster$Sample,]` | 读取后检查所有样本存在且顺序一致；若有缺失或重复应立即停止 |
| 聚类热图未说明是否只含 IS 样本 | 中 | 聚类前筛 IS，热图部分重新 `load('key_train_exprSet.Rdata')` 后按 `cluster.txt` 取列 | 在图注或报告中标明热图列均为 IS 样本；确认没有 CT 样本混入 |
| GSE16561/GSE58294 临床信息合并可能错配 | 高 | `rownames(pdata1)=paste0('GSE16561_',...)`、`merge(cluster,anno1,all=T)`、`merge(anno,anno2,all=T)` | 合并前确认 `cluster.txt` 样本 ID 前缀与 `pdata` 行名一致；避免 `merge()` 默认按共同列造成意外匹配 |
| 临床变量覆盖不均 | 中 | `anno1` 仅取 `age:ch1`、`gender:ch1`，`anno2` 仅取 `"time after stroke (h):ch1"` | 记录不同队列临床变量缺失模式；组间比较需说明样本量不同和缺失机制 |
| `pred_logistic.Rdata` 对象名 `pred_df` 有隐式依赖 | 高 | `load('pred_logistic.Rdata')` 后直接 `pred_df=pred_df[rownames(anno),,drop=F]` | 检查文件中是否确有 `pred_df`，且含 `pred` 列；核查 `rownames(pred_df)` 与 `anno` 样本一致 |
| `pheatmap` annotation 含连续和分类混合变量 | 中 | `annotation_col = anno`，包括 `Cluster`、`Age`、`Gender`、`Time_after_stroke`、`Probability` | 明确变量类型；对连续变量检查数值转换，对分类变量转 factor，并设置注释颜色 |
| Age/Probability 组间比较未说明检验方法 | 中 | `ggboxplot(... y="Age") + stat_compare_means()`、`Probability` 同理 | 明确默认检验方法或指定 Kruskal-Wallis/Wilcoxon；报告每组样本量和缺失 |
| Gender/Time_after_stroke 组间比较需检查变量类型 | 中 | `ggbarstats(anno,x='Gender',y='Cluster')`、`ggbarstats(anno,x='Time_after_stroke',y='Cluster')` | `Time_after_stroke` 可能为连续小时数，不适合直接作条形分类检验；应先明确变量类型 |
| MCPcounter 输出未先限制 IS 样本 | 高 | `load('key_train_exprSet.Rdata')` 后直接 `mcp=IOBR::deconvo_mcpcounter(eset=rt)`，再 `mcp=mcp[cluster$Sample,]` | 运行 MCPcounter 前或后均需确认只分析 cluster 中的 IS 样本，并检查是否有样本丢失 |
| MCPcounter 列号硬删 | 高 | `mcp=mcp[,-(9:10)]` | 按列名删除 `Endothelial_cells_MCPcounter`、`Fibroblasts_MCPcounter` 等，而不是按位置；记录删除原因 |
| MCPcounter 样本顺序只检查不阻断 | 高 | `identical(mcp$ID,rownames(anno))`、`identical(rownames(mcp),rownames(anno))` 仅打印结果 | 若为 `FALSE` 应停止并重排；注意此处 `anno` 已被重写为临床注释，不再是原始 `anno` |
| BIOCARTA_INFLAM_PATHWAY 基因集读取方式不稳 | 高 | `gene=read.table('BIOCARTA_INFLAM_PATHWAY.v7.5.1.gmt')[3:31]` | 按 GMT 格式完整读取后提取第 3 列以后全部基因；不要按列号硬截 3:31 |
| 炎症基因组间比较未控制多重检验 | 中 | 对多个炎症基因使用 `stat_compare_means(method="wilcox.test")`，未见 FDR 校正 | 输出每个基因的 p 值和 FDR；图中显著性星号应标注是否校正 |
| 未运行验证 | 中 | 当前仅代码阅读，无运行日志、输出尺寸或报错记录 | 在隔离 R 环境分块运行，记录 `sessionInfo()`、输入文件维度、聚类结果、临床合并样本数、图形输出 |

## 重点核查清单

- 上游输入：确认 `key_train_exprSet.Rdata` 中 `rt`、`anno` 对齐，`anno$group` 中 IS/CT 编码准确。
- 聚类输入：记录只保留 IS 后的样本数、mitophagy 基因交集数、表达矩阵是否存在缺失或零方差基因。
- ConsensusClusterPlus：保存并解释 `maxK=10`、`reps=100`、`pItem=0.8`、`pFeature=1`、`km`、`euclidean`、`seed=123456`，补充 K=3 的选择依据。
- `cluster.txt`：读取后检查样本 ID 唯一性、是否全部在表达矩阵和临床表中、排序后是否与热图列顺序一致。
- 临床合并：分别报告 GSE16561 与 GSE58294 可用临床字段、缺失数量、合并后每个 cluster 的样本数。
- `pred_logistic.Rdata`：检查 `pred_df` 对象名、`pred` 列、样本行名和聚类样本是否一致。
- 免疫和炎症分析：MCPcounter 删除列必须按名称和分布依据执行；炎症基因集必须动态读取，组间比较需考虑 FDR。

## 入库结论

- 是否允许进入长期 `wiki/`：暂不允许。
- 当前可作为 `outputs/` 中的 day4 聚类代码 QC 草稿。
- 入库前需要：
  - 实际运行或分块运行 day4 脚本，记录环境、输入输出维度、聚类图和报错。
  - 固化上游依赖文件的对象名和样本顺序检查。
  - 用客观指标说明 `clusterNum=3`，并做聚类稳定性敏感性分析。
  - 修复 `setwd()`、`gene[3:31]`、MCPcounter 列号硬删、临床合并和 `pred_df` 隐式依赖问题。
  - 将聚类、临床差异、免疫差异和炎症差异全部标注为探索性分析，不能写成稳定机制结论。

## 后续建议

- 建议后续生成 day4 代码卡时，把流程拆成“IS 样本聚类”“聚类注释与临床比较”“cluster 免疫差异”“cluster 炎症差异”四段。
- 当前任务要求不修改代码卡文件，因此本次未创建或更新代码卡。
