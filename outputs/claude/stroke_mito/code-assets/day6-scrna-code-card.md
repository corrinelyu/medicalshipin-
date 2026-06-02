# 代码卡片：stroke_mito day6 scRNA 单细胞分析

## 基本信息

- 语言：R
- 来源课程/项目：生信作曲家非肿瘤暑期创新发文计划 ultra / stroke_mito
- 原始路径：`/home/tingtinglv/n_medical/raw/作曲家 非肿瘤 stroke_mito/day6_scRNA.R`
- 数据目录：`/home/tingtinglv/n_medical/raw/作曲家 非肿瘤 stroke_mito/scRNA/`
- 对应上游：本节主要依赖 `scRNA/` 下 10X 目录、`REACTOME_MITOPHAGY.v7.5.1.gmt` 和脚本中间产物 `scRNA_anno.RDS`
- 视频时间戳：未补充，需转录 `讲解视频/day6_scRNA.mp4`
- 依赖包：`Seurat`、`SingleR`、`celldex`/SingleR 参考数据、`RColorBrewer`、`viridis`、`wesanderson`、`Hmisc`、`ggplot2`、`monocle`、`tidyverse`、`patchwork`、`CellChat`
- 可复用等级：低
- 质量状态：代码阅读草稿，尚未在当前 WSL/R 环境运行验证

## 适用场景

适用于课程配套的鼠 MCAO/sham 10X 单细胞数据，演示从 Seurat 读取 10X 矩阵、创建对象、基础质控、标准化、PCA/UMAP/聚类、SingleR 细胞类型注释、mitophagy module score、细胞亚群拟时序和 CellChat 细胞通讯分析的完整学习流程。脚本更偏教学演示，不适合直接作为可复现生产流程。

## 输入要求

- `scRNA/sham1/`：10X 输入目录，包含 `barcodes.tsv.gz`、`features.tsv.gz`、`matrix.mtx.gz`。
- `scRNA/MCAO1/`：10X 输入目录，包含 `barcodes.tsv.gz`、`features.tsv.gz`、`matrix.mtx.gz`。
- 可选 10X 目录：`sham2/`、`sham3/`、`MCAO2/`、`MCAO3/` 已存在，但脚本默认只读 `sham1` 和 `MCAO1`；部分目录使用 `genes.tsv.gz` 而非 `features.tsv.gz`。
- `REACTOME_MITOPHAGY.v7.5.1.gmt`：脚本在 `scRNA/` 工作目录下用 `../REACTOME_MITOPHAGY.v7.5.1.gmt` 读取。
- `scRNA_anno.RDS`：SingleR 注释后保存的 Seurat 对象；后续 module score、拟时序和 CellChat 均依赖它。
- `scRNA/pseudotime/scRNA_endo.RDS`：Endothelial cells 子集对象，拟时序第二段从该文件继续。
- `CellChat` 数据库：脚本使用 `CellChatDB.mouse`，并筛选 `Secreted Signaling`。
- `SCENIC/`、`TF_gene.Rdata`、通讯 PDF、拟时序 PDF 等已有文件未被 `day6_scRNA.R` 主流程直接读取，可作为课程材料或外部结果参考。

## 核心流程

```r
# 1. 读取 10X 并合并 sham1 / MCAO1
setwd('./scRNA/')
library(Seurat)
sham1 = Read10X(data.dir = './sham1')
MCAO1 = Read10X(data.dir = './MCAO1/')
sham1 = CreateSeuratObject(sham1, project = 'sham1')
MCAO1 = CreateSeuratObject(MCAO1, project = 'MCAO1')
scRNA = merge(sham1, MCAO1)

# 2. 质控、标准化、降维聚类
scRNA$tissue_type = stringr::str_remove(scRNA$orig.ident, pattern = '[0-9]')
scRNA$tissue_type = factor(scRNA$tissue_type, levels = c('sham', 'MCAO'))
scRNA[["percent.mt"]] <- PercentageFeatureSet(scRNA, pattern = "^mt.")
scRNA <- subset(scRNA, subset = nFeature_RNA > 200 & nFeature_RNA < 2500)
scRNA <- NormalizeData(scRNA, normalization.method = "LogNormalize", scale.factor = 10000)
scRNA <- FindVariableFeatures(scRNA, selection.method = "vst", nfeatures = 2000)
scRNA <- ScaleData(scRNA, features = VariableFeatures(scRNA))
scRNA <- RunPCA(scRNA, features = VariableFeatures(scRNA))
scRNA <- FindNeighbors(scRNA, dims = 1:5)
scRNA <- FindClusters(scRNA)
scRNA <- RunUMAP(scRNA, dims = 1:5)
save(scRNA, file = 'scRNA.Rdata')

# 3. SingleR 细胞类型注释
library(SingleR)
refdata <- SingleR::MouseRNAseqData()
testdata <- GetAssayData(scRNA, slot = "data")
clusters <- scRNA@meta.data$seurat_clusters
cellpred <- SingleR(
  test = testdata,
  ref = refdata,
  labels = refdata$label.main,
  method = "cluster",
  clusters = clusters,
  assay.type.test = "logcounts",
  assay.type.ref = "logcounts"
)
celltype = data.frame(ClusterID = rownames(cellpred), celltype = cellpred$labels)
scRNA@meta.data$celltype = "NA"
for (i in 1:nrow(celltype)) {
  scRNA@meta.data[scRNA@meta.data$seurat_clusters == celltype$ClusterID[i], 'celltype'] <- celltype$celltype[i]
}
Idents(scRNA) = scRNA$celltype
saveRDS(scRNA, file = 'scRNA_anno.RDS')

# 4. mitophagy module score 与组间比较
gene = read.table('../REACTOME_MITOPHAGY.v7.5.1.gmt')
gene = as.data.frame(t(gene))
gene = gene[3:31, ]
library(Hmisc)
gene = capitalize(tolower(gene))
Mitoscore = list(gene)
names(Mitoscore) = 'Mitoscore'
scRNA <- AddModuleScore(object = scRNA, features = Mitoscore, name = 'Mitoscore')
wilcox.test(epi_sham$Mitoscore1, epi_MCAO$Mitoscore1, alternative = "two.sided")
wilcox.test(endo_sham$Mitoscore1, endo_MCAO$Mitoscore1, alternative = "two.sided")

# 5. Endothelial cells 子集拟时序
scRNAsub <- subset(scRNA, celltype %in% c('Endothelial cells'))
set.seed(123456)
a = sample(1:ncol(scRNAsub), 2000, replace = F)
scRNAsub = scRNAsub[, a]
scRNAsub <- FindVariableFeatures(scRNAsub, selection.method = "vst", nfeatures = 2000)
scRNAsub <- ScaleData(scRNAsub, features = VariableFeatures(scRNAsub))
scRNAsub <- RunPCA(scRNAsub, features = VariableFeatures(scRNAsub))
scRNAsub <- FindNeighbors(scRNAsub, dims = 1:5)
scRNAsub <- FindClusters(scRNAsub)
scRNAsub <- RunUMAP(scRNAsub, dims = 1:5)
saveRDS(scRNAsub, file = './pseudotime/scRNA_endo.RDS')

# 6. CellChat 通讯分析
scRNAendo = subset(scRNA, celltype %in% 'Endothelial cells')
scRNAendo$Mitogroup = 'Mitophagy_median'
scRNAendo$Mitogroup[scRNAendo$Mitoscore1 > 0.3295] = 'Mitophagy_high'
scRNAendo$Mitogroup[scRNAendo$Mitoscore1 < 0.1641] = 'Mitophagy_low'
scRNAother = subset(scRNA, celltype != 'Endothelial cells')
scRNA_chat = merge(scRNAendo, c(scRNAother))
scRNA_chat$Mitocell = paste0(scRNA_chat$Mitogroup, scRNA_chat$celltype)
scRNA_chat <- subset(scRNA_chat, orig.ident == 'MCAO1')
cellchat <- createCellChat(
  object = as.matrix(scRNA_chat@assays$RNA@data),
  meta = scRNA_chat@meta.data,
  group.by = "Mitocell"
)
cellchat@DB <- subsetDB(CellChatDB.mouse, search = "Secreted Signaling")
cellchat <- subsetData(cellchat)
cellchat <- identifyOverExpressedGenes(cellchat)
cellchat <- identifyOverExpressedInteractions(cellchat)
cellchat <- projectData(cellchat, PPI.human)
cellchat <- computeCommunProb(cellchat)
cellchat <- filterCommunication(cellchat, min.cells = 10)
cellchat <- computeCommunProbPathway(cellchat)
df.net <- subsetCommunication(cellchat)
write.csv(df.net, file = 'cellchat.csv', quote = F)
```

## 代码解释

- 工作目录：脚本开头 `setwd('./scRNA/')`，所有相对路径都以 `raw/作曲家 非肿瘤 stroke_mito/scRNA/` 为当前目录。
- 数据读取：默认只读取 `sham1` 与 `MCAO1` 两个 10X 目录；`sham2`、`MCAO2` 的读取与多样本 merge 代码被注释。
- 分组变量：`tissue_type` 通过从 `orig.ident` 删除数字得到，预期 `sham1` 变为 `sham`、`MCAO1` 变为 `MCAO`。
- 线粒体比例：鼠数据使用 `PercentageFeatureSet(..., pattern = "^mt.")`；脚本注释提醒人数据应使用 `^MT-`。
- 质控阈值：只按 `nFeature_RNA > 200 & nFeature_RNA < 2500` 过滤，未按 `percent.mt` 或 `nCount_RNA` 过滤。
- 降维聚类：LogNormalize、2000 个高变基因、PCA、前 5 个 PC 建邻接图、默认 `FindClusters()` resolution、UMAP 前 5 个 PC。
- marker 展示：脚本用 `Map1lc3a`、`Tomm40`、`Mitoscore1` 做 FeaturePlot/VlnPlot 示例。
- 细胞注释：SingleR 用 `MouseRNAseqData()` 作为参考，并以 cluster 级别预测 `label.main`；随后把 cluster 注释回每个细胞。
- module score：读取 REACTOME_MITOPHAGY GMT 的第 3 到 31 项，并用 `tolower()` + `Hmisc::capitalize()` 转成首字母大写的鼠基因符号。
- 显著性比较：对 Epithelial cells 和 Endothelial cells 分别比较 sham vs MCAO 的 `Mitoscore1`，使用 Wilcoxon 双侧检验。
- 拟时序：只取 Endothelial cells，随机抽 2000 个细胞，重新做 Seurat 降维聚类，再转换为 Monocle `CellDataSet`，用 DDRTree/orderCells 生成轨迹。
- 通讯分析：只在 MCAO1 细胞中做 CellChat；内皮细胞按 `Mitoscore1` 手工阈值分为 high/median/low，其他细胞不分 score，拼接为 `Mitocell` 分组。

## 输出解释

- `scRNA.Rdata`：质控、标准化、PCA/UMAP/聚类后的 Seurat 对象。
- `scRNA_anno.RDS`：带 SingleR cluster 注释 `celltype` 的 Seurat 对象，是后续 module score、拟时序和 CellChat 的主要输入。
- 质控图：`VlnPlot(nFeature_RNA, nCount_RNA, percent.mt)`、`RidgePlot(nFeature_RNA)`、`FeatureScatter(nCount_RNA, nFeature_RNA)`；脚本未显式保存。
- 降维图：PCA、UMAP 按 `orig.ident`、`seurat_clusters`、`tissue_type`、`celltype` 展示；脚本未显式保存。
- module score 图：`Mitoscore1` 的小提琴图和 FeaturePlot；脚本未显式保存。
- Wilcoxon 结果：Epithelial cells 与 Endothelial cells 中 sham/MCAO 的 `Mitoscore1` 比较；脚本仅在控制台输出。
- `pseudotime/scRNA_endo.RDS`：内皮细胞子集对象，已随机抽样并重新降维聚类。
- Monocle 轨迹图：按 `State`、`Pseudotime`、`tissue_type`、`seurat_clusters` 着色的轨迹图；脚本未显式保存。
- `cellchat.csv`：CellChat 推断的 ligand-receptor 层面通讯表。
- CellChat 图：circle plot、bubble plot、GAS/PTN 通路聚合图、signaling role network/heatmap/scatter；脚本未显式保存为文件。

## 常见修改

- 使用多样本时，把 `sham2`、`sham3`、`MCAO2`、`MCAO3` 纳入读取和 merge，并统一处理 `features.tsv.gz` 与 `genes.tsv.gz` 文件名差异。
- 不建议使用 `setwd()`；复用时应把 `scRNA_dir`、`gmt_path`、`out_dir` 设为显式参数。
- `percent.mt` 的基因模式必须按物种确认：鼠常见为 `^mt-` 或当前脚本的 `^mt.`，人通常为 `^MT-`。
- 质控阈值 `200 < nFeature_RNA < 2500` 需要结合样本分布、`nCount_RNA`、`percent.mt` 和双细胞检测结果调整。
- `FindNeighbors(dims = 1:5)` 和 `RunUMAP(dims = 1:5)` 需根据 ElbowPlot、批次混合和 marker 表现调整。
- `FindClusters()` 默认 resolution 未显式设置，正式分析应记录 resolution 并做敏感性比较。
- SingleR 注释需要人工 marker 复核；不应只凭 `MouseRNAseqData()` cluster 标签作为最终细胞类型结论。
- `gene[3:31,]` 应改成动态读取 GMT 第 3 列之后全部基因，并核查与 Seurat 行名的交集。
- `sample(1:ncol(scRNAsub), 2000)` 在内皮细胞少于 2000 时会报错，应使用 `min(2000, ncol(scRNAsub))`。
- CellChat 分组阈值 `0.3295`、`0.1641` 应由分位数或预设规则计算并记录，不能只写死。
- CellChat 为鼠数据时应核查 `projectData(cellchat, PPI.human)` 是否应替换为鼠 PPI 或跳过该步骤。
- 所有图形和统计结果若要入报告，应显式 `ggsave()`/`pdf()` 保存并记录输入细胞数。

## 常见报错

- `cannot change working directory`：脚本从非项目根目录运行，`setwd('./scRNA/')` 找不到目录。
- `Directory provided does not exist`：`Read10X(data.dir = './sham1')` 或 `./MCAO1/` 路径不存在。
- `Feature names cannot have underscores` 或 10X 读取异常：不同样本使用 `genes.tsv.gz`/`features.tsv.gz`，文件格式需统一确认。
- `there is no package called 'Seurat'`、`SingleR`、`monocle`、`CellChat`：依赖包未安装；CellChat 可能需要本地 `CellChat-master.zip` 或 GitHub 安装。
- `could not find function "MouseRNAseqData"`：未安装或未加载提供参考数据的包；新版本通常需 `celldex::MouseRNAseqData()`。
- `object 'epi_sham' not found`：显著性段落前没有成功创建 `epi`、`epi_sham`、`epi_MCAO`。
- `cannot take a sample larger than the population`：Endothelial cells 数量小于 2000，但 `sample(..., replace = F)` 固定抽 2000 个。
- `subscript out of bounds`：`mycds['Rps27a',]` 中目标基因不在 Monocle 对象行名。
- `No significant signaling interactions are inferred`：CellChat 分组细胞数不足、表达矩阵或数据库选择不匹配。
- `Please check the input data`：`createCellChat()` 输入矩阵列名与 `meta` 行名不一致；脚本中只打印 `identical()`，未阻断。

## 风险检查

- [x] 路径写死：`setwd('./scRNA/')`、`../REACTOME_MITOPHAGY.v7.5.1.gmt`、`./pseudotime/scRNA_endo.RDS`
- [x] 样本选择写死：默认只分析 `sham1` 和 `MCAO1`，后续 CellChat 又只保留 `orig.ident == 'MCAO1'`
- [x] 质控阈值写死：`nFeature_RNA > 200 & nFeature_RNA < 2500`
- [x] 线粒体模式依赖物种：鼠/人基因名前缀不同
- [x] 降维参数写死：`nfeatures = 2000`、`dims = 1:5`、默认 clustering resolution
- [x] 细胞注释依赖参考库：SingleR 结果未做 marker 人工复核
- [x] 基因集范围硬编码：`gene[3:31,]`
- [x] 物种转换粗糙：`tolower()` + `capitalize()` 不能保证所有人/鼠同源基因转换正确
- [x] 统计比较未做多重校正：多个 cell type/gene/score 图未系统输出 FDR
- [x] 随机抽样固定 2000：可能超出细胞数，且只对拟时序设置 `set.seed(123456)`
- [x] CellChat 阈值硬编码：`0.3295`、`0.1641`
- [x] CellChat PPI 物种风险：鼠数据库搭配 `PPI.human`
- [x] 图形多数未保存：大量绘图只在交互设备显示
- [x] 未运行验证：当前仅基于代码和目录静态阅读
- [x] 医学解释风险：module score、拟时序和通讯结果只能作为探索性代码学习材料，不能写成卒中机制或临床结论

## 相关双链

- [[Seurat]]
- [[Read10X]]
- [[单细胞质控]]
- [[UMAP]]
- [[SingleR]]
- [[AddModuleScore]]
- [[线粒体自噬]]
- [[Monocle]]
- [[拟时序分析]]
- [[CellChat]]
- [[细胞通讯]]
