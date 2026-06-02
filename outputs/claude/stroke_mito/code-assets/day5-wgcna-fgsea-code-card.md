# 代码卡片：stroke_mito day5 WGCNA、FGSEA 与 Proteomaps

## 基本信息

- 语言：R
- 来源课程/项目：生信作曲家非肿瘤暑期创新发文计划 ultra / stroke_mito
- 原始路径：`/home/tingtinglv/n_medical/raw/作曲家 非肿瘤 stroke_mito/day5_WGCNA.R`
- 对应上游：`day2_diff.R` 输出的 `key_train_exprSet.Rdata`，`day4_cluster.R` 输出的 `cluster.txt`
- 视频时间戳：未补充，需转录 `讲解视频/day5_WGCNA_fgsea_prote.mp4`
- 依赖包：`WGCNA`、`fgsea`、`msigdbr`、`limma`、`dplyr`、`pheatmap`、`clusterProfiler`、`org.Hs.eg.db`
- 可复用等级：低
- 质量状态：代码阅读草稿，尚未在当前 WSL/R 环境运行验证

## 适用场景

适用于已经完成 day2 训练表达矩阵和 day4 mitophagy 分型的卒中样本，继续做三类探索性分析：先用 WGCNA 在高变基因中寻找与 cluster 分型相关的共表达模块，再用 limma + fgsea 比较各 cluster 相对 other 的 GO BP 富集方向，最后把 cluster 2/3 上调差异基因转换为 UNIPROT，导出给 Proteomaps 网站做蛋白功能块可视化。

## 输入要求

- `key_train_exprSet.Rdata`：上游 day2 保存的表达矩阵对象，脚本预期至少包含 `rt`；`rt` 应为 gene x sample。
- `cluster.txt`：上游 day4 输出的样本分型，脚本以第一列为样本名、第二列为 cluster 编号读取，并改名为 `Cluster`。
- `cluster.txt` 和 `rt` 的关系：脚本执行 `rt = rt[, rownames(cluster)]`，因此 `cluster.txt` 行名必须全部存在于 `colnames(rt)`。
- R 包与注释库：`msigdbr` 用于 GO BP 基因集，`org.Hs.eg.db` 用于 SYMBOL 到 UNIPROT 转换。
- 必需核查：`cluster.txt` 只应包含 day4 聚类的 IS 样本；如果混入 CT 或样本 ID 前缀不一致，WGCNA 和 cluster 对比都会错配。

## 核心流程

```r
# 1. 读取表达矩阵和 cluster，构造 one-vs-rest trait
load('key_train_exprSet.Rdata')
cluster = read.table('./cluster.txt', row.names = 1)
colnames(cluster) = 'Cluster'
cluster$Cluster = paste0('Cluster', cluster$Cluster)
rt = rt[, rownames(cluster)]
cluster$Cluster1 = ifelse(cluster$Cluster == 'Cluster1', 1, 0)
cluster$Cluster2 = ifelse(cluster$Cluster == 'Cluster2', 1, 0)
cluster$Cluster3 = ifelse(cluster$Cluster == 'Cluster3', 1, 0)
cluster$Cluster = NULL

# 2. WGCNA 输入：top MAD 2000 基因，样本为行、基因为列
library(WGCNA)
WGCNA_matrix = t(rt[order(apply(rt, 1, mad), decreasing = TRUE)[1:2000], ])
datExpr0 = as.data.frame(WGCNA_matrix)
gsg = goodSamplesGenes(datExpr0, verbose = 3)
if (!gsg$allOK) {
  datExpr0 = datExpr0[gsg$goodSamples, gsg$goodGenes]
}

# 3. 样本聚类过滤，脚本使用 cutHeight = 60
sampleTree = hclust(dist(datExpr0), method = "average")
clust = cutreeStatic(sampleTree, cutHeight = 60, minSize = 10)
keepSamples = (clust == 1)
datExpr = datExpr0[keepSamples, ]
cluster = cluster[rownames(datExpr), , drop = FALSE]

# 4. 软阈值和模块识别
enableWGCNAThreads()
powers = c(1:30)
sft = pickSoftThreshold(datExpr, powerVector = powers, verbose = 5, blockSize = 100000)
softPower = sft$powerEstimate
net = blockwiseModules(
  datExpr,
  power = softPower,
  TOMType = "unsigned",
  minModuleSize = 30,
  reassignThreshold = 0,
  mergeCutHeight = 0.25,
  numericLabels = TRUE,
  pamRespectsDendro = FALSE,
  saveTOMs = TRUE,
  saveTOMFileBase = "PRTOM",
  verbose = 3
)

# 5. 模块与 cluster trait 相关，导出 turquoise 模块基因
moduleColors = labels2colors(net$colors)
MEs0 = moduleEigengenes(datExpr, moduleColors)$eigengenes
MEs = orderMEs(MEs0)
moduleTraitCor = cor(MEs, cluster, use = "p")
moduleTraitPvalue = corPvalueStudent(moduleTraitCor, nrow(datExpr))
modProbes_POS = names(datExpr)[moduleColors %in% "turquoise"]
write.table(modProbes_POS, file = 'turquoise.txt', row.names = FALSE, col.names = FALSE, quote = FALSE)

# 6. fgsea：msigdbr GO BP + cluster1/2/3 vs other limma
library(fgsea)
library(msigdbr)
m_df = msigdbr(species = "Homo sapiens", category = "C5", subcategory = 'BP')
BP = m_df %>% split(x = .$gene_symbol, f = .$gs_name)

preranked_BP <- function(x) {
  ranks = x %>% na.omit() %>% mutate(ranking = logFC)
  ranks = ranks$ranking
  names(ranks) = rownames(x)
  set.seed(123456)
  BP_x = fgsea(pathways = BP, stats = ranks, minSize = 10, maxSize = 500, nperm = 1000)
  BP_x$pathway = gsub("GOBP_", "", BP_x$pathway)
  BP_x$pathway = gsub("_", " ", BP_x$pathway)
  BP_x
}
```

## 代码解释

- 上游对齐：脚本先读取 `key_train_exprSet.Rdata` 和 `cluster.txt`，再用 `cluster.txt` 行名重排表达矩阵列。
- cluster trait：原始 `Cluster1/2/3` 被编码为 0/1 三列，供 WGCNA 模块特征向量做相关。
- WGCNA 基因选择：按每个基因的 MAD 从高到低排序，固定取 top MAD 2000 个基因；注释写到“可换 5000”。
- 缺失值检查：`goodSamplesGenes(datExpr0, verbose = 3)` 用于识别缺失过多或质量不佳的样本/基因；若 `allOK` 为 `FALSE`，脚本会删除问题样本或基因。
- 样本离群过滤：`hclust(dist(datExpr0), method = "average")` 后用 `cutreeStatic(cutHeight = 60, minSize = 10)` 保留 `clust == 1` 的样本，并同步过滤 `cluster`。
- 软阈值：`pickSoftThreshold()` 在 `powers = 1:30` 中估计 `softPower = sft$powerEstimate`；脚本注释说明如不合适可手动指定，例如 `softPower = 6`。
- 模块识别：`blockwiseModules()` 使用 unsigned TOM、`minModuleSize = 30`、`mergeCutHeight = 0.25`、`numericLabels = TRUE`、`pamRespectsDendro = FALSE`，并保存 TOM 到 `PRTOM-block.*.RData`。
- module-trait 关系：用 `moduleEigengenes()` 重新计算 MEs，再对 `Cluster1/2/3` 做 Pearson 相关并用 `corPvalueStudent()` 计算 p 值。
- turquoise 模块：脚本手工选择 `module = c('turquoise')`，从 `moduleColors` 中提取对应基因并写出 `turquoise.txt`。
- FGSEA 基因集：通过 `msigdbr(species = "Homo sapiens", category = "C5", subcategory = "BP")` 获取 GO Biological Process，并转换为 `fgsea` 所需的 list。
- cluster 差异：分别构造 `Cluster1 vs other`、`Cluster2 vs other`、`Cluster3 vs other` 的 `group_list`，用 `limma::lmFit()` 和 `eBayes()` 输出 `c1_allDiff`、`c2_allDiff`、`c3_allDiff`。
- FGSEA 排名：`preranked_BP()` 直接用 `logFC` 作为排序统计量，设置 `minSize = 10`、`maxSize = 500`、`nperm = 1000`，再筛选 `abs(NES) > 1 & pval < 0.01`。
- 通路热图：脚本从每个显著 BP 结果中随机 `sample(..., 20)` 条通路，合并 `NES` 并用 `pheatmap()` 画 cluster1/2/3 的 NES 热图。
- Proteomaps：读取 `alldiff_cluster.Rdata`，分别取 cluster2 和 cluster3 中 `logFC > 0.5 & adj.P.Val < 0.05` 的上调基因，使用 `clusterProfiler::bitr()` 从 SYMBOL 转 UNIPROT，导出 `prote_c2.tsv` 和 `prote_c3.tsv`，供 `https://www.proteomaps.net/` 上传。

## 输出解释

- `PRTOM-block.1.RData` 等：`blockwiseModules(saveTOMs = TRUE, saveTOMFileBase = "PRTOM")` 生成的 TOM 中间文件。
- WGCNA 图形：样本聚类树、软阈值 scale-free/mean connectivity 图、模块树和 module-trait heatmap；脚本没有统一文件名保存，多数依赖当前图形设备。
- `turquoise.txt`：turquoise 模块的基因/探针名，一列无表头。
- `c1_allDiff`、`c2_allDiff`、`c3_allDiff`：三组 cluster vs other 的 limma 全量差异结果，最终保存到 `alldiff_cluster.Rdata`。
- `sig_BP_c1`、`sig_BP_c2`、`sig_BP_c3`：FGSEA 显著 GO BP 结果，筛选条件为 `abs(NES) > 1 & pval < 0.01`；脚本未单独写出文件。
- GO BP NES 热图：随机抽样 20 条通路/cluster 后合并得到的 `merged3` 热图，随机性会影响每次图中出现的通路。
- `prote_c2.tsv`：cluster2 上调差异基因转换为 UNIPROT 后的 Proteomaps 输入表，无表头，通常为 `UNIPROT` 与 `logFC` 两列。
- `prote_c3.tsv`：cluster3 上调差异基因转换为 UNIPROT 后的 Proteomaps 输入表，无表头。

## 常见修改

- top MAD 基因数量应作为参数记录，不能只固定 `1:2000`；如果改成 5000，需要同步记录模块数量和运行时间变化。
- `cutHeight = 60` 应根据样本聚类树确认，不适合跨队列直接复用。
- `softPower = sft$powerEstimate` 可能为 `NA`；正式脚本应在 `NA` 或拟合不足时提供可追踪的手工选择依据。
- `TOMType = "unsigned"` 会忽略正负相关方向；如果研究问题关注同向共表达，可比较 signed/unsigned。
- `turquoise` 是颜色名而不是稳定生物模块名；换参数、样本或基因数量后同一颜色不一定代表同一模块。
- `fgsea(..., nperm = 1000)` 属旧式参数，较新 fgsea 推荐使用 `fgseaMultilevel()` 或检查当前包版本文档。
- `sample(1:nrow(sig_BP_cX), 20)` 在显著通路少于 20 条时会报错；随机抽样也不适合正式图表，应改成按 `NES` 或 `pval/padj` 排序选 top 通路。
- GO BP 显著筛选使用 `pval < 0.01`，没有用 `padj`，正式结果应优先报告 FDR。
- `clusterProfiler::bitr()` 的 SYMBOL 到 UNIPROT 映射会有一对多和缺失映射，应记录丢失比例和去重规则。
- Proteomaps 输入文件无表头，上传前需确认网站当前要求的 ID 类型、物种和数值列格式。

## 常见报错

- `object 'rt' not found`：`key_train_exprSet.Rdata` 未载入预期对象，或对象名不是 `rt`。
- `undefined columns selected`：`cluster.txt` 行名不在 `colnames(rt)` 中，导致 `rt[, rownames(cluster)]` 失败。
- `goodSamplesGenes` 报错或返回大量 `FALSE`：表达矩阵有 NA、非数值列、零方差基因或样本质量问题。
- `cutreeStatic` 找不到函数：未正确加载 `WGCNA`，或包版本异常。
- `softPower` 为 `NA`：`pickSoftThreshold()` 没有在 1:30 中找到合适阈值，后续 `adjacency()` 和 `blockwiseModules()` 会失败。
- `cannot allocate vector`：WGCNA/TOM 计算内存不足，需减少基因数量或关闭/分块保存 TOM。
- `could not find function "%>%"` 或 `mutate`：使用 `msigdbr`/`fgsea` 前未加载 `dplyr` 或 `tidyverse`。
- `sample.int` 报错：某个 `sig_BP_cX` 的行数小于 20，不能无放回抽样 20 条。
- `there is no package called 'org.Hs.eg.db'`：未安装 Bioconductor 注释库。
- `bitr` 返回空表：基因名不是 HGNC SYMBOL、物种不匹配，或输入行名不是基因符号。

## 风险检查

- [x] 上游依赖强：依赖 `key_train_exprSet.Rdata` 和 `cluster.txt`
- [x] 样本顺序风险：表达矩阵列与 `cluster.txt` 行名必须完全一致
- [x] WGCNA top MAD 数量硬编码：固定 top 2000
- [x] 离群过滤阈值硬编码：`cutHeight = 60`
- [x] 软阈值选择缺少兜底记录：`softPower = sft$powerEstimate`
- [x] 模块参数固定：`TOMType = "unsigned"`、`minModuleSize = 30`、`mergeCutHeight = 0.25`
- [x] turquoise 模块手工指定：未说明选择依据和与 cluster 的对应关系
- [x] FGSEA 排名和显著性阈值简化：只用 `logFC` 排名、`pval < 0.01`
- [x] 通路热图随机抽样：`sample(..., 20)` 影响可复现和解释
- [x] Proteomaps 映射丢失风险：SYMBOL 到 UNIPROT 映射未报告未映射基因
- [x] 图形和中间结果保存不完整：多张图未指定输出文件名
- [x] 未运行验证：当前仅基于代码阅读生成
- [x] 不可入 wiki：尚不能进入长期 `wiki/`

## 相关双链

- [[day2-diff-ml-code-card]]
- [[day4-cluster-code-card]]
- [[WGCNA]]
- [[模块特征基因]]
- [[module-trait correlation]]
- [[fgsea]]
- [[msigdbr]]
- [[GO Biological Process]]
- [[limma 差异分析]]
- [[Proteomaps]]
- [[线粒体自噬]]
