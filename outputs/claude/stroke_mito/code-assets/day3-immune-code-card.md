# 代码卡片：stroke_mito day3 免疫浸润与相关性分析

## 基本信息

- 语言：R
- 来源课程/项目：生信作曲家非肿瘤暑期创新发文计划 ultra / stroke_mito
- 原始路径：`/home/tingtinglv/n_medical/raw/作曲家 非肿瘤 stroke_mito/day3_immune.R`
- 对应上游：`day2_diff.R` 输出的 `key_train_exprSet.Rdata`、`gene_rfe_rf.Rdata`
- 视频时间戳：未补充，需转录 `讲解视频/day3_immune.mp4`
- 依赖包：`IOBR`、`psych`、`reshape2`、`ggplot2`、`dplyr`/`tidyverse`、`ggstatsplot`、`ggsci`，以及脚本开头批量安装列表中的 `GSVA`、`limma`、`sva`、`caret` 等
- 可复用等级：中低
- 质量状态：代码阅读草稿，尚未在当前 WSL/R 环境运行验证

## 适用场景

适用于已经完成差异分析和诊断基因筛选的 GEO 合并表达矩阵，进一步做免疫浸润估计，并分析 mitophagy 基因、诊断基因、免疫细胞和炎症因子之间的 Spearman 相关性。脚本主要演示 `IOBR` 调用 CIBERSORT 和 MCPcounter 两类免疫浸润方法，并用相关性热图和散点图展示关系。

## 输入要求

- `key_train_exprSet.Rdata`：day2 保存的建模表达矩阵和样本分组注释，通常包含：
  - `rt`：gene x sample 表达矩阵
  - `anno`：sample x group 注释表
- `gene_rfe_rf.Rdata`：day2 保存的 SVM-RFE 与随机森林交集诊断基因。
- `REACTOME_MITOPHAGY.v7.5.1.gmt`：mitophagy 基因集。
- `BIOCARTA_INFLAM_PATHWAY.v7.5.1.gmt`：炎症通路基因集。
- `IOBR-master.zip`：脚本建议本地安装 `IOBR`，当前 raw 目录已有该 zip。
- 必需核查：`rownames(anno)` 必须与免疫浸润输出 `ID`、表达矩阵样本列名完全一致。

## 核心流程

```r
# 1. CIBERSORT 免疫浸润估计
library(IOBR)
load('key_train_exprSet.Rdata')
ciber = IOBR::deconvo_cibersort(eset = rt, arrays = T, perm = 100)
identical(ciber$ID, rownames(anno))
rownames(ciber) = ciber$ID
ciber = ciber[, -1]
ciber = ciber[, -(23:25)]

# 2. mitophagy 基因与 CIBERSORT 结果做 Spearman 相关
gene = read.table('REACTOME_MITOPHAGY.v7.5.1.gmt')
gene = as.data.frame(t(gene))
gene = gene[3:31, ]
rt = rt[rownames(rt) %in% gene, ]
rt = as.data.frame(t(rt))
pp = psych::corr.test(rt, ciber, method = "spearman", adjust = "fdr")
cor = pp$r
pvalue = pp$p

# 3. 去掉全 0 或异常免疫细胞列后重算相关性
ciber = ciber[, !colnames(ciber) %in% c(
  "Plasma_cells_CIBERSORT",
  "T_cells_follicular_helper_CIBERSORT",
  "Dendritic_cells_resting_CIBERSORT"
)]
pp = psych::corr.test(rt, ciber, method = "spearman", adjust = "fdr")

# 4. 诊断基因与免疫细胞相关性
load('gene_rfe_rf.Rdata')
rt = rt[, colnames(rt) %in% gene]
pp = psych::corr.test(rt, ciber, method = "spearman", adjust = "fdr")

# 5. MCPcounter 免疫浸润估计
load('key_train_exprSet.Rdata')
mcp = IOBR::deconvo_mcpcounter(eset = rt)
rownames(mcp) = mcp$ID
mcp = mcp[, -1]
mcp = mcp[, !colnames(mcp) %in% c("Endothelial_cells_MCPcounter", "Fibroblasts_MCPcounter")]

# 6. 炎症因子与诊断基因相关性
load('key_train_exprSet.Rdata')
gene = read.table('BIOCARTA_INFLAM_PATHWAY.v7.5.1.gmt')[3:31]
gene = as.data.frame(t(gene))
gene = gene$V1
rt1 = rt[rownames(rt) %in% gene, ]
load('gene_rfe_rf.Rdata')
rt2 = rt[rownames(rt) %in% gene, ]
pp = psych::corr.test(as.data.frame(t(rt2)), as.data.frame(t(rt1)), method = "spearman", adjust = "fdr")
```

## 代码解释

- 依赖安装：脚本开头批量检查并安装多个 CRAN/Bioconductor 包，但实际 day3 主流程关键包是 `IOBR`、`psych`、`reshape2`、`ggplot2`、`dplyr`/`tidyverse` 和 `ggstatsplot`。
- IOBR 安装：脚本注释建议用 `devtools::install_local('IOBR-master.zip')` 本地安装，避免 GitHub 网络依赖。
- CIBERSORT：`IOBR::deconvo_cibersort(eset = rt, arrays = T, perm = 100)` 对芯片表达矩阵估计免疫细胞比例。
- CIBERSORT 清理：删除 `ID` 列和脚本中指定的 `23:25` 列，再删除全 0 或导致 NA 的免疫细胞列。
- MCPcounter：`IOBR::deconvo_mcpcounter(eset = rt)` 输出绝对丰度风格的免疫/基质细胞得分。
- 相关性分析：使用 `psych::corr.test(..., method = "spearman", adjust = "fdr")` 同时得到相关系数矩阵和 FDR 校正后的 P 值。
- 热图：将相关系数和 P 值 `reshape2::melt()` 成长表，再用 `ggplot2` 的 tile、point 和显著性星号绘图。
- 诊断基因相关性：载入 `gene_rfe_rf.Rdata` 后，只保留 day2 筛选出的诊断基因，再与免疫浸润结果做相关性。
- 炎症因子：读取 `BIOCARTA_INFLAM_PATHWAY` 基因集，计算诊断基因与炎症通路基因之间的 Spearman 相关。
- 散点图：用 `ggstatsplot::ggscatterstats()` 查看 `TOMM20` 与 `Neutrophils_MCPcounter`、`T_cells_MCPcounter` 的关系。

## 输出解释

- CIBERSORT 结果对象：`ciber`，行为样本，列为免疫细胞类型；脚本中未显式保存，需要手工补 `save(ciber, file = 'ciber.Rdata')` 或写出表格。
- MCPcounter 结果对象：`mcp`，行为样本，列为免疫/基质细胞得分；脚本中未显式保存。
- 相关性矩阵：`cor`，行为基因，列为免疫细胞或炎症基因。
- P 值矩阵：`pvalue`，与 `cor` 维度对应，经过 FDR 校正。
- 热图数据：`heatmap`，包含 `sample`、`gene`、`cor`、`pvalue`、`signif`。
- 图形输出：mitophagy 基因-免疫细胞相关热图、诊断基因-免疫细胞相关热图、MCPcounter 相关热图、TOMM20 散点相关图、炎症因子相关热图。

## 常见修改

- 先确认 `key_train_exprSet.Rdata` 中 `rt` 是 gene x sample，`anno` 行名是样本名。
- 如果 `IOBR` 无法联网安装，优先使用 raw 目录中的 `IOBR-master.zip` 本地安装。
- 不要固定删除 `ciber[, -(23:25)]`，应先查看列名，明确哪些列是统计量或无效列。
- 删除全 0 免疫细胞列时，建议用 `colSums(ciber == 0) == nrow(ciber)` 自动判断，而不是写死列名。
- 换基因集时，不要固定 `gene[3:31,]`，应按 GMT 格式动态提取第三列之后的所有基因。
- 相关性图反复出现同一段绘图代码，复用时可封装成函数，输入 `cor` 和 `pvalue`。
- `mutate()` 和 `%>%` 需要先加载 `dplyr` 或 `tidyverse`，不能只加载 `psych` 和 `reshape2`。
- `ggscatterstats()` 示例中的 `TOMM20` 必须存在于当前筛选基因或表达矩阵列中。

## 常见报错

- `there is no package called 'IOBR'`：未安装 IOBR；可尝试 `devtools::install_local('IOBR-master.zip')`。
- `object 'rt' not found`：未成功载入 `key_train_exprSet.Rdata`，或上游 day2 未生成该对象。
- `object 'anno' not found`：上游 RData 中没有样本注释对象，或对象名不一致。
- `identical(ciber$ID, rownames(anno))` 返回 `FALSE`：免疫浸润输出样本顺序与分组注释不一致，不能继续做分组解释。
- `undefined columns selected`：`ciber[, -(23:25)]` 或写死删除列在当前 IOBR 输出中不存在。
- `could not find function "mutate"`：未加载 `dplyr`/`tidyverse`。
- `could not find function "%>%"`：未加载 magrittr 管道来源包。
- `object 'B' not found`：脚本第 95 行有单独的 `B`，运行到此处会报错，应删除或注释。
- `TOMM20 not found`：当前表达矩阵或诊断基因集中没有 `TOMM20` 列。
- `corr.test` 输出大量 NA：输入列可能全 0、无方差或样本名没有对齐。

## 风险检查

- [x] 路径/文件名写死：依赖当前目录下固定 RData 和 GMT 文件名
- [x] 依赖安装重：`IOBR`、`GSVA`、`DESeq2`、`tidyHeatmap` 等安装成本较高
- [x] 本地包依赖：`IOBR-master.zip` 需要本地安装，不能假设 GitHub 可访问
- [x] 上游依赖强：完全依赖 day2 的 `key_train_exprSet.Rdata` 和 `gene_rfe_rf.Rdata`
- [x] 样本顺序风险：免疫浸润结果必须与 `anno` 行名一致
- [x] 硬编码列号：`ciber[, -(23:25)]`、`gene[3:31,]`
- [x] 硬编码基因：`TOMM20`、`Neutrophils_MCPcounter`、`T_cells_MCPcounter`
- [x] 缺包未显式加载：使用 `mutate()`、`%>%` 前没有统一加载 `dplyr`/`tidyverse`
- [x] 明显运行中断点：脚本第 95 行孤立 `B`
- [x] 结果未保存：多数免疫浸润和相关性结果仅存在内存对象中
- [x] 医学解释风险：相关性不能写成免疫细胞或 mitophagy 导致疾病变化

## 相关双链

- [[day2-diff-ml-code-card]]
- [[IOBR]]
- [[CIBERSORT]]
- [[MCPcounter]]
- [[免疫浸润]]
- [[Spearman 相关]]
- [[FDR 校正]]
- [[线粒体自噬]]
- [[炎症通路]]
