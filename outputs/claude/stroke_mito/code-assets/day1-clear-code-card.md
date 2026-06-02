# 代码卡片：stroke_mito day1 多队列整理、合并与去批次

## 基本信息

- 语言：R
- 来源课程/项目：生信作曲家非肿瘤暑期创新发文计划 ultra / stroke_mito
- 原始路径：`/home/tingtinglv/n_medical/raw/作曲家 非肿瘤 stroke_mito/day1_clear.R`
- 对应说明：`/home/tingtinglv/n_medical/raw/作曲家 非肿瘤 stroke_mito/课程说明.md`
- 视频时间戳：未补充，需转录 `讲解视频/day1_clear.mp4`
- 依赖包：`GEOquery`、`data.table`、`limma`、`affy`、`stringr`、`sva`、`ggplot2`、`GSVA`、`ggpubr`、`pheatmap`
- 可复用等级：中
- 质量状态：代码阅读草稿，尚未在当前 WSL/R 环境运行验证

## 适用场景

适用于 GEO 微阵列多队列整合分析。脚本以 `GSE16561` 和 `GSE58294` 为示例，完成原始表达矩阵读取、标准化、探针 ID 转 gene symbol、保存单队列表达矩阵，再取共同基因合并两个队列，使用 `sva::ComBat()` 去批次，并用 PCA 检查去批次前后效果。末尾还演示了对合并矩阵计算 mitophagy ssGSEA 分数并比较病例/对照差异。

## 输入要求

- 工作目录：脚本中写死 `setwd('d:/work/stroke_mito/')`，复用前必须改成本机项目目录。
- GEO 数据：
  - `GSE16561_RAW.txt`
  - `GSE58294_RAW/` CEL 文件目录
  - 或已下载的 GEO `ExpressionSet`
- 平台注释：
  - `GPL6883-11606.txt`，用于 `GSE16561`
  - `GPL570-55999.txt`，用于 `GSE58294`
- 基因集：`REACTOME_MITOPHAGY.v7.5.1.gmt`
- 分组变量：
  - `GSE16561`：`group_list = c(rep('IS', 39), rep('CT', 24))`
  - `GSE58294`：后续合并时使用 `group_list2 = c(rep('CT', 23), rep('IS', 69))`
- 必需核查：每个 `group_list` 必须与表达矩阵列顺序和 `pdata` 样本顺序一致。

## 核心流程

```r
# 1. GSE16561：读取 RAW txt、标准化、log2、ID 转换
exprSet = fread('./GSE16561_RAW.txt', data.table = F)
rownames(exprSet) = exprSet$ID_REF
exprSet = exprSet[, -1]
group_list = c(rep('IS', 39), rep('CT', 24))
group_list = factor(group_list, levels = c('CT', 'IS'))
exprSet = normalizeBetweenArrays(exprSet)
exprSet = log2(exprSet + 1)

anno = fread("GPL6883-11606.txt", data.table = F, sep = '\t')
anno = anno[, c(1, 6)]
anno = anno[!anno$ILMN_Gene == "", ]

# 多探针对应同一基因时保留平均表达最高探针
MAX = by(exprSet, anno[, 2], function(x) rownames(x)[which.max(rowMeans(x))])
exprSet = exprSet[rownames(exprSet) %in% as.character(MAX), ]
rownames(exprSet) = anno[match(rownames(exprSet), anno[, 1]), 2]
save(exprSet, pdata, file = 'GSE16561.Rdata')
write.table(exprSet, file = 'GSE16561.txt', sep = '\t', col.names = NA, quote = F)

# 2. GSE58294：读取 CEL、RMA 标准化、ID 转换
library(affy)
affy = ReadAffy(celfile.path = "GSE58294_RAW/")
gset = rma(affy)
exprSet = exprs(gset)
expr_col = stringr::str_split(colnames(exprSet), pattern = '_', simplify = T)[, 1]
colnames(exprSet) = expr_col
exprSet = normalizeBetweenArrays(exprSet)

anno = fread("d:/Rlearning/platform/GPL570-55999.txt", data.table = F, sep = '\t')
anno = anno[, c(1, 11)]
anno = anno[!anno$`Gene Symbol` == "", ]
save(exprSet, pdata, file = 'GSE58294.Rdata')
write.table(exprSet, file = 'GSE58294.txt', sep = '\t', col.names = NA, quote = F)

# 3. 共同基因合并 + ComBat 去批次
files = c('GSE16561.txt', 'GSE58294.txt')
intersectGenes = Reduce(intersect, geneList)
allTab = cbind(GSE16561_matrix[intersectGenes, ], GSE58294_matrix[intersectGenes, ])
write.table(rbind(geneNames = colnames(allTab), allTab), file = "merge.preNorm.txt", sep = "\t", quote = F, col.names = F)

normalizeTab = sva::ComBat(allTab, batchType, par.prior = TRUE)
write.table(rbind(geneNames = colnames(normalizeTab), normalizeTab), file = "merge.normalzie.txt", sep = "\t", quote = F, col.names = F)
```

## 代码解释

- `GSE16561` 分支：从 `GSE16561_RAW.txt` 读取表达矩阵，手工构建缺血性卒中 `IS` 与对照 `CT` 分组，做 `normalizeBetweenArrays()` 和 `log2(exprSet + 1)`。
- `GSE58294` 分支：从 CEL 文件目录读取芯片原始文件，用 `affy::rma()` 得到标准化表达矩阵，再按样本名截取列名。
- ID 转换：两个队列使用不同平台注释文件，分别选取探针 ID 和 gene symbol 列；同一基因多探针时保留平均表达最高探针。
- 队列合并：读取 `GSE16561.txt` 和 `GSE58294.txt`，取共同基因，样本名前加数据集前缀，形成 `merge.preNorm.txt`。
- 去批次：使用 `sva::ComBat(allTab, batchType, par.prior = TRUE)`，输出 `merge.normalzie.txt`。
- PCA 检查：分别读取去批次前后矩阵，用样本名前缀识别数据来源，绘制 PCA 散点图。
- ssGSEA：读取 mitophagy GMT 基因集，用 `GSVA::gsva(..., method='ssgsea')` 计算每个样本的 mitophagy 分数，再用 `ggpubr::ggboxplot()` 比较 `CT` 与 `IS`。

## 输出解释

- `GSE16561.Rdata`：包含整理后的 `exprSet` 和 `pdata`。
- `GSE16561.txt`：GSE16561 gene-level 表达矩阵。
- `GSE58294.Rdata`：包含整理后的 `exprSet` 和 `pdata`。
- `GSE58294.txt`：GSE58294 gene-level 表达矩阵。
- `merge.preNorm.txt`：共同基因合并后的去批次前矩阵。
- `merge.normalzie.txt`：ComBat 去批次后的矩阵；文件名疑似拼写错误，应保留原名并在笔记中标注。
- PCA 图：用于观察去批次前后数据集分离是否改善。
- mitophagy ssGSEA 分数箱线图：用于比较 `CT` 与 `IS` 的通路活性差异。

## 常见修改

- 修改 `setwd()` 和平台注释文件路径，避免 Windows 绝对路径失效。
- 根据 `pdata` 重新生成 `group_list`，不要直接复用示例中的样本数量。
- 换 GEO 队列时，重新确认平台注释文件、探针列、gene symbol 列。
- 合并 3 个及以上数据集时，扩展 `files`，并确认样本名前缀不会重复。
- `ComBat()` 前检查是否所有批次都有足够样本，且分组变量没有与批次完全混杂。
- 如果表达值已经 log2，不要再次 `log2(exprSet + 1)`。
- 若换基因集，修改 `.gmt` 文件和基因提取范围，避免固定 `gene[3:31,]`。

## 常见报错

- `cannot open file GPL6883-11606.txt`：注释文件不存在或工作目录不正确。
- `cannot open file d:/Rlearning/platform/GPL570-55999.txt`：脚本含 Windows 绝对路径，需改为项目内真实路径。
- `length of group_list differs from ncol(exprSet)`：分组向量长度与样本数不一致。
- `identical(colnames(exprSet), rownames(pdata))` 返回 `FALSE`：表达矩阵列名与样本信息行名未对齐，不能直接合并分组。
- `ComBat` 报错：批次向量长度不等于样本数，或矩阵含非数值列/缺失值。
- PCA 图中批次仍明显分离：可能去批次效果不足，或疾病分组与批次高度混杂。
- `gsva()` 报无交集或分数异常：基因集符号与表达矩阵 rownames 不一致。

## 风险检查

- [x] 路径写死：`setwd('d:/work/stroke_mito/')`、`d:/Rlearning/platform/GPL570-55999.txt`
- [x] 变量名写死：`group_list`、`IS`、`CT`、`GSE16561`、`GSE58294`
- [x] 缺包：依赖 `affy`、`sva`、`GSVA` 等多个 Bioconductor 包
- [ ] 无随机种子：本脚本主体不涉及随机建模
- [x] 数据泄漏：合并和去批次在全样本上完成，若后续做预测建模，应在建模流程中重新评估训练/验证分割和批次处理策略
- [x] 变量类型不匹配：表达矩阵读取后需确认全为数值型
- [x] 缺失值未处理：未显式检查表达矩阵缺失值
- [x] 图形代码不可复用：颜色、基因集行范围和分组标签写死

## 相关双链

- [[stroke_mito-course-overview]]
- [[day0-prestudy-code-card]]
- [[GEO 数据整理]]
- [[ComBat 去批次]]
- [[PCA 批次效应检查]]
- [[GSVA ssGSEA]]
- [[线粒体自噬]]
