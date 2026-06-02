# 代码卡片：stroke_mito day4 mitophagy 分型与组间比较

## 基本信息

- 语言：R
- 来源课程/项目：生信作曲家非肿瘤暑期创新发文计划 ultra / stroke_mito
- 原始路径：`/home/tingtinglv/n_medical/raw/作曲家 非肿瘤 stroke_mito/day4_cluster.R`
- 对应上游：`day2_diff.R` 输出的 `key_train_exprSet.Rdata`、`pred_logistic.Rdata`，day1 输出的 `GSE16561.Rdata`、`GSE58294.Rdata`
- 视频时间戳：未补充，需转录 `讲解视频/day4_cluster.mp4`
- 依赖包：`ConsensusClusterPlus`、`pheatmap`、`tidyverse`、`ggpubr`、`ggstatsplot`、`IOBR`
- 可复用等级：中低
- 质量状态：代码阅读草稿，尚未在当前 WSL/R 环境运行验证

## 适用场景

适用于已经完成训练表达矩阵和诊断模型预测概率的缺血性卒中队列，在 IS 样本内部按 mitophagy 相关基因表达做无监督共识聚类，得到分型后比较各 cluster 的临床信息、诊断模型预测概率、mitophagy 基因表达、MCPcounter 免疫细胞得分和炎症通路基因表达。

## 输入要求

- `key_train_exprSet.Rdata`：包含表达矩阵 `rt` 和样本注释 `anno`。
- `REACTOME_MITOPHAGY.v7.5.1.gmt`：mitophagy 基因集。
- `GSE16561.Rdata`、`GSE58294.Rdata`：用于提取年龄、性别和卒中后时间等临床信息。
- `pred_logistic.Rdata`：day2 logistic 模型预测概率，代码期望对象名为 `pred_df`。
- `BIOCARTA_INFLAM_PATHWAY.v7.5.1.gmt`：炎症通路基因集。
- 必需核查：`cluster.txt` 的样本名必须与表达矩阵列名、临床注释行名、预测概率行名完全一致。

## 核心流程

```r
# 1. 只保留 IS 样本和 mitophagy 基因
load('key_train_exprSet.Rdata')
rt = rt[, anno$group == 'IS']
gene = read.table('REACTOME_MITOPHAGY.v7.5.1.gmt')
gene = as.data.frame(t(gene))
gene = gene[3:31, ]
rt = rt[rownames(rt) %in% gene, ]

# 2. ConsensusClusterPlus 聚类
library(ConsensusClusterPlus)
results = ConsensusClusterPlus(
  as.matrix(rt),
  maxK = 10,
  reps = 100,
  pItem = 0.8,
  pFeature = 1,
  title = 'final_cluster',
  clusterAlg = "km",
  distance = "euclidean",
  seed = 123456,
  plot = "pdf"
)
calcICL(results, title = "consensusScore", plot = "pdf")
clusterNum = 3
cluster = results[[clusterNum]][["consensusClass"]]
write.table(cluster, file = "cluster.txt", sep = "\t", quote = F, col.names = F)

# 3. mitophagy 表达热图
cluster = read.table('cluster.txt', row.names = 1)
cluster = cluster[order(cluster$V2), , drop = F]
colnames(cluster) = 'Cluster'
rt = rt[, rownames(cluster)]
pheatmap::pheatmap(rt, scale = 'row', cluster_cols = F, annotation_col = cluster)

# 4. 合并临床信息与预测概率
load('GSE16561.Rdata')
pdata1 = pdata
load('GSE58294.Rdata')
pdata2 = pdata
rownames(pdata1) = paste0('GSE16561_', rownames(pdata1))
rownames(pdata2) = paste0('GSE58294_', rownames(pdata2))
anno1 = pdata1[, c('age:ch1', 'gender:ch1')]
anno2 = pdata2[, c("time after stroke (h):ch1"), drop = F]
anno = merge(cluster, anno1, all = T)
anno = merge(anno, anno2, all = T)
load('pred_logistic.Rdata')
pred_df = pred_df[rownames(anno), , drop = F]
anno$Probability = pred_df$pred

# 5. cluster 之间比较临床、预测概率、基因、免疫和炎症
ggpubr::ggboxplot(anno, x = "Cluster", y = "Age", fill = "Cluster") + stat_compare_means()
ggpubr::ggboxplot(anno, x = "Cluster", y = "Probability", fill = "Cluster") + stat_compare_means()
ggstatsplot::ggbarstats(anno, x = 'Gender', y = 'Cluster')
```

## 代码解释

- 样本限定：聚类前先从 `key_train_exprSet.Rdata` 中只保留 `anno$group == 'IS'` 的卒中样本。
- 基因限定：读取 `REACTOME_MITOPHAGY.v7.5.1.gmt`，使用 mitophagy 基因表达矩阵作为聚类输入。
- 共识聚类：`ConsensusClusterPlus()` 设置 `maxK = 10`、`reps = 100`、`pItem = 0.8`、`pFeature = 1`、`clusterAlg = "km"`、`distance = "euclidean"`、`seed = 123456`。
- 聚类数选择：脚本手工指定 `clusterNum = 3`，从 `results[[3]]$consensusClass` 提取分型并写出 `cluster.txt`。
- 热图展示：按 cluster 排序样本，用 `pheatmap` 展示 mitophagy 基因表达。
- 临床合并：分别从 `GSE16561.Rdata`、`GSE58294.Rdata` 中提取年龄、性别和卒中后时间，并给样本名前加数据集前缀。
- 预测概率：读取 `pred_logistic.Rdata`，将 day2 logistic 模型预测概率并入 cluster 注释表。
- 组间比较：比较 cluster 间年龄、预测概率、性别、卒中后时间、mitophagy 基因表达、MCPcounter 免疫细胞得分和炎症通路基因表达。

## 输出解释

- `final_cluster/`：`ConsensusClusterPlus` 输出目录，含不同 K 的共识矩阵和聚类 PDF。
- `calscore/consensusScore*`：`calcICL()` 生成的一致性评分图。
- `cluster.txt`：样本到 cluster 的分型结果，是后续 day4 分组比较的核心输入。
- 热图：mitophagy 基因表达按 cluster 排序的热图，带 cluster/临床/预测概率注释。
- 临床比较图：Age、Probability 的箱线图，以及 Gender、Time_after_stroke 的类别比较图。
- 基因表达箱线图：mitophagy 基因在不同 cluster 间的表达差异。
- MCPcounter 箱线图：免疫细胞得分在不同 cluster 间的差异。
- 炎症因子箱线图：BIOCARTA 炎症通路基因表达在不同 cluster 间的差异。

## 常见修改

- 聚类前先确认 `rt` 是 gene x sample，且 `anno$group == 'IS'` 与列顺序匹配。
- 不要固定 `gene[3:31,]`，应按 GMT 第 3 列以后动态提取全部基因。
- `clusterNum = 3` 需要根据 CDF 曲线、delta area、consensus matrix 和 ICL 综合判断，不能只手工指定。
- 避免在脚本中 `setwd('calscore/')` 后忘记切回；更稳妥是使用显式输出路径。
- 临床信息列名 `age:ch1`、`gender:ch1`、`time after stroke (h):ch1` 只适用于当前 GEO 元数据，换队列必须重新确认。
- 读取 `pred_logistic.Rdata` 后先 `ls()` 或检查对象名，确认是否真的存在 `pred_df` 和 `pred` 列。
- MCPcounter 结果不要用 `mcp[, -(9:10)]` 按列号删除，应按列名和数据分布判断。
- 类别变量比较前需检查每个 cluster 中是否都有足够样本和类别水平。

## 常见报错

- `there is no package called 'ConsensusClusterPlus'`：未安装共识聚类包，需使用 Bioconductor 安装。
- `subscript out of bounds`：`results[[clusterNum]]` 不存在，或 `clusterNum` 超过 `maxK`。
- `cannot change working directory`：`setwd('calscore/')` 目录不存在或当前工作目录不正确。
- `undefined columns selected`：GEO `pdata` 中没有指定临床列，或 MCPcounter 输出列数不足以删除 `9:10`。
- `object 'pred_df' not found`：`pred_logistic.Rdata` 中对象名与脚本预期不一致。
- `NAs introduced by coercion`：`anno$Age = as.numeric(anno$Age)` 中年龄含非数字字符。
- `all arguments must have the same length`：`ggbarstats()` 的 `Gender`、`Time_after_stroke` 或 `Cluster` 有缺失/长度不一致。
- `incorrect number of dimensions`：`cluster=cluster[order(cluster$V2),,drop=F]` 前读入对象结构与预期不一致。

## 风险检查

- [x] 上游依赖强：依赖 day2 的 `key_train_exprSet.Rdata` 和 `pred_logistic.Rdata`
- [x] 硬编码基因集范围：`gene[3:31,]`
- [x] 聚类数主观指定：`clusterNum = 3`
- [x] 聚类参数固定：`maxK`、`reps`、`pItem`、`pFeature`、`km`、`euclidean`
- [x] 工作目录变更风险：`dir.create('calscore')`、`setwd('calscore/')`、`setwd('..')`
- [x] 临床列硬编码：`age:ch1`、`gender:ch1`、`time after stroke (h):ch1`
- [x] 预测概率对象名风险：脚本假设 `pred_logistic.Rdata` 中有 `pred_df`
- [x] MCPcounter 列号硬删：`mcp[, -(9:10)]`
- [x] 缺失值/样本量检查不足：组间比较前未系统检查每个 cluster 的样本数和 NA
- [x] 医学解释风险：cluster 差异不能直接写成分型导致临床或免疫差异

## 相关双链

- [[day2-diff-ml-code-card]]
- [[ConsensusClusterPlus]]
- [[共识聚类]]
- [[mitophagy 分型]]
- [[pheatmap]]
- [[MCPcounter]]
- [[组间比较]]
- [[线粒体自噬]]
