# 质量控制报告：stroke_mito day6 scRNA 代码资产

## 对象

- 代码文件：`/home/tingtinglv/n_medical/raw/作曲家 非肿瘤 stroke_mito/day6_scRNA.R`
- 数据目录：`/home/tingtinglv/n_medical/raw/作曲家 非肿瘤 stroke_mito/scRNA/`
- 重点输入：`sham1/`、`MCAO1/`、`REACTOME_MITOPHAGY.v7.5.1.gmt`、`scRNA_anno.RDS`、`pseudotime/scRNA_endo.RDS`
- 检查日期：2026-05-31
- 检查 Agent：n_medical 质量控制流程

## 通过项

- 脚本覆盖 day6 单细胞学习主流程：10X 数据读取、Seurat 对象创建与合并、基础 QC、标准化、高变基因、PCA、邻接图、聚类、UMAP、SingleR 注释、mitophagy module score、细胞亚群拟时序和 CellChat 通讯分析。
- 原始 `scRNA/` 目录包含课程所需的 10X 样本目录、`scRNA_anno.RDS`、`pseudotime/scRNA_endo.RDS`、`cellchat.csv`、SCENIC 结果目录和多个通讯/拟时序 PDF，说明部分中间产物已在原始材料中存在。
- 脚本对物种基因名前缀有显式提醒：人线粒体基因用 `^MT-`，鼠数据在脚本中用 `^mt.`。
- 拟时序抽样前设置 `set.seed(123456)`，有基本随机性控制。
- CellChat 结果表通过 `write.csv(df.net, file = 'cellchat.csv', quote = F)` 保存到 `scRNA/cellchat.csv`。
- 未将结果写入长期 `wiki/`。

## 问题项

| 问题 | 风险等级 | 证据 | 修正建议 |
|---|---|---|---|
| 工作目录硬编码 | 高 | `setwd('./scRNA/')` | 改为显式 `scRNA_dir` 和输出路径；运行前检查当前目录必须是 `raw/作曲家 非肿瘤 stroke_mito/` |
| 默认只读取两个样本 | 高 | 只执行 `Read10X('./sham1')` 和 `Read10X('./MCAO1/')`；`sham2`、`MCAO2` 和多样本 merge 被注释 | 明确本课程卡片仅覆盖 sham1/MCAO1；正式分析应纳入全部可用样本或说明排除原因 |
| 10X 文件名不完全一致 | 中 | `sham1`、`MCAO1` 有 `features.tsv.gz`；`sham2/3`、`MCAO2/3` 多为 `genes.tsv.gz` | 批量读取前先标准化文件名或确认当前 Seurat 版本能兼容 `genes.tsv.gz` |
| 未记录原始细胞数和过滤后细胞数 | 高 | 只调用 `length(scRNA@active.ident)`，未保存或标注每样本细胞数 | 输出每个样本的原始细胞数、过滤后细胞数、基因数和线粒体比例分布 |
| QC 阈值过少且硬编码 | 高 | `subset = nFeature_RNA > 200 & nFeature_RNA < 2500` | 结合 `nCount_RNA`、`percent.mt`、双细胞检测和每样本分布确定阈值；记录阈值依据 |
| `percent.mt` 阈值未实际用于过滤 | 中 | 计算 `percent.mt` 后仅绘图，过滤条件未包含它 | 若作为 QC 指标，应明确是否过滤；不滤也要说明理由 |
| 降维参数固定且缺少验证 | 中 | `nfeatures=2000`、`dims=1:5`、默认 `FindClusters()` resolution | 记录 ElbowPlot 或 JackStraw/方差解释；显式设置 resolution 并做敏感性比较 |
| 未处理批次效应/样本效应 | 高 | `merge(sham1, MCAO1)` 后直接标准 Seurat 流程，无 integration/batch covariate | 多样本正式分析应评估样本来源、批次和条件混杂；必要时使用 Seurat integration 或其他整合方法 |
| SingleR 参考数据调用可能不兼容新版包 | 中 | `refdata <- SingleR::MouseRNAseqData()` | 新版常见写法为 `celldex::MouseRNAseqData()`；记录包版本并在运行前测试 |
| 细胞类型注释未做 marker 复核 | 高 | 使用 SingleR cluster 级标签后直接写入 `celltype` | 对每个 cluster 补 marker 基因检查、DotPlot/FeaturePlot、注释置信度和不确定 cluster 标记 |
| 基因集读取范围硬编码 | 高 | `gene=gene[3:31,]` | 按 GMT 格式读取第三列之后全部基因，并记录与 Seurat 行名交集 |
| 人鼠基因转换方式不可靠 | 高 | `gene=tolower(gene); gene=capitalize(gene)` | 使用正统同源基因映射或直接使用鼠版基因集；不要用首字母大写替代物种转换 |
| `Mitoscore` 输入结构需确认 | 中 | `Mitoscore=list(gene)`，其中 `gene` 是 data.frame/矩阵式对象 | 转成字符向量并去重：`Mitoscore <- list(Mitoscore = unique(as.character(gene[,1])))` |
| 显著性比较对象缺少样本量检查 | 高 | Epithelial/Endothelial cells 子集后直接 `wilcox.test()` | 先输出每组细胞数、样本来源和是否存在伪重复；单细胞层面检验不能替代样本层面统计 |
| 多重检验与伪重复风险 | 高 | 多 cell type/module score 比较仅用 Wilcoxon 控制台 p 值 | 使用样本级汇总或混合模型，并对多重比较做 FDR；课程材料中标注探索性 |
| 拟时序固定抽 2000 个细胞可能报错 | 中 | `sample(1:ncol(scRNAsub),2000,replace = F)` | 改为 `sample(seq_len(ncol(scRNAsub)), min(2000, ncol(scRNAsub)))` 并记录抽样细胞数 |
| Monocle 版本依赖旧 API | 中 | `newCellDataSet()`、`negbinomial.size()`、`reduceDimension(..., method='DDRTree')` | 记录 Monocle 2 版本；若使用 Monocle 3 需重写流程 |
| 拟时序 ordering genes 缺少生物学/统计说明 | 中 | `mean_expression >= 0.1 & dispersion_empirical >= 1 * dispersion_fit` | 记录选择规则和基因数；避免把轨迹方向解释为真实时间或病程进展 |
| CellChat 分组阈值硬编码 | 高 | `Mitoscore1 > 0.3295` 为 high，`< 0.1641` 为 low | 用分位数或预注册阈值生成，并输出 high/median/low 每组细胞数 |
| CellChat 只分析 MCAO1 | 高 | `scRNA_chat <- subset(scRNA_chat, orig.ident=='MCAO1')` | 明确通讯结果仅来自单个 MCAO 样本；不能推广到 MCAO 组或疾病机制 |
| CellChat 分组名拼接可能产生空前缀 | 中 | 非内皮细胞 `Mitogroup` 为空，`Mitocell=paste0(Mitogroup,celltype)` | 显式设置其他细胞前缀或保持 `celltype`，并检查 `table(scRNA_chat$Mitocell)` |
| CellChat PPI 物种不匹配风险 | 高 | 鼠数据库 `CellChatDB.mouse`，但 `projectData(cellchat, PPI.human)` | 核查 CellChat 当前版本是否提供鼠 PPI；否则说明投射步骤物种风险或跳过 |
| CellChat 输入对齐只打印不阻断 | 中 | `identical(colnames(data_input), rownames(meta))` 后未 `stop()` | 若为 `FALSE` 应停止或重排 `data_input` 列顺序 |
| 图形大多未保存 | 中 | 大量 `VlnPlot`、`DimPlot`、`FeaturePlot`、CellChat 可视化只显示 | 用 `ggsave()` 或 `pdf()` 显式保存，并在代码卡中记录文件名 |
| 依赖包安装成本高且版本敏感 | 中 | `Seurat`、`SingleR`、`monocle`、`CellChat`、`Hmisc` 等 | 建立 R 版本、包版本和本地 zip 安装 SOP；记录 `sessionInfo()` |
| 未运行验证 | 中 | 当前仅静态读取脚本和目录，无 R 运行日志 | 分块运行并记录每段输入输出维度、对象结构、图形文件和错误 |

## 重点核查清单

- 10X 输入：确认 `sham1`、`MCAO1` 的 matrix/barcode/feature 文件完整；若扩展到 6 个样本，先统一 `features.tsv.gz` 与 `genes.tsv.gz`。
- Seurat 对象：记录 `CreateSeuratObject` 后每样本细胞数、基因数、`orig.ident` 和合并后对象维度。
- QC：保存 `nFeature_RNA`、`nCount_RNA`、`percent.mt` 的过滤前后分布；正式报告不能只给过滤阈值。
- 降维聚类：记录高变基因数、PC 选择依据、resolution、cluster 数和每 cluster 细胞数。
- 注释：SingleR 结果需保存 cluster-label 对照表，并用 marker 图复核；不确定细胞类型不要写入长期 wiki。
- module score：动态读取 mitophagy GMT，检查基因交集数；module score 只作为探索性评分。
- 拟时序：确认 Endothelial cells 数量是否大于 2000；保存抽样 ID 和 Monocle 输入维度。
- CellChat：输出 `Mitocell` 分组细胞数；检查每组是否满足 `min.cells=10`；记录 `cellchat.csv` 行数和主要字段。

## 入库结论

- 是否允许进入长期 `wiki/`：暂不允许。
- 当前可作为 `outputs/` 中的 day6 scRNA 代码学习与 QC 草稿。
- 入库前需要：
  - 在隔离 R 环境分块运行 `day6_scRNA.R`，记录 `sessionInfo()`、输入对象维度、过滤后细胞数、cluster 数、注释表、CellChat 结果行数和报错。
  - 修复 `setwd()`、样本选择写死、`gene[3:31]`、人鼠基因转换、CellChat PPI 物种和阈值硬编码问题。
  - 补充图形保存、统计结果表保存和每个分析段的输入输出文件名。
  - 对 SingleR 注释、module score、拟时序和 CellChat 结果统一标注为探索性教学结果，不能写成卒中机制、诊断或治疗结论。

## 后续建议

- 课程切片可拆成六段：10X 读取与 Seurat 对象、QC 与降维聚类、SingleR 注释、mitophagy module score、Endothelial cells 拟时序、CellChat 通讯。
- 若后续补代码运行，应优先产出最小可复现清单：`scRNA_anno.RDS` 维度、`celltype` 计数、`Mitoscore1` 基因交集、`pseudotime/scRNA_endo.RDS` 维度、`cellchat.csv` 行列数。
