# 课程切片：stroke_mito day2 差异分析、特征筛选与诊断模型

## 元数据

- 课程名：生信作曲家非肿瘤暑期创新发文计划 ultra / stroke_mito
- 视频名：`day2-diff.mp4`
- 原视频路径：`/home/tingtinglv/n_medical/raw/作曲家 非肿瘤 stroke_mito/讲解视频/day2-diff.mp4`
- ASR 转录稿：`/home/tingtinglv/n_medical/outputs/asr/stroke_mito/day2-diff.md`
- 对应代码文件：`/home/tingtinglv/n_medical/raw/作曲家 非肿瘤 stroke_mito/day2_diff.R`
- 参考代码卡片：`/home/tingtinglv/n_medical/outputs/claude/stroke_mito/code-assets/day2-diff-ml-code-card.md`
- 生成日期：2026-05-31
- 质量状态：基于 ASR + 代码卡的课程切片草稿；ASR 术语和模型结果仍需对照视频画面与代码运行二次复核

## 切片总览

| 切片 | 约略时间 | 核心主题 | 对应代码/资料 | 入库状态 |
|---|---:|---|---|---|
| 1 | 00:00-01:40 | day2 目标与去批次矩阵输入 | `merge.normalzie.txt` | 草稿 |
| 2 | 01:40-04:25 | limma 差异分析与 mitophagy 基因提取 | `allDiff`、`REACTOME_MITOPHAGY` | 草稿 |
| 3 | 04:25-05:58 | 热图：CT/IS 顺序与 mitophagy 表达 | `pheatmap`、`anno` | 草稿 |
| 4 | 05:58-07:10 | 火山图与箱线图展示差异基因 | `ggplot2`、`ggpubr` | 草稿 |
| 5 | 07:10-10:05 | mitophagy 基因相关性分析 | `corrplot`/相关性图 | 草稿 |
| 6 | 10:05-11:40 | 诊断建模准备：`key_train_exprSet.Rdata` | `rt`、`anno`、`group` | 草稿 |
| 7 | 11:40-13:20 | SVM-RFE 筛选候选基因 | `caret::rfe()` | 草稿 |
| 8 | 13:20-14:50 | 随机森林筛选与交集基因 | `randomForest`、`gene_rfe_rf.Rdata` | 草稿 |
| 9 | 14:50-16:20 | 多因素 logistic 诊断模型与 ROC | `glm()`、`pROC`、`pred_logistic.Rdata` | 草稿 |
| 10 | 16:20-19:25 | bootstrap 内部验证、AUC、敏感度和特异度 | `boot` | 草稿 |
| 11 | 19:25-20:35 | nomogram 与校准曲线 | `regplot`、`rms` | 草稿 |
| 12 | 20:35-22:40 | DCA 决策曲线与课程总结 | `rmda`、`ggDCA` | 草稿 |

## 切片 1：day2 目标与去批次矩阵输入

- 起止时间戳：约 00:00-01:40
- 核心主题：承接 day1 的多队列整理和 ComBat 去批次结果，进入 mitophagy 差异分析与诊断模型构建。
- 涉及内容：
  - 使用 day1 输出的去批次矩阵 `merge.normalzie.txt`。
  - 重建 `GSE16561` 和 `GSE58294` 的 `CT/IS` 分组。
  - 本节主要回答：mitophagy 相关基因在缺血性卒中中是否有差异，以及是否具有诊断效能。
- 关键词：
  - merge.normalzie.txt
  - 去批次
  - 缺血性卒中
  - mitophagy
  - 诊断模型
- 待核查项：
  - ASR 将 GEO 识别为“基优”。
  - ASR 将“缺血性卒中/缺血性脑卒中”识别为“确认性粗中/确诊素中”等。
  - 文件名 `normalzie` 是脚本原拼写，疑似应为 `normalize`，但课程代码沿用原名。

## 切片 2：limma 差异分析与 mitophagy 基因提取

- 起止时间戳：约 01:40-04:25
- 核心主题：对合并后的表达矩阵做 `IS vs CT` 差异分析，并提取 mitophagy 基因集中的差异结果。
- 涉及内容：
  - `design = model.matrix(~ group_list)`。
  - `limma::lmFit()`、`eBayes()`、`topTable()`。
  - 保存全量差异结果 `allDiff`。
  - 读取 `REACTOME_MITOPHAGY.v7.5.1.gmt`，课程中口述为 29 个基因。
  - 输出 `alldiff_mito.csv` 和 `alldiff_sig.csv`。
  - 如果显著基因少，课程中提到可考虑 nominal `P.Value`，但这属于探索性放宽阈值。
- 关键词：
  - limma
  - allDiff
  - adj.P.Val
  - P.Value
  - REACTOME_MITOPHAGY
  - alldiff_mito
  - alldiff_sig
- 待核查项：
  - `gene[3:31,]` 是硬编码，只适用于当前 GMT 结构。
  - “改用 P.Value”需要明确标注为探索性，不能和 FDR 结果混写。

## 切片 3：热图：CT/IS 顺序与 mitophagy 表达

- 起止时间戳：约 04:25-05:58
- 核心主题：将 CT 样本和 IS 样本按顺序排列后绘制 mitophagy 基因热图。
- 涉及内容：
  - 重新组织表达矩阵列顺序，使 CT 在前、IS 在后。
  - 构造 `anno` 样本注释表。
  - 使用 `pheatmap::pheatmap()` 绘制按行 scale 的表达热图。
  - 课程观察：合并两个数据集后，仍可看到部分 mitophagy 基因在疾病组和对照组间存在表达差异。
- 关键词：
  - pheatmap
  - annotation_col
  - CT
  - IS
  - heatmap
  - TOMM40
- 待核查项：
  - ASR 将 `anno` 识别为“ano/注视文件”。
  - 课程对 TOMM40 下降的解释属于课堂观察和假设，不能直接入长期医学事实。

## 切片 4：火山图与箱线图展示差异基因

- 起止时间戳：约 05:58-07:10
- 核心主题：用火山图和箱线图从不同角度展示 mitophagy 基因差异。
- 涉及内容：
  - 火山图用于展示 logFC 和显著性。
  - 渐变火山图突出部分关键基因，如 ASR 口述中的 TOM40，代码卡中需核对为 `TOMM40`。
  - 箱线图用于比较每个基因在 CT 与 IS 组之间的表达差异。
  - 课程强调哪些基因上调、哪些基因下调。
- 关键词：
  - volcano plot
  - boxplot
  - logFC
  - TOMM40
  - ggplot2
  - ggpubr
- 待核查项：
  - ASR 将“箱线图”识别为“相线图”。
  - 具体基因名需要对照代码和输出表，不能只凭 ASR。

## 切片 5：mitophagy 基因相关性分析

- 起止时间戳：约 07:10-10:05
- 核心主题：分析 mitophagy 基因之间的正相关和负相关关系。
- 涉及内容：
  - 从表达矩阵中提取 mitophagy 基因。
  - 计算基因间相关性。
  - 绘制相关性热图或散点相关图。
  - 课程中提到某些基因之间有明显负相关，但这仍是探索性表达相关。
- 关键词：
  - correlation
  - Spearman/Pearson 需核查
  - corrplot
  - ggcorrplot
  - ggscatterstats
  - mitophagy genes
- 待核查项：
  - 代码卡已标注 `cor.mtest()` 来源不明，需要核查函数定义。
  - 相关性不能写成调控因果。

## 切片 6：诊断建模准备：`key_train_exprSet.Rdata`

- 起止时间戳：约 10:05-11:40
- 核心主题：从可视化转入诊断模型，整理建模矩阵和分组注释。
- 涉及内容：
  - 构造 `key_train_exprSet.Rdata`。
  - `rt` 转置为 sample x gene。
  - 添加最后一列 `group`。
  - 将 `group` 设为 factor，后续模型中 CT/IS 或 0/1 编码需谨慎。
  - 课程提醒：基因数量和列号需要随实际数据调整。
- 关键词：
  - key_train_exprSet.Rdata
  - rt
  - anno
  - group
  - factor
  - CT
  - IS
- 待核查项：
  - ASR 将“表达矩阵”识别为“标大纪证”等。
  - 建模矩阵列号硬编码是 day2 主要复用风险。

## 切片 7：SVM-RFE 筛选候选基因

- 起止时间戳：约 11:40-13:20
- 核心主题：使用 SVM-RFE 从 mitophagy 基因中筛选诊断候选基因。
- 涉及内容：
  - 设置随机种子。
  - `rfeControl(functions = caretFuncs, method = "cv", number = 5)`。
  - `caret::rfe()` 使用 SVM 相关方法筛选变量。
  - 课程中取 top 10 候选基因。
  - 代码示例中使用 `rt[, 1:25]` 和 `rt[, 26]`，需要根据实际交集基因数调整。
- 关键词：
  - SVM-RFE
  - caret
  - rfe
  - cross validation
  - top10
  - feature selection
- 待核查项：
  - ASR 将 SVM-RFE 识别为“CarryBall/IFE”等。
  - 特征筛选和后续评估使用同一数据，存在乐观偏倚。

## 切片 8：随机森林筛选与交集基因

- 起止时间戳：约 13:20-14:50
- 核心主题：用随机森林计算基因重要性，再与 SVM-RFE 结果取交集。
- 涉及内容：
  - `randomForest(x = rt[, 1:25], y = rt$group, ntree = 1000)`。
  - 根据误差选择较优树数后再建 `rf2`。
  - 按 `MeanDecreaseGini` 取 top 10。
  - 与 SVM-RFE top 10 取交集，课程口述留下 8 个基因。
  - 保存 `gene_rfe_rf.Rdata`。
- 关键词：
  - randomForest
  - ntree
  - MeanDecreaseGini
  - top10
  - gene_rfe_rf.Rdata
  - feature intersection
- 待核查项：
  - ASR 将“随机森林”识别为“随机测试/随意森林”。
  - “8 个交集很稳定”属于课程判断，需外部验证或重采样结果支撑。

## 切片 9：多因素 logistic 诊断模型与 ROC

- 起止时间戳：约 14:50-16:20
- 核心主题：用筛选出的交集基因建立多因素 logistic 诊断模型，并计算预测概率和 ROC。
- 涉及内容：
  - 载入 `gene_rfe_rf.Rdata`。
  - 使用筛选基因加 `group` 组成建模数据。
  - 将 CT 编码为 0、IS 编码为 1。
  - `glm(group ~ ., family = binomial(link = 'logit'))`。
  - 提取 OR 值并绘制森林图。
  - `predict(glm, rt, type = 'response')` 得到预测概率。
  - 保存 `pred_logistic.Rdata`。
  - 用 ROC/AUC 评估模型。
- 关键词：
  - logistic regression
  - glm
  - OR
  - forest plot
  - predict
  - pROC
  - ROC
  - AUC
  - pred_logistic.Rdata
- 待核查项：
  - ASR 将“logistic 回归”识别为“逻辑复归”。
  - 当前 ROC 是在建模同一数据上评估，不能当成泛化性能。

## 切片 10：bootstrap 内部验证、AUC、敏感度和特异度

- 起止时间戳：约 16:20-19:25
- 核心主题：用 bootstrap 重抽样做内部验证，估计模型 AUC、敏感度和特异度的分布或置信区间。
- 涉及内容：
  - 课程说明：如果没有额外队列，可以用 bootstrap 做内部验证；如果有第三个或更多数据集，应考虑外部验证。
  - `boot` 包进行有放回重抽样。
  - 每次重抽样重新建模、预测并计算 ROC/AUC。
  - 计算 AUC 平均值和置信区间。
  - 同理计算敏感度、特异度。
- 关键词：
  - bootstrap
  - boot
  - internal validation
  - external validation
  - AUC
  - sensitivity
  - specificity
  - confidence interval
- 待核查项：
  - ASR 将 ROC 识别为“rock”，将 bootstrap 识别为“或者Strap/重重量/重重样”。
  - bootstrap 内部验证不能替代独立外部验证。
  - 阈值如 `0.523` 需核查来源。

## 切片 11：nomogram 与校准曲线

- 起止时间戳：约 19:25-20:35
- 核心主题：用列线图展示模型中每个基因的得分贡献，并用校准曲线评估预测概率与实际结局的一致性。
- 涉及内容：
  - `regplot` 绘制 nomogram/列线图。
  - 课程用单个样本示例展示 probability。
  - `rms` 相关代码绘制校准曲线。
  - 校准曲线用于评估模型经过重抽样后是否稳定。
- 关键词：
  - nomogram
  - regplot
  - probability
  - calibration curve
  - rms
- 待核查项：
  - ASR 将 nomogram 识别为“normal gram”。
  - 单个样本示例不能扩展为模型整体临床结论。

## 切片 12：DCA 决策曲线与课程总结

- 起止时间戳：约 20:35-22:40
- 核心主题：用 DCA 比较整体模型与单基因模型的临床决策净获益，并总结 day2 的定位。
- 涉及内容：
  - `rmda` / `ggDCA` 绘制 decision curve analysis。
  - 课程示例比较整体模型、单个基因和 treat-all/treat-none。
  - 课程提醒 DCA 公式里的基因名需要跟随当前筛选结果修改。
  - 总结：day2 并不是为了建立非常高效的最终模型，而是为了说明 mitophagy 相关基因在缺血性卒中数据中的潜在作用。
- 关键词：
  - DCA
  - decision curve analysis
  - net benefit
  - rmda
  - ggDCA
  - clinical decision
- 待核查项：
  - DCA 中硬编码基因名必须跟随 `gene_rfe_rf.Rdata` 更新。
  - “改善临床决策有重要作用”不能直接入库；当前只能作为课程解释或探索性建模观察。

## 推荐分派

- `08-quality-control-agent`：核查 day2 ASR 术语、模型名、函数名和时间戳。
- `05-code-assets-agent`：将 day2 建模脚本拆成可复用模板，移除硬编码列号、基因名和阈值。
- `11-machine-learning-agent`：评估 SVM-RFE、随机森林、logistic、ROC/bootstrap/DCA 的数据泄漏和验证策略。

## 入库结论

- 是否允许进入长期 `wiki/`：暂不允许。
- 原因：
  - day2 ASR 中仍有明显术语误识别。
  - day2 代码尚未在当前环境实际运行验证。
  - 特征筛选、建模和评估使用同一合并数据，存在乐观偏倚。
  - 课程中的机制解释和临床决策表述需要标注为探索性，不能写成医学事实。
- 下一步：
  - 完成 day2 ASR 术语 QC。
  - 对 `day2_diff.R` 关键输出做运行验证或记录已有输出文件尺寸。
  - 将 day2 拆成“差异分析与可视化”“特征筛选”“诊断模型与验证”三个长期知识卡候选。
