# 课程切片：stroke_mito day1 多队列整理与去批次

## 元数据

- 课程名：生信作曲家非肿瘤暑期创新发文计划 ultra / stroke_mito
- 视频名：`day1_clear.mp4`
- 原视频路径：`/home/tingtinglv/n_medical/raw/作曲家 非肿瘤 stroke_mito/讲解视频/day1_clear.mp4`
- ASR 转录稿：`/home/tingtinglv/n_medical/outputs/asr/stroke_mito/day1_clear.md`
- 对应代码文件：`/home/tingtinglv/n_medical/raw/作曲家 非肿瘤 stroke_mito/day1_clear.R`
- 参考代码卡片：`/home/tingtinglv/n_medical/outputs/claude/stroke_mito/code-assets/day1-clear-code-card.md`
- 生成日期：2026-05-31
- 质量状态：基于 ASR + 代码卡的课程切片草稿；ASR 术语仍需对照视频画面二次复核

## 切片总览

| 切片 | 约略时间 | 核心主题 | 对应代码/资料 | 入库状态 |
|---|---:|---|---|---|
| 1 | 00:00-01:20 | day1 目标：整理可用脑卒中数据集 | `day1_clear.R`、GEO 数据集 | 草稿 |
| 2 | 01:20-03:40 | `GSE16561` 数据来源、样本与平台 | `GEOquery::getGEO()`、`pdata` | 草稿 |
| 3 | 03:40-05:20 | `GSE16561_RAW.txt` 读取与表达矩阵修正 | `fread()`、`ID_REF` | 草稿 |
| 4 | 05:20-07:40 | `GSE16561` 分组、标准化与 log2 转换 | `group_list`、`normalizeBetweenArrays()` | 草稿 |
| 5 | 07:40-08:40 | `GSE16561` 差异分析与 mitophagy 初筛 | `limma`、`REACTOME_MITOPHAGY` | 草稿 |
| 6 | 08:40-11:10 | `GSE58294` 原始 CEL 数据读取与 RMA 标准化 | `affy::ReadAffy()`、`rma()` | 草稿 |
| 7 | 11:10-13:20 | `GSE58294` 平台注释与 ID 转换 | `GPL570-55999.txt`、Gene Symbol | 草稿 |
| 8 | 13:20-14:40 | 共同基因合并与批次向量构造 | `GSE16561.txt`、`GSE58294.txt` | 草稿 |
| 9 | 14:40-15:50 | `ComBat` 去批次与输出矩阵 | `merge.preNorm.txt`、`merge.normalzie.txt` | 草稿 |
| 10 | 15:50-16:40 | PCA 检查去批次前后效果 | `prcomp()`、`ggplot2` | 草稿 |
| 11 | 16:40-18:20 | 合并后样本顺序与分组重建 | `group_list1`、`group_list2` | 草稿 |
| 12 | 18:20-19:55 | mitophagy ssGSEA 与课题逻辑 | `GSVA::gsva()`、`ggpubr::ggboxplot()` | 草稿 |

## 切片 1：day1 目标：整理可用脑卒中数据集

- 起止时间戳：约 00:00-01:20
- 核心主题：从 day0 的预习数据选择过渡到 day1 的正式数据整理，目标是得到可合并、可分析的脑卒中表达矩阵。
- 涉及内容：
  - day0 已初步筛选 `GSE58294`，但表达值范围、重复探针和原始处理状态需要进一步确认。
  - day1 增加 `GSE16561`，并把两个队列整理成可合并的 gene-level 表达矩阵。
  - 本节不是直接进入机器学习，而是先建立干净的输入数据。
- 关键词：
  - 脑卒中
  - ischemic stroke
  - GEO
  - 基因芯片
  - 表达矩阵
- 待核查项：
  - ASR 将“脑卒中”多次识别为“脑足中/脑组终/族中”。
  - ASR 将“基因芯片”识别为“基由芯片”。
  - 数据集选择依据需对照 GEO 页面和代码运行结果，不直接引用 ASR。

## 切片 2：`GSE16561` 数据来源、样本与平台

- 起止时间戳：约 01:20-03:40
- 核心主题：查看 `GSE16561` 的样本构成、疾病分组和芯片平台。
- 涉及内容：
  - 使用 `GEOquery::getGEO('GSE16561', getGPL = F)` 获取 `ExpressionSet`。
  - 用 `exprs()` 提取表达矩阵，用 `pData()` 查看样本信息。
  - 课程口述中提到 `GSE16561` 有 39 个 stroke 病人和 24 个 control。
  - 平台为 `GPL6883` / Illumina 平台，需使用对应平台注释文件。
- 关键词：
  - GSE16561
  - GEOquery
  - ExpressionSet
  - pData
  - GPL6883
  - control
  - stroke
- 待核查项：
  - 样本数量必须以 `pdata` 和表达矩阵列顺序为准。
  - ASR 中“外肉血的RNA缺血口粗重”应理解为外周血缺血性卒中相关表达数据，需对照 GEO 原始描述核查。

## 切片 3：`GSE16561_RAW.txt` 读取与表达矩阵修正

- 起止时间戳：约 03:40-05:20
- 核心主题：发现直接用 `exprs(gset[[1]])` 得到的矩阵基因数异常，改用作者上传的 RAW txt 重新读取。
- 涉及内容：
  - 使用 `data.table::fread('./GSE16561_RAW.txt')` 读取原始表达表。
  - 将 `ID_REF` 设置为行名，再删除 ID 列。
  - 检查矩阵维度、行名和样本列是否符合后续分析要求。
  - 课程强调“整理文件最重要”，核心是把表达矩阵和样本信息对齐。
- 关键词：
  - GSE16561_RAW.txt
  - fread
  - ID_REF
  - exprSet
  - rownames
- 待核查项：
  - ASR 中“XPy/表达学证”应对照代码理解为 `exprSet` 或表达矩阵。
  - 需要记录读取前后维度，当前草稿未实际运行代码。

## 切片 4：`GSE16561` 分组、标准化与 log2 转换

- 起止时间戳：约 05:20-07:40
- 核心主题：为 `GSE16561` 构建分组，做芯片间标准化，并根据表达值范围判断是否需要 log2。
- 涉及内容：
  - 代码中 `group_list = c(rep('IS', 39), rep('CT', 24))`。
  - 通过 `factor(group_list, levels = c('CT', 'IS'))` 固定对照组在前、疾病组在后。
  - 用 boxplot 查看样本表达分布是否不均。
  - 使用 `limma::normalizeBetweenArrays()` 标准化。
  - `max(exprSet)` 很大时，执行 `log2(exprSet + 1)`。
- 关键词：
  - group_list
  - IS
  - CT
  - boxplot
  - normalizeBetweenArrays
  - log2
- 待核查项：
  - `group_list` 是硬编码，必须对照 `pdata` 样本顺序验证。
  - ASR 中“前 39 个是 is，后 24 个是 ct”需与原始样本顺序一致后才能入库。

## 切片 5：`GSE16561` 差异分析与 mitophagy 初筛

- 起止时间戳：约 07:40-08:40
- 核心主题：完成 `GSE16561` ID 转换后，先做一次 limma 差异分析，并查看 mitophagy 基因是否有可见差异。
- 涉及内容：
  - 读取 `GPL6883-11606.txt`，选择探针 ID 和 gene symbol 列。
  - 删除 gene symbol 为空的探针。
  - 多探针对应同一基因时，保留平均表达最高的探针。
  - 使用 `lmFit()`、`eBayes()`、`topTable()` 得到 `allDiff`。
  - 读取 `REACTOME_MITOPHAGY.v7.5.1.gmt`，筛选 mitophagy 相关差异结果并画热图。
- 关键词：
  - GPL6883-11606.txt
  - Gene Symbol
  - limma
  - allDiff
  - REACTOME_MITOPHAGY
  - pheatmap
  - TOM40
  - TOM22
- 待核查项：
  - ASR 将“线粒体自噬”识别为“线理体姿势”等。
  - 课程中提到 TOM40、TOM22 差异明显，但这只能作为课程观察，不能当成医学结论入库。
  - `gene = gene[3:31,]` 是对当前 GMT 文件的写死切片，复用时应动态解析。

## 切片 6：`GSE58294` 原始 CEL 数据读取与 RMA 标准化

- 起止时间戳：约 08:40-11:10
- 核心主题：不直接使用预处理后的表达矩阵，而是从 `GSE58294_RAW/` 的 CEL 文件重新做 RMA 标准化。
- 涉及内容：
  - 使用 `affy::ReadAffy(celfile.path = "GSE58294_RAW/")` 读取 CEL 文件。
  - 使用 `affy::rma()` 做芯片原始数据标准化。
  - 用 `exprs(gset)` 提取标准化后的表达矩阵。
  - 用 `stringr::str_split()` 清理样本列名。
  - RMA 结果通常已经在 log2 尺度，因此代码注释中写“不需要 log2 转化”。
- 关键词：
  - GSE58294
  - CEL
  - affy
  - ReadAffy
  - RMA
  - exprs
  - stringr
- 待核查项：
  - ASR 中“从约数据/Read FA/Express”应分别核查为原始数据、`ReadAffy()`、`exprs()`。
  - `setwd('d:/work/stroke_mito/')` 是 Windows 绝对路径，当前环境复用前必须改成项目路径。

## 切片 7：`GSE58294` 平台注释与 ID 转换

- 起止时间戳：约 11:10-13:20
- 核心主题：对 `GSE58294` 的 GPL570 平台进行探针到 gene symbol 的转换。
- 涉及内容：
  - 使用 `GPL570-55999.txt` 作为平台注释文件。
  - 代码中选择 `anno[, c(1, 11)]`，对应探针 ID 和 `Gene Symbol`。
  - 删除 Gene Symbol 为空的探针。
  - 多探针对应同一基因时仍保留平均表达最高的探针。
  - 下载或读取 `GSE58294` 的 `pdata`，用 `identical(colnames(exprSet), rownames(pdata))` 检查样本顺序。
- 关键词：
  - GPL570-55999.txt
  - GPL570
  - Gene Symbol
  - probe
  - identical
  - pdata
- 待核查项：
  - 代码中注释 URL 写成 `GPL16043`，但实际文件是 `GPL570-55999.txt`，需二次核查。
  - 平台注释列号写死，换平台必须重新看 `colnames(anno)`。

## 切片 8：共同基因合并与批次向量构造

- 起止时间戳：约 13:20-14:40
- 核心主题：把 `GSE16561.txt` 和 `GSE58294.txt` 按共同基因合并，并给样本加数据集前缀。
- 涉及内容：
  - 输入文件：`GSE16561.txt`、`GSE58294.txt`。
  - 用 `Reduce(intersect, geneList)` 取共同基因。
  - 按共同基因子集用 `cbind()` 合并矩阵。
  - 用文件名前缀构造 `batchType`。
  - 给样本名添加 `GSE16561_`、`GSE58294_` 前缀，避免列名冲突并保留批次来源。
- 关键词：
  - merge.preNorm.txt
  - intersectGenes
  - Reduce
  - cbind
  - batchType
  - avereps
- 待核查项：
  - 合并前必须确认两个矩阵都是 gene-level、行名是同一符号体系。
  - `matrix(as.numeric(...))` 强制转换可能产生 NA，需实际运行时检查。

## 切片 9：`ComBat` 去批次与输出矩阵

- 起止时间戳：约 14:40-15:50
- 核心主题：使用 `sva::ComBat()` 对合并矩阵做批次校正，并输出去批次后的表达矩阵。
- 涉及内容：
  - 去批次前输出：`merge.preNorm.txt`。
  - 去批次函数：`ComBat(allTab, batchType, par.prior = TRUE)`。
  - 去批次后输出：`merge.normalzie.txt`。
  - 文件名 `normalzie` 疑似拼写错误，但代码后续沿用该名称。
- 关键词：
  - sva
  - ComBat
  - batch effect
  - merge.normalzie.txt
  - merge.preNorm.txt
- 待核查项：
  - ASR 将“去批次”识别为“曲披萨/去 p4”等。
  - 如果疾病分组和数据集批次高度混杂，ComBat 可能影响真实生物差异；必须检查每个数据集内病例/对照分布。

## 切片 10：PCA 检查去批次前后效果

- 起止时间戳：约 15:50-16:40
- 核心主题：通过 PCA 观察去批次前后样本是否仍按数据集明显分离。
- 涉及内容：
  - 读取 `merge.preNorm.txt` 和 `merge.normalzie.txt`。
  - 转置表达矩阵，让样本作为行。
  - 用样本名前缀提取 `Project`。
  - 使用 `prcomp()` 做 PCA。
  - 用 `ggplot2` 按数据集来源着色。
- 关键词：
  - PCA
  - prcomp
  - ggplot2
  - Project
  - batch effect
- 待核查项：
  - PCA 只按数据集来源着色，后续应同时按疾病分组着色。
  - 课程口述“混得很好”需要保留为课堂观察，不能代替正式统计评估。

## 切片 11：合并后样本顺序与分组重建

- 起止时间戳：约 16:40-18:20
- 核心主题：在合并矩阵中重建 `CT/IS` 分组，并明确每个数据集的样本顺序。
- 涉及内容：
  - 重新载入 `GSE16561.Rdata` 和 `GSE58294.Rdata` 查看 `pdata`。
  - `GSE16561` 分组：代码写作 `group_list1 = c(rep('IS', 39), rep('CT', 24))`。
  - `GSE58294` 分组：代码写作 `group_list2 = c(rep('CT', 23), rep('IS', 69))`。
  - 合并后总样本数为 155，口述强调顺序是 39、24、23、69。
  - 用 `grep('GSE16561', colnames(rt))` 和 `grep('GSE58294', colnames(rt))` 保证列顺序。
- 关键词：
  - group_list1
  - group_list2
  - GSE16561.Rdata
  - GSE58294.Rdata
  - 155 samples
  - CT
  - IS
- 待核查项：
  - ASR 中“RS”应多半为 `IS`。
  - 口述中“先对照再先并再对照再对照再并”语义混乱，应以代码和 `pdata` 为准。
  - 硬编码分组是 day1 最大复用风险之一。

## 切片 12：mitophagy ssGSEA 与课题逻辑

- 起止时间戳：约 18:20-19:55
- 核心主题：把 mitophagy 作为一个基因集整体评分，比较 `CT` 与 `IS` 组的 ssGSEA 分数差异。
- 涉及内容：
  - 读取 `REACTOME_MITOPHAGY.v7.5.1.gmt` 并整理为 gene set list。
  - `names(mito) = 'Mitophagy'`。
  - 使用 `GSVA::gsva(exprSet, mito, method = 'ssgsea', kcdf = 'Gaussian', abs.ranking = TRUE)`。
  - 转置分数矩阵，追加 `group` 列。
  - 用 `ggpubr::ggboxplot()` 和 `stat_compare_means()` 比较组间差异。
  - 课程口述观察：IS 组 mitophagy 整体呈下降趋势，并将其作为后续课题逻辑的起点。
- 关键词：
  - GSVA
  - ssGSEA
  - Mitophagy
  - REACTOME_MITOPHAGY
  - ggpubr
  - stat_compare_means
  - CT
  - IS
- 待核查项：
  - ASR 将 `ssGSEA` 识别为“SSGS页”，将 `BiocManager` 识别为“BugManager”。
  - “IS 组 mitophagy 下降”需以实际代码输出、统计检验和图形为证据，当前只能作为课程草稿观察。
  - 口述中关于机制后果的内容属于假设，不能写成因果结论。

## 推荐分派

- `08-quality-control-agent`：继续核查 day1 ASR 术语、分组顺序、数据集编号和函数名。
- `05-code-assets-agent`：把 day1 脚本拆成可复用函数模板，减少硬编码路径、列号和分组。
- `10-bioinformatics-agent`：建立 GEO 多队列合并、ComBat 去批次、PCA 检查和 ssGSEA 的长期知识卡候选。

## 入库结论

- 是否允许进入长期 `wiki/`：暂不允许。
- 原因：
  - day1 ASR 中仍有大量术语误识别。
  - day1 代码卡尚未在当前 WSL/R 环境运行验证。
  - `group_list`、平台注释列号、GMT 基因范围和 Windows 路径均为硬编码。
  - 批次校正、分组构造和 ssGSEA 结果需要对照输出文件、视频画面和代码运行记录核查。
- 下一步：
  - 完成 day1 ASR 术语 QC。
  - 对 `day1_clear.R` 关键片段做运行验证或至少记录输入输出矩阵尺寸。
  - 将 day1 流程拆分成“GEO 芯片整理”“多队列合并去批次”“ssGSEA 评分”三个长期知识卡候选。
