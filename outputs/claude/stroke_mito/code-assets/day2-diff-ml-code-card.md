# 代码卡片：stroke_mito day2 差异分析、特征筛选与诊断模型

## 基本信息

- 语言：R
- 来源课程/项目：生信作曲家非肿瘤暑期创新发文计划 ultra / stroke_mito
- 原始路径：`/home/tingtinglv/n_medical/raw/作曲家 非肿瘤 stroke_mito/day2_diff.R`
- 对应上游：`day1_clear.R` 输出的 `merge.normalzie.txt`、`GSE16561.Rdata`、`GSE58294.Rdata`
- 视频时间戳：未补充，需转录 `讲解视频/day2-diff.mp4`
- 依赖包：`limma`、`pheatmap`、`ggplot2`、`tidyverse`、`ggpubr`、`corrplot`、`ggcorrplot`、`ggstatsplot`、`caret`、`randomForest`、`forestploter`、`pROC`、`boot`、`regplot`、`rms`、`rmda`、`ggDCA`
- 可复用等级：中
- 质量状态：代码阅读草稿，尚未在当前 WSL/R 环境运行验证

## 适用场景

适用于已完成多队列合并和去批次后的 GEO 表达矩阵，围绕指定基因集进行差异分析、可视化、相关性分析、机器学习特征筛选和 logistic 诊断模型构建。脚本以 mitophagy 基因集为示例，构建缺血性卒中 `IS` 与对照 `CT` 的诊断模型，并输出 ROC、bootstrap 内部验证、nomogram、校准曲线和 DCA。

## 输入要求

- `merge.normalzie.txt`：day1 输出的 ComBat 去批次表达矩阵，文件名疑似拼写错误但需与脚本一致。
- `GSE16561.Rdata`、`GSE58294.Rdata`：含 `pdata`，用于重建样本分组。
- `REACTOME_MITOPHAGY.v7.5.1.gmt`：mitophagy 基因集。
- 样本分组：
  - `GSE16561`：`group_list1 = c(rep('IS', 39), rep('CT', 24))`
  - `GSE58294`：`group_list2 = c(rep('CT', 23), rep('IS', 69))`
- 必需核查：样本列顺序、`grep('GSE16561', colnames(rt))` / `grep('GSE58294', colnames(rt))` 的结果、分组向量与表达矩阵列顺序必须完全一致。

## 核心流程

```r
# 1. 读取合并矩阵并重建分组
rt = read.table('merge.normalzie.txt', header = T, sep = "\t", check.names = F, row.names = 1)
load('GSE16561.Rdata')
group_list1 = c(rep('IS', 39), rep('CT', 24))
load('GSE58294.Rdata')
group_list2 = c(rep('CT', 23), rep('IS', 69))
group_list = factor(c(group_list1, group_list2), levels = c('CT', 'IS'))
exprSet = rt[, c(grep('GSE16561', colnames(rt)), grep('GSE58294', colnames(rt)))]

# 2. limma 差异分析并提取 mitophagy 基因
design = model.matrix(~ group_list)
fit = lmFit(exprSet, design)
fit = eBayes(fit)
allDiff = topTable(fit, adjust = 'fdr', coef = 2, number = Inf, p.value = 1)
gene = read.table('REACTOME_MITOPHAGY.v7.5.1.gmt')
gene = as.data.frame(t(gene))
gene = gene[3:31, ]
alldiff_mito = allDiff[rownames(allDiff) %in% gene, ]
write.csv(alldiff_mito, file = 'alldiff_mito.csv', quote = F)
write.csv(alldiff_mito[alldiff_mito$adj.P.Val < 0.05, ], file = 'alldiff_sig.csv', quote = F)

# 3. 保存建模用表达矩阵
rt = cbind(exprSet[, group_list == 'CT'], exprSet[, group_list == 'IS'])
anno = data.frame(row.names = colnames(rt), group = c(rep('CT', 47), rep('IS', 108)))
save(rt, anno, file = 'key_train_exprSet.Rdata')

# 4. SVM-RFE + 随机森林筛选交集基因
load('key_train_exprSet.Rdata')
rt = rt[rownames(rt) %in% gene, ]
rt = as.data.frame(t(rt))
rt$group = factor(anno$group)
control = rfeControl(functions = caretFuncs, method = "cv", number = 5)
results = rfe(rt[, 1:25], rt[, 26], rfeControl = control, method = "svmRadial")
rfe_gene = predictors(results)[1:10]

rf = randomForest(x = rt[, 1:25], y = rt$group, ntree = 1000)
optionTrees = which.min(rf$err.rate[, 1])
rf2 = randomForest(x = rt[, 1:25], y = rt$group, ntree = optionTrees)
rfGenes = names(sort(importance(rf2)[, "MeanDecreaseGini"], decreasing = TRUE)[1:10])
gene = intersect(rfe_gene, rfGenes)
save(gene, file = 'gene_rfe_rf.Rdata')

# 5. 多因素 logistic 诊断模型
load('gene_rfe_rf.Rdata')
rt = rt[, c(gene, 'group')]
rt$group = ifelse(rt$group == 'CT', 0, 1)
glm = glm(group ~ ., data = rt, family = binomial(link = 'logit'))
pred = predict(glm, rt, type = 'response')
save(as.data.frame(pred), file = 'pred_logistic.Rdata')
```

## 代码解释

- 差异分析：使用 `limma` 比较 `IS` 与 `CT`，再从全量差异结果中抽取 mitophagy 基因。
- 可视化：对 mitophagy 基因绘制热图、火山图、箱线图、相关性热图和散点相关图。
- 建模矩阵：保存 `key_train_exprSet.Rdata`，其中 `rt` 为表达矩阵，`anno` 为样本分组。
- SVM-RFE：使用 `caret::rfe()` 和 5 折交叉验证，从 25 个 mitophagy 基因中筛选前 10 个候选基因。
- 随机森林：用 `randomForest()` 计算基因重要性，取 MeanDecreaseGini 前 10 个基因。
- 特征交集：取 SVM-RFE 和随机森林筛选基因交集，保存为 `gene_rfe_rf.Rdata`。
- logistic 模型：用筛选后的基因建立二分类诊断模型，输出 OR、森林图、预测概率和 ROC。
- 内部验证：用 `boot` 重抽样估计 AUC、敏感度和特异度。
- 模型展示：用 `regplot`/`rms` 生成 nomogram 和校准曲线，用 `rmda`/`ggDCA` 画 DCA。

## 输出解释

- `alldiff_mito.csv`：mitophagy 基因的差异分析结果。
- `alldiff_sig.csv`：FDR < 0.05 的显著 mitophagy 差异基因。
- `key_train_exprSet.Rdata`：后续 day3-day5 复用的建模表达矩阵和分组注释。
- `gene_rfe_rf.Rdata`：SVM-RFE 与随机森林交集特征基因。
- `pred_logistic.Rdata`：logistic 模型预测概率。
- 图形输出：热图、火山图、箱线图、相关性图、随机森林重要性图、森林图、ROC、bootstrap 分布、nomogram、校准曲线、DCA。

## 常见修改

- 换疾病或队列时，先从 `pdata` 自动生成分组，避免手写 `rep()`。
- 换基因集时，动态读取 GMT 的基因列，不要固定 `gene[3:31,]`。
- 若 mitophagy 基因数量不是 25，必须修改 `rt[,1:25]`、`rt[,26]` 这类硬编码列号。
- 诊断模型应区分训练集和外部验证集；不建议在合并全样本上完成筛选、建模和验证后直接报告泛化性能。
- DCA 中 `model0 <- decision_curve(group ~ TOMM40 + ... )` 的基因名是写死的，应改为当前筛选到的 `gene`。
- bootstrap 阈值 `0.523` 来自当前模型，应根据 ROC 阈值重新计算。

## 常见报错

- `undefined columns selected`：基因数量变化后，`rt[,1:25]` 或 `rt[,26]` 不再对应表达和分组列。
- `object 'cor.mtest' not found`：脚本调用 `cor.mtest()`，需确认该函数来自前置代码或自定义函数；否则相关性 P 值计算会失败。
- `confint(glm)` 很慢或报错：logistic 模型可能存在分离、样本量不足或变量共线性。
- `roc()` 报错：预测值或结局编码不是二分类数值/因子。
- `table(b, rt$group)` 维度不完整：某次 bootstrap 预测全为 0 或全为 1，导致敏感度/特异度索引失败。
- `decision_curve()` 报找不到基因：DCA 公式中的硬编码基因未出现在当前模型矩阵。

## 风险检查

- [x] 路径写死：依赖当前工作目录下固定输入/输出文件名
- [x] 变量名写死：`IS`、`CT`、`TOMM40`、`CSNK2B` 等
- [x] 缺包：依赖多个 CRAN/Bioconductor 包，部分包安装成本较高
- [x] 无随机种子：部分步骤有 `set.seed()`，但不是所有重采样和图形步骤都完整控制
- [x] 数据泄漏：特征筛选、建模、ROC、bootstrap 均在同一合并数据上完成，存在乐观偏倚
- [x] 变量类型不匹配：`group` 在因子和 0/1 数值之间切换，需谨慎
- [x] 缺失值未处理：未显式检查表达矩阵、分组和筛选基因缺失值
- [x] 图形代码不可复用：配色、阈值、基因名和列号大量写死

## 相关双链

- [[day1-clear-code-card]]
- [[limma 差异分析]]
- [[SVM-RFE]]
- [[随机森林特征筛选]]
- [[logistic 诊断模型]]
- [[ROC]]
- [[bootstrap 内部验证]]
- [[DCA 决策曲线]]
- [[线粒体自噬]]
