# 术语核查报告：stroke_mito day2 ASR

## 对象

- 转录稿：`/home/tingtinglv/n_medical/outputs/asr/stroke_mito/day2-diff.md`
- 原视频：`/home/tingtinglv/n_medical/raw/作曲家 非肿瘤 stroke_mito/讲解视频/day2-diff.mp4`
- 代码文件：`/home/tingtinglv/n_medical/raw/作曲家 非肿瘤 stroke_mito/day2_diff.R`
- 代码卡片：`/home/tingtinglv/n_medical/outputs/claude/stroke_mito/code-assets/day2-diff-ml-code-card.md`
- 代码 QC：`/home/tingtinglv/n_medical/outputs/claude/stroke_mito/qc/day2-code-qc-report.md`
- 检查日期：2026-05-31
- 检查 Agent：n_medical ASR 质控流程

## 总体判断

- day2 转录稿可用于理解课程主线：基于 day1 去批次后的 GEO 合并表达矩阵，围绕 mitophagy 基因集做 `limma` 差异分析、热图/火山图/箱线图/相关性图、SVM-RFE 与 randomForest 特征筛选、logistic 诊断模型、ROC、bootstrap、nomogram、calibration 和 DCA。
- 不能直接进入长期 `wiki/`。原因是 ASR 对缺血性卒中、mitophagy/线粒体自噬、`allDiff`、图形类型、机器学习方法和模型评估术语存在多处误识别。
- 本报告只核查 ASR 术语，不校正原始转录稿，不写入 wiki。

## 高频误识别词表

| ASR 文本 | 建议修正 | 置信度/风险 | 是否可入库 | 说明 |
|---|---|---|---|---|
| 基优的数据 | GEO 数据 | 高置信 / 中风险 | 可作为术语修正入库 | day2 继续使用 GEO 队列 |
| 确认性粗中、確診素中、疾病素、脑中、脑组中、初中 | 缺血性卒中 / 脑卒中 / IS 组 | 高置信 / 高风险 | 可作为术语修正入库 | 课程疾病主题为 ischemic stroke |
| 去P字后的矩阵 | 去批次后的矩阵 / `merge.normalzie.txt` | 高置信 / 高风险 | 可作为术语修正入库 | day1 ComBat 后输出文件 |
| expertset、train x% | `exprSet` / `key_train_exprSet.Rdata` | 高置信 / 高风险 | 可作为术语修正入库 | 表达矩阵和关键训练矩阵对象 |
| ano、Anno、注视文件、注视稳 | `anno` / annotation / 样本注释 | 高置信 / 中风险 | 可作为术语修正入库 | 样本分组注释 |
| Authif、Odif Mito | `allDiff` / `alldiff_mito` | 高置信 / 高风险 | 可作为术语修正入库 | `limma::topTable()` 和 mitophagy 差异结果 |
| 线粒体自视、线理体字式、先离体姿势、心理姿势、线理体姿势 | 线粒体自噬 / mitophagy | 高置信 / 高风险 | 可作为术语修正入库 | day2 主基因集 |
| Tom40、Tom20 | TOMM40、TOMM20 | 高置信 / 中风险 | 可作为术语修正入库 | mitophagy 相关基因名 |
| 相线图 | 箱线图 | 高置信 / 中风险 | 可作为术语修正入库 | 代码中为 `ggpubr::ggboxplot()` |
| CSB | CSV | 高置信 / 低风险 | 可作为术语修正入库 | `read.csv('alldiff_sig.csv')` |
| CarryBall | caret / SVM-RFE | 中置信 / 高风险 | 暂不入库 | ASR 先误识别，后文讲师修正为 SVM-RFE |
| RFE的直线连机 | SVM-RFE 的递归特征消除 | 中置信 / 高风险 | 暂不入库 | 需按代码卡统一为 SVM-RFE |
| 随意森林、随机测试 | 随机森林 / randomForest | 高置信 / 高风险 | 可作为术语修正入库 | 特征筛选方法 |
| 上选变量、相续变量 | 筛选变量 / 递归特征消除 | 中置信 / 中风险 | 暂不入库 | 语义需结合代码说明 |
| 取消级 | 取交集 | 高置信 / 中风险 | 可作为术语修正入库 | `intersect(rfe_gene, rfGenes)` |
| 逻辑复归 | logistic 回归 / 逻辑回归 | 高置信 / 中风险 | 可作为术语修正入库 | 多因素诊断模型 |
| 三菱图 | 森林图 | 高置信 / 中风险 | 可作为术语修正入库 | `forestploter::forest()` |
| rock、rock曲线 | ROC 曲线 | 高置信 / 高风险 | 可作为术语修正入库 | `pROC::plot.roc()` |
| Strap、不过在内部验证 | bootstrap 内部验证 | 高置信 / 高风险 | 可作为术语修正入库 | `boot` 重抽样 |
| 重重要、重重量、重重样、重充药 | 重抽样 / bootstrap 重抽样 | 高置信 / 中风险 | 可作为术语修正入库 | 有放回抽样 |
| normal gram | nomogram / 列线图 | 高置信 / 中风险 | 可作为术语修正入库 | `regplot()` |
| 校准曲线经过重充药 | calibration curve / bootstrap 后校准曲线 | 中置信 / 中风险 | 暂不入库 | 需谨慎解释模型校准 |
| 阴影参 | 单基因模型 / 对照参考曲线 | 低置信 / 中风险 | 不可 | 需对照视频画面确认 |

## 时间戳核查明细

| 来源时间戳 | ASR 误识别 | 建议替换 | 置信度/风险 | 是否可入库 | 依据 |
|---|---|---|---|---|---|
| 00:00:13.670 - 00:00:17.670 | 基优的数据 | GEO 数据 | 高置信 / 中风险 | 可 | day1/day2 均基于 GEO 数据集 |
| 00:00:44.670 - 00:00:49.670 | 确认性粗中 | 缺血性卒中 | 高置信 / 高风险 | 可 | 课程主题为 ischemic stroke |
| 00:00:49.670 - 00:00:52.670 | 线粒体自视的基因集 | 线粒体自噬 / mitophagy 基因集 | 高置信 / 高风险 | 可 | 代码使用 `REACTOME_MITOPHAGY.v7.5.1.gmt` |
| 00:00:57.670 - 00:00:59.970 | 确诊素中 | 缺血性卒中 | 高置信 / 高风险 | 可 | 疾病状态预测语境 |
| 00:01:04.360 - 00:01:11.550 | 去P字后的矩阵 | 去批次后的矩阵 / `merge.normalzie.txt` | 高置信 / 高风险 | 可 | day2 输入为 day1 ComBat 输出 |
| 00:01:32.190 - 00:01:37.950 | 分子信息39 24 | 分组信息：39 个 IS、24 个 CT | 高置信 / 高风险 | 可 | 代码：`group_list1=c(rep('IS',39),rep('CT',24))` |
| 00:01:37.950 - 00:01:40.750 | 先 control后 control | 先 CT 后 IS | 中置信 / 高风险 | 暂不入库 | 代码：`group_list2=c(rep('CT',23),rep('IS',69))` |
| 00:01:51.870 - 00:01:55.390 | ct后面是is | CT 后面是 IS | 高置信 / 中风险 | 可 | factor levels 为 `c('CT','IS')` |
| 00:02:02.920 - 00:02:07.360 | merge norm | `merge.normalzie.txt` / normalized merged matrix | 中置信 / 中风险 | 暂不入库 | 文件名需保留脚本拼写 |
| 00:02:36.800 - 00:02:41.320 | expertset | `exprSet` | 高置信 / 高风险 | 可 | 代码对象名 |
| 00:03:03.560 - 00:03:05.000 | Library我们拎把包 | `library(limma)` 加载 limma 包 | 中置信 / 中风险 | 暂不入库 | 随后进行差异分析，代码明确为 limma |
| 00:03:08.080 - 00:03:10.680 | Authif | `allDiff` | 高置信 / 高风险 | 可 | 代码：`allDiff=topTable(...)` |
| 00:03:10.680 - 00:03:18.200 | 线理体字式 | 线粒体自噬 / mitophagy | 高置信 / 高风险 | 可 | 主基因集 |
| 00:03:26.800 - 00:03:30.960 | 先离体姿势 | 线粒体自噬 | 高置信 / 高风险 | 可 | mitophagy 语境 |
| 00:03:30.960 - 00:03:34.120 | Odif Mito | `alldiff_mito` | 高置信 / 高风险 | 可 | 代码：`alldiff_mito=allDiff[...]` |
| 00:03:39.560 - 00:03:42.400 | Logfc | `logFC` | 高置信 / 中风险 | 可 | limma 差异结果列 |
| 00:03:44.560 - 00:03:47.760 | pvalue | p value / `P.Value` 或 `adj.P.Val` | 中置信 / 中风险 | 暂不入库 | 需区分原始 p 与 FDR |
| 00:03:47.760 - 00:03:52.320 | Tom40、Tom20 | TOMM40、TOMM20 | 高置信 / 中风险 | 可 | 基因名应统一大写 symbol |
| 00:04:03.200 - 00:04:06.720 | p调整后p值-0.05 | FDR 校正后 p 值 < 0.05 | 高置信 / 中风险 | 可 | 代码：`adj.P.Val < 0.05` |
| 00:04:18.640 - 00:04:21.200 | adjust pvalue,-0.05 | adjusted p value < 0.05 | 高置信 / 中风险 | 可 | 阈值表达需校正 |
| 00:04:26.880 - 00:04:29.520 | 热图 | 热图 / heatmap | 高置信 / 低风险 | 可 | `pheatmap::pheatmap()` |
| 00:04:40.320 - 00:04:43.360 | 肯确...rs | CT 在前，IS 在后 | 中置信 / 高风险 | 暂不入库 | ASR 对组别明显不稳 |
| 00:04:49.360 - 00:04:55.680 | ano / 注视文件 | `anno` / annotation / 样本注释 | 高置信 / 中风险 | 可 | 代码：`anno=data.frame(...)` |
| 00:04:55.680 - 00:04:59.960 | CT47RS10 | CT 47、IS 108 | 高置信 / 高风险 | 可 | 代码：`rep('CT',47), rep('IS',108)` |
| 00:05:15.110 - 00:05:20.110 | Mito里面的基因 | mitophagy 基因集中的基因 | 高置信 / 中风险 | 可 | `REACTOME_MITOPHAGY` |
| 00:05:31.110 - 00:05:35.710 | 数学 / 差异经营 | 数据集 / 差异基因 | 高置信 / 中风险 | 可 | day1 高频误识别延续 |
| 00:05:45.410 - 00:05:47.410 | 心理姿势的下降 | 线粒体自噬下降 | 高置信 / 高风险 | 可 | 机制推测语境 |
| 00:05:50.910 - 00:05:54.610 | 脑组中 | 脑卒中 | 高置信 / 高风险 | 可 | 疾病术语 |
| 00:05:57.310 - 00:05:58.910 | 火山图 | 火山图 / volcano plot | 高置信 / 低风险 | 可 | `ggplot(alldiff_mito, aes(logFC,...))` |
| 00:06:20.390 - 00:06:26.270 | 相线图 | 箱线图 / boxplot | 高置信 / 中风险 | 可 | 代码：`ggboxplot()` |
| 00:06:38.470 - 00:06:41.510 | 相线图 | 箱线图 / boxplot | 高置信 / 中风险 | 可 | 同上 |
| 00:07:21.500 - 00:07:28.500 | 行名是13000，列名/列数155 | 约 13,000 个基因、155 个样本 | 中置信 / 中风险 | 暂不入库 | 需以实际运行维度为准 |
| 00:07:31.380 - 00:07:35.220 | 干净的数据机 | 干净的数据集 / 训练表达矩阵 | 高置信 / 中风险 | 可 | `key_train_exprSet.Rdata` |
| 00:07:38.540 - 00:07:42.740 | ano / ctis | `anno`，CT/IS 分组 | 高置信 / 中风险 | 可 | 样本注释 |
| 00:07:49.340 - 00:07:52.580 | train x% | `key_train_exprSet.Rdata` / training exprSet | 高置信 / 高风险 | 可 | 后续 day3-day5 上游文件 |
| 00:08:00.000 - 00:08:04.160 | 转制 | 转置 | 高置信 / 中风险 | 可 | 相关性分析前转置表达矩阵 |
| 00:08:19.480 - 00:08:22.320 | 所有药门 | 所有样本 | 高置信 / 中风险 | 可 | all samples |
| 00:08:28.200 - 00:08:29.520 | 疾病素 | 疾病组 / IS 组 | 高置信 / 中风险 | 可 | 分组子集 |
| 00:09:11.600 - 00:09:14.640 | CSB | CSV | 高置信 / 低风险 | 可 | `read.csv('alldiff_sig.csv')` |
| 00:09:54.340 - 00:09:59.540 | 脑中 / 线理体姿势 | 脑卒中 / 线粒体自噬 | 高置信 / 高风险 | 可 | 相关性解释语境 |
| 00:10:10.620 - 00:10:16.620 | 脑中有一个诊断的效能 | 对脑卒中有诊断效能 | 高置信 / 高风险 | 可 | 建模部分主题 |
| 00:10:23.620 - 00:10:27.620 | 标大纪证 | 表达矩阵 | 中置信 / 中风险 | 暂不入库 | ASR 不稳，语义来自 `rt` |
| 00:10:31.980 - 00:10:42.740 | CarryBall | caret / SVM-RFE | 中置信 / 高风险 | 暂不入库 | 讲师随后修正为 SVM-RFE |
| 00:10:43.340 - 00:10:47.460 | SVMRFE | SVM-RFE | 高置信 / 中风险 | 可 | `caret::rfe(... method="svmRadial")` |
| 00:10:47.460 - 00:10:51.020 | RFE的直线连机 / 上选变量 | RFE 递归特征消除 / 筛选变量 | 中置信 / 高风险 | 暂不入库 | 需用代码卡规范表述 |
| 00:10:51.460 - 00:10:58.260 | Random Forest / 随意森林 | randomForest / 随机森林 | 高置信 / 高风险 | 可 | `randomForest()` |
| 00:11:36.240 - 00:11:41.120 | SVM RFE | SVM-RFE | 高置信 / 中风险 | 可 | 特征筛选方法 |
| 00:12:07.440 - 00:12:09.120 | 不敢参数 | 不改参数 | 中置信 / 中风险 | 暂不入库 | 语义为需根据基因数改列号 |
| 00:12:09.640 - 00:12:12.000 | 最后一列是CT | 最后一列是 group | 高置信 / 高风险 | 可 | 代码：`rt[,26]` 为分组 |
| 00:13:12.800 - 00:13:16.400 | IFE算法 | RFE 算法 | 高置信 / 中风险 | 可 | SVM-RFE 上下文 |
| 00:13:22.670 - 00:13:26.750 | 随机森林上选变量 | 随机森林筛选变量 | 高置信 / 中风险 | 可 | 特征筛选 |
| 00:14:00.020 - 00:14:10.380 | 最好的数 / 44颗 / RF2 | 最优树数 / 44 棵树 / `rf2` | 高置信 / 中风险 | 可 | `optionTrees=which.min(...)` |
| 00:14:26.130 - 00:14:29.010 | 取消级 | 取交集 | 高置信 / 中风险 | 可 | `intersect(rfe_gene, rfGenes)` |
| 00:14:39.700 - 00:14:44.340 | 随机测试 | 随机森林 | 高置信 / 高风险 | 可 | 与 RFE 取交集 |
| 00:14:46.340 - 00:14:51.060 | 多因素的回归 | 多因素 logistic 回归 | 高置信 / 中风险 | 可 | 代码：`glm(... family=binomial)` |
| 00:15:10.040 - 00:15:17.400 | group变ct / ctrl为0 | 将 CT/control 编码为 0，IS 编码为 1 | 高置信 / 中风险 | 可 | 代码：`ifelse(rt$group=='CT',0,1)` |
| 00:15:29.040 - 00:15:35.480 | 三菱图 / 逻辑复归 | 森林图 / logistic 回归 | 高置信 / 中风险 | 可 | `forestploter` 和 `glm` |
| 00:15:40.200 - 00:15:42.400 | OR值 笔质笔 | OR 值 / odds ratio | 中置信 / 中风险 | 暂不入库 | 需人工确认原话 |
| 00:15:53.190 - 00:15:56.470 | 八个流太的基因 | 8 个筛选得到的基因 | 中置信 / 中风险 | 暂不入库 | ASR 不稳 |
| 00:16:24.560 - 00:16:26.240 | Strap | bootstrap | 高置信 / 高风险 | 可 | 内部验证方法 |
| 00:16:34.800 - 00:16:38.300 | predict GOM | `predict(glm, ...)` | 高置信 / 高风险 | 可 | logistic 模型预测 |
| 00:16:57.100 - 00:16:59.800 | bootstrap 内部验证 | bootstrap 内部验证 | 高置信 / 中风险 | 可 | `boot` 包 |
| 00:17:04.480 - 00:17:13.800 | 重重要 / 有重复的放回 | bootstrap 重抽样 / 有放回抽样 | 高置信 / 中风险 | 可 | bootstrap 原理 |
| 00:17:13.800 - 00:17:20.800 | rock | ROC | 高置信 / 高风险 | 可 | `roc()` / `plot.roc()` |
| 00:17:21.240 - 00:17:26.000 | library boot包 / boot | `library(boot)` / bootstrap | 高置信 / 中风险 | 可 | R 包和方法 |
| 00:17:33.620 - 00:17:43.620 | rock曲线 / 重复1400的rock | ROC 曲线 / 重复抽样后的 ROC | 高置信 / 高风险 | 可 | bootstrap ROC 图 |
| 00:18:10.240 - 00:18:11.840 | 初中 | 卒中 | 高置信 / 高风险 | 可 | 研究主题 |
| 00:18:24.560 - 00:18:36.880 | AUC 平均值 / 可信区间 | AUC 均值 / 置信区间 | 高置信 / 中风险 | 可 | bootstrap 输出 |
| 00:18:38.880 - 00:18:52.800 | 灵敏度特异度 bootstrap 可信区间 | sensitivity/specificity bootstrap CI | 高置信 / 中风险 | 可 | 代码分别 boot sensitivity 和 specificity |
| 00:18:56.400 - 00:19:05.000 | 重重样 / 重重量 | 重抽样 | 高置信 / 中风险 | 可 | boot 重抽样 |
| 00:19:28.500 - 00:19:34.700 | 列线图 / regplot | nomogram / `regplot` | 高置信 / 中风险 | 可 | 模型展示 |
| 00:20:07.000 - 00:20:12.090 | normal gram | nomogram | 高置信 / 中风险 | 可 | 列线图英文术语 |
| 00:20:16.740 - 00:20:29.860 | 校准曲线 / 重充药 | calibration curve / bootstrap 校准 | 中置信 / 中风险 | 暂不入库 | 需规范为 `rms::calibrate()` |
| 00:20:33.370 - 00:20:43.630 | DCA 的决策曲线 | DCA / decision curve analysis | 高置信 / 中风险 | 可 | `rmda::decision_curve()` |
| 00:20:53.630 - 00:20:56.630 | 阴影参 | 单基因参考模型 | 低置信 / 中风险 | 不可 | 需视频画面确认 |
| 00:21:17.540 - 00:21:22.220 | tom40,tom20,m4,22 | TOMM40、TOMM20、MFN2、TOMM22 | 中置信 / 中风险 | 暂不入库 | 需对照 DCA 公式和当前筛选基因 |
| 00:21:55.860 - 00:21:58.860 | all, group | 全模型 / group 结局 | 中置信 / 中风险 | 暂不入库 | DCA 图例需对照代码 |

## 关键术语清单

- GEO
- GSE16561
- GSE58294
- `merge.normalzie.txt`
- ComBat 去批次
- CT / control
- IS / ischemic stroke / 缺血性卒中
- `exprSet`
- `anno`
- `group_list`
- `limma`
- `lmFit`
- `eBayes`
- `topTable`
- `allDiff`
- `alldiff_mito`
- `alldiff_sig`
- FDR / `adj.P.Val`
- `logFC`
- mitophagy / 线粒体自噬
- `REACTOME_MITOPHAGY.v7.5.1.gmt`
- TOMM40
- TOMM20
- MFN1
- MFN2
- CSNK2B
- PINK1
- 热图 / heatmap / `pheatmap`
- 火山图 / volcano plot
- 箱线图 / boxplot / `ggboxplot`
- 相关性图 / `corrplot` / `ggcorrplot`
- `key_train_exprSet.Rdata`
- SVM-RFE
- `caret::rfe`
- `svmRadial`
- randomForest / 随机森林
- MeanDecreaseGini
- logistic 回归 / `glm`
- OR / odds ratio
- 森林图 / forest plot
- ROC
- AUC
- bootstrap
- sensitivity / 灵敏度
- specificity / 特异度
- nomogram / 列线图
- `regplot`
- calibration curve / 校准曲线
- DCA / decision curve analysis
- `rmda`
- `ggDCA`

## 可用内容

- day2 课程流程可用：读取去批次合并矩阵，重建 CT/IS 分组，用 `limma` 做差异分析，提取 mitophagy 基因结果，再做图形展示和诊断建模。
- 关键文件名可用但需统一拼写：`merge.normalzie.txt`、`key_train_exprSet.Rdata`、`gene_rfe_rf.Rdata`、`pred_logistic.Rdata`。
- 方法术语可用但需按代码卡统一：`limma`、`allDiff`、SVM-RFE、randomForest、logistic、ROC、bootstrap、nomogram、calibration、DCA。
- 教学中的“内部验证/外部验证”讨论可作为课程观点保留，但需要结合 day2 QC 中的数据泄漏风险一起解释。

## 不可直接入库内容

- ASR 中所有英文包名、对象名、函数名、文件名、基因名，未校正前不可入库。
- “TOMM40 下降导致残留物清除不足”等机制性表述只能作为课程推测，不能作为长期医学事实入库。
- ROC/AUC、灵敏度、特异度、bootstrap 置信区间、DCA 临床获益等数值结论，需以实际运行结果为准。
- 当前模型相关内容存在同一合并数据中筛选、建模和评估的乐观偏倚；不能写成稳定泛化性能。

## 入库结论

- 是否允许进入长期 `wiki/`：暂不允许。
- 当前建议位置：保留在 `outputs/asr/` 与 `outputs/claude/stroke_mito/transcripts/`，作为 day2 ASR 术语核查材料。
- 下一步建议：
  - 用 `day2_diff.R` 校对所有对象名、包名、函数名和输出文件名。
  - 生成 day2 课程切片前，先统一“差异分析”“可视化”“特征筛选”“诊断模型”“模型评估”五类术语。
  - 在后续学习卡片中明确区分课程讲解、代码事实、统计验证和医学机制推测。
