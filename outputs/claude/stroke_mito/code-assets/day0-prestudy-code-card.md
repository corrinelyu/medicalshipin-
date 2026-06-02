# 代码卡片：stroke_mito day0 GEO 数据整理与自噬基因热图

## 基本信息

- 语言：R
- 来源课程/项目：生信作曲家非肿瘤暑期创新发文计划 ultra / stroke_mito
- 原始路径：`/home/tingtinglv/n_medical/raw/作曲家 非肿瘤 stroke_mito/day0_预习.R`
- 对应说明：`/home/tingtinglv/n_medical/raw/作曲家 非肿瘤 stroke_mito/课程说明.md`
- 视频时间戳：未补充，需转录 `讲解视频/day0_预习.mp4`
- 依赖包：`GEOquery`、`estimate`、`limma`、`data.table`、`readr`、`pheatmap`、`BiocManager`
- 可复用等级：中

## 适用场景

适用于 GEO 微阵列表达数据的预处理和入门分析：下载 GEO 数据集，读取表达矩阵和样本信息，构造病例/对照分组，做标准化、探针 ID 转 gene symbol、limma 差异分析，并从目标自噬基因集中提取差异基因绘制热图。

## 输入要求

- 工作目录：脚本开头写死为 `D:/work/stroke_mito/`，复用时必须修改。
- GEO 数据集：脚本示例包含 `GSE58294` 和 `GSE22255`。
- 平台注释文件：`GPL570-55999.txt`。
- 目标基因集：示例使用 `REACTOME_MITOPHAGY.v7.5.1.gmt`。
- 分组变量：脚本中手工构造 `group_list`，必须根据数据集样本顺序重新核查。

## 核心流程

```r
setwd('D:/work/stroke_mito/')

if(! require("GEOquery")) BiocManager::install("GEOquery", update = F, ask = F)
library(GEOquery)
Sys.setenv("VROOM_CONNECTION_SIZE" = 131072 * 2)

gset = getGEO('GSE58294', destdir = '.', getGPL = F)
exprSet = exprs(gset[[1]])
pdata = pData(gset[[1]])

group_list = c(rep('CT', 23), rep('IS', 69))
group_list = factor(group_list, levels = c('CT', 'IS'))

boxplot(exprSet, outline = FALSE, notch = T, col = group_list, las = 2)
library(limma)
exprSet = normalizeBetweenArrays(exprSet)
boxplot(exprSet, outline = FALSE, notch = T, col = group_list, las = 2)
exprSet = as.data.frame(exprSet)

library(data.table)
anno = fread("GPL570-55999.txt", data.table = F, sep = '\t')
anno = anno[, c(1, 11)]
anno = anno[!anno$`Gene Symbol` == "",]

tmp = rownames(exprSet) %in% anno[, 1]
exprSet = exprSet[tmp,]
anno = anno[match(rownames(exprSet), anno$ID),]

{
  MAX = by(exprSet, anno[, 2], function(x) rownames(x)[which.max(rowMeans(x))])
  MAX = as.character(MAX)
  exprSet = exprSet[rownames(exprSet) %in% MAX,]
  rownames(exprSet) = anno[match(rownames(exprSet), anno[, 1]), 2]
}

design = model.matrix(~ group_list)
fit = lmFit(exprSet, design)
fit = eBayes(fit)
allDiff = topTable(fit, adjust = 'fdr', coef = 2, number = Inf, p.value = 1)

gene = read.table('REACTOME_MITOPHAGY.v7.5.1.gmt')
gene = as.data.frame(t(gene))
gene = gene[3:31,]

alldiff_mito = allDiff[rownames(allDiff) %in% gene,]
rt = exprSet[rownames(alldiff_mito),]
pheatmap::pheatmap(rt, scale = 'row', cluster_cols = F, border_color = NA,
                   breaks = seq(-2, 2, length.out = 100))
```

## 代码解释

- `getGEO()`：从 GEO 下载表达数据并生成 `ExpressionSet`。
- `exprs()`：提取表达矩阵。
- `pData()`：提取样本表型信息。
- `group_list`：手工指定分组，本脚本中 `CT` 代表对照，`IS` 代表缺血性卒中，需核查样本顺序。
- `normalizeBetweenArrays()`：对微阵列表达矩阵做组间标准化。
- `fread("GPL570-55999.txt")`：读取 GPL570 平台注释文件。
- `anno[, c(1, 11)]`：选择探针 ID 和 Gene Symbol 两列；不同平台列号可能不同。
- `by(... which.max(rowMeans(x)))`：多个探针对应同一基因时，保留平均表达量最高的探针。
- `lmFit()` / `eBayes()` / `topTable()`：limma 差异分析。
- `REACTOME_MITOPHAGY.v7.5.1.gmt`：读取线粒体自噬基因集，示例中取第 3 到 31 行作为基因名。
- `pheatmap()`：对目标自噬差异基因表达矩阵作热图。

## 输出解释

- 标准化后的表达矩阵 `exprSet`。
- 样本信息 `pdata`。
- 差异分析结果 `allDiff`。
- 线粒体自噬相关差异基因结果 `alldiff_mito`。
- 热图输入矩阵 `rt`。
- 对 `GSE22255` 示例，脚本还保存：
  - `GSE22255.Rdata`
  - `GSE22255.txt`

## 常见修改

- 修改 `setwd()` 为本机课程目录。
- 修改 GEO 编号，如 `GSE58294`、`GSE22255`。
- 根据 `pdata` 重新确认样本分组和 `group_list` 顺序。
- 如果换平台，修改注释文件和 `anno[, c(1, 11)]` 列号。
- 如果换基因集，修改 `.gmt` 文件名和取行范围。
- 如果表达矩阵未 log2，需要打开或调整 `exprSet = log2(exprSet + 1)`。

## 常见报错

- `there is no package called ...`：缺少依赖包，需安装 CRAN 或 Bioconductor 包。
- `cannot open file GPL570-55999.txt`：工作目录不对或注释文件不存在。
- `subscript out of bounds`：注释文件列号不匹配，需检查 `colnames(anno)`。
- `length of group_list differs from ncol(exprSet)`：分组数量与样本数不一致。
- 热图空白或报错：目标基因集与表达矩阵 rownames 没有交集，需检查 ID 转换或基因集格式。

## 风险检查

- [x] 路径写死：`setwd('D:/work/stroke_mito/')`
- [x] 变量名写死：`group_list`、`CT`、`IS`
- [x] 缺包：依赖多个 CRAN/Bioconductor 包
- [ ] 无随机种子：本脚本未涉及随机过程
- [ ] 数据泄漏：本脚本未涉及建模验证
- [x] 变量类型不匹配：`group_list` 与样本顺序需要人工核查
- [x] 缺失值未处理：未显式处理表达矩阵缺失值
- [x] 图形代码不可复用：热图参数和基因集行范围写死

## 相关双链

- [[stroke_mito-course-overview]]
- [[课程说明]]
- [[GEO 数据整理]]
- [[limma 差异分析]]
- [[线粒体自噬]]
