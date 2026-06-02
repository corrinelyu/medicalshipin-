# 术语核查报告：stroke_mito day4 ASR

## 对象

- ASR 文本：`outputs/asr/stroke_mito/day4_cluster.md`
- 代码文件：`raw/作曲家 非肿瘤 stroke_mito/day4_cluster.R`
- 代码卡：`outputs/claude/stroke_mito/code-assets/day4-cluster-code-card.md`
- 代码 QC：`outputs/claude/stroke_mito/qc/day4-cluster-code-qc-report.md`
- 核查日期：2026-06-02
- 核查范围：仅核查 day4 ASR 术语与代码语义对应关系，不写入 wiki，不修改课程切片或项目状态文件。

## 总体判断

day4 ASR 可用于理解课程主线：基于缺血性卒中 IS 样本的 mitophagy 相关基因表达，使用 `ConsensusClusterPlus` 做共识聚类，生成 `cluster.txt`，再结合临床信息、诊断模型概率、免疫浸润和炎症因子进行分型解释。

但该文本不能直接入库。主要原因是 ASR 对线粒体自噬、聚类、样本对象、临床字段、热图和免疫术语存在高频误识别；同时课程口述中 K=2 与 K=3、样本数和基因数的表述与代码固定参数 `clusterNum=3`、`gene[3:31]` 等存在需要核对的点。所有分型解释、临床差异、免疫差异和炎症因子趋势均应标为课程解读或待运行验证结果。

## 高频误识别词表

| ASR 文本 | 建议修正 | 置信度/风险 | 是否可入库 | 说明 |
|---|---|---|---|---|
| 数语机、数据机、key 数据机 | 数据集；`key_train_exprSet.Rdata` | 高置信，中风险 | 否，需替换后入库 | 代码直接 `load('key_train_exprSet.Rdata')`，该对象是上游表达矩阵依赖。 |
| 线立体自视、线立体自式、线理体姿势 | 线粒体自噬；mitophagy | 高置信，中风险 | 否，需替换后入库 | day4 聚类核心生物学主题是 mitophagy。 |
| 剧类、一致性剧类 | 聚类；共识聚类；`ConsensusClusterPlus` | 高置信，中风险 | 否，需替换后入库 | 代码使用 `library(ConsensusClusterPlus)` 和 `ConsensusClusterPlus(...)`。 |
| 两行、三行、两星、三星、classed、Client3 | Cluster 1/2/3；K=2/K=3；分型 | 中到高置信，高风险 | 否 | ASR 将 cluster、class 和 K 值误转为“行/星/Client”。K=2 与 K=3 叙述需结合代码核对。 |
| kiosk | `calcICL`；ICL 共识评分 | 中置信，中风险 | 否 | 语音对应 `calcICL(results, title='icl')` 的可能性较高。 |
| final cluster | `final_cluster/` | 高置信，低风险 | 可作为路径术语入库 | 代码中 `title='final_cluster'`。 |
| cluster 输出、分型结果文件 | `cluster.txt` | 高置信，中风险 | 可作为文件术语入库 | 代码生成 `cluster.txt`，后续箱线图和注释依赖该文件。 |
| Hitmap、热图 | heatmap；`pheatmap` | 高置信，低风险 | 可入库 | 代码用 `pheatmap::pheatmap(...)` 绘制聚类和临床注释热图。 |
| 最激烈的进来 16561 | 加载 `GSE16561.Rdata` | 中置信，中风险 | 否，需替换后入库 | ASR 对“加载/读入 GSE16561”误识别。 |
| pdata2 | `GSE58294.Rdata` 的 `pdata2` 临床信息 | 高置信，中风险 | 可入库 | 代码加载 `GSE58294.Rdata` 后提取 `pdata2`。 |
| 初中后时间、数中后时间 | 卒中后时间；`Time_after_stroke`；`time after stroke (h):ch1` | 高置信，中风险 | 否，需替换后入库 | “初中/数中”应为“卒中”。 |
| iN、iNode、ino、annual | `anno` | 中置信，中风险 | 否 | 多处 ASR 将注释表对象 `anno` 误识别为近音词。 |
| ronames、cognames、call names | `rownames`；`colnames` | 高置信，低风险 | 否，需替换后入库 | R 基础函数名误识别。 |
| 概率、患病概率 | `Probability`；来自 `pred_logistic.Rdata` 中 `pred_df$pred` | 高置信，中风险 | 可入库但需注明来源 | 代码加载 `pred_logistic.Rdata` 并写入 `anno$Probability`。 |
| 相线图 | 箱线图 | 高置信，低风险 | 否，需替换后入库 | 后续基因、年龄、概率和免疫差异多用 boxplot。 |
| mcb counter | `MCPcounter` | 高置信，中风险 | 否，需替换后入库 | day4 后段复用免疫浸润结果或列。 |
| 颜真因子 | 炎症因子 | 中置信，中风险 | 否，需替换后入库 | 与 `BIOCARTA_INFLAM_PATHWAY` 炎症基因集部分对应。 |

## 时间戳核查明细

| 来源时间戳 | ASR 误识别 | 建议替换 | 置信度/风险 | 是否可入库 | 依据 |
|---|---|---|---|---|---|
| 00:00:09.240-00:00:12.840 | 数语机 | 数据集 | 高置信，低风险 | 否，需替换 | 语境为课程数据准备。 |
| 00:00:18.040-00:00:21.840 | 线立体自视 | 线粒体自噬；mitophagy | 高置信，中风险 | 否 | 与 day4 主题和 GMT 文件 `REACTOME_MITOPHAGY` 一致。 |
| 00:00:27.840-00:00:32.120 | 线立体自式 | 线粒体自噬 | 高置信，中风险 | 否 | 同上。 |
| 00:00:35.840-00:00:40.640 | 线立体自式相关基因能否把病人分成亚群 | 线粒体自噬相关基因能否对患者分型 | 高置信，中风险 | 可改写后入库 | 对应共识聚类研究问题。 |
| 00:00:40.640-00:00:47.840 | 数据机、key 数据机 | `key_train_exprSet.Rdata` | 高置信，中风险 | 否，需替换 | 代码首段加载该 Rdata。 |
| 00:00:50.840-00:00:53.840 | ano | `anno` | 高置信，低风险 | 否，需替换 | 代码用 `anno$group=='IS'` 筛样本。 |
| 00:00:53.840-00:01:00.000 | short；接受这个病人的意志 | 筛选；只保留 IS 样本 | 中置信，高风险 | 否 | 代码 `rt=rt[,anno$group=='IS']`，口述需谨慎改写。 |
| 00:01:04.800-00:01:08.280 | classed 1、class 2 | Cluster 1、Cluster 2 | 高置信，中风险 | 否，需替换 | 聚类分型语境。 |
| 00:01:11.920-00:01:19.880 | TOM20 高、TOM70 高、mfn 高、ubc 高 | TOMM20、可能为 TOMM70、MFN、UBC 等 mitophagy 基因表达模式 | 中置信，高风险 | 否 | 基因名需以代码实际 gene 列表和运行结果为准。 |
| 00:01:26.920-00:01:29.600 | 分形 | 分型 | 高置信，低风险 | 否，需替换 | 研究语境为患者亚型。 |
| 00:01:29.600-00:01:35.100 | 线理体姿势 | 线粒体自噬 | 高置信，中风险 | 否 | 与 mitophagy 主题一致。 |
| 00:01:45.100-00:01:51.100 | 剧类；一致性剧类的包 | 聚类；共识聚类包 `ConsensusClusterPlus` | 高置信，中风险 | 否，需替换 | 代码加载 `ConsensusClusterPlus`。 |
| 00:01:54.100-00:01:56.600 | 25 个基因的 155 个样本 | mitophagy 基因表达矩阵和 IS 样本 | 中置信，高风险 | 否 | 样本数和基因数需以实际运行维度为准，代码还存在 `gene[3:31]` 硬编码。 |
| 00:02:00.180-00:02:10.180 | 一定要提取疾病组 | 只保留 IS/缺血性卒中样本 | 高置信，中风险 | 可改写后入库 | 对应 `anno$group=='IS'`。 |
| 00:02:11.180-00:02:17.180 | 最大剧列数是 10；cluster | 最大聚类数 `maxK=10` | 高置信，低风险 | 可入库 | 代码 `maxK=10`。 |
| 00:02:19.180-00:02:24.180 | final cluster | `final_cluster/` 输出目录 | 高置信，低风险 | 可入库 | `ConsensusClusterPlus(..., title='final_cluster')`。 |
| 00:02:24.180-00:02:37.980 | 两行、三星、两星 | K=2、K=3 聚类结果 | 中置信，高风险 | 否 | ASR 将 K 值与 cluster 数误识别，且课程选择需结合 `clusterNum=3`。 |
| 00:02:39.780-00:02:56.180 | kiosk | `calcICL`；ICL 结果 | 中置信，中风险 | 否 | 代码在 `calscore/` 中调用 `calcICL(...)`。 |
| 00:03:00.000-00:03:07.880 | 第二型为例；2 改成 3 | `clusterNum=3`，选择 3 类结果 | 中置信，高风险 | 否 | 代码固定 `clusterNum=3`，口述 K=2/K=3 过程需注明不一致。 |
| 00:03:23.880-00:03:30.060 | 热图 | `pheatmap` 聚类热图 | 高置信，低风险 | 可入库 | 代码 `pheatmap::pheatmap(...)`。 |
| 00:03:38.160-00:03:43.700 | 两群、三行 | 两类/三类；Cluster 分组 | 中置信，高风险 | 否 | 需按 `cluster.txt` 和 `clusterNum=3` 统一。 |
| 00:04:14.070-00:04:29.710 | 三行结果；ubc mfn2 high；tom20 and tom2 high | 3 类分型结果；UBC、MFN2、TOMM20 等基因表达模式 | 中置信，高风险 | 否 | 基因名和方向需以热图或运行结果核实。 |
| 00:04:47.680-00:04:57.240 | 临床表型差异相关表述 | 分型与临床变量差异比较 | 中置信，高风险 | 否 | 后续代码比较 Age、Gender、Time_after_stroke、Probability。 |
| 00:05:00.000-00:05:07.280 | 最激烈的进来是这个 16561 | 加载 `GSE16561.Rdata` | 中置信，中风险 | 否 | 代码 `load('GSE16561.Rdata')`。 |
| 00:05:24.050-00:05:26.010 | pdata2 | `GSE58294.Rdata` 中的 `pdata2` | 高置信，低风险 | 可入库 | 代码 `load('GSE58294.Rdata')` 后用 `pdata2`。 |
| 00:05:33.210-00:05:45.960 | time after stroke；数中后多少时间才取得样 | `time after stroke (h):ch1`；卒中后取样时间 | 高置信，中风险 | 可改写后入库 | 代码提取 `pdata2[,c("time after stroke (h):ch1")]`。 |
| 00:06:24.320-00:06:29.720 | 年龄、性别、初中后时间 | `Age`、`Gender`、`Time_after_stroke` | 高置信，低风险 | 可入库 | 代码统一列名。 |
| 00:06:55.880-00:07:29.760 | iN、ronames、cognames、ino | `anno`、`rownames`、`colnames` | 中置信，中风险 | 否，需替换 | 代码注释表整理步骤。 |
| 00:07:37.760-00:07:45.760 | logistic 预测概率相关口述 | `pred_logistic.Rdata`；`pred_df`；`Probability` | 高置信，中风险 | 可入库但需注明依赖 | 代码 `load('pred_logistic.Rdata')` 并使用 `pred_df$pred`。 |
| 00:07:50.760-00:07:55.760 | is、确定素中、极限数据 | IS；缺血性卒中；预测模型数据 | 中置信，高风险 | 否 | 需结合代码和前文语境改写。 |
| 00:08:00.820-00:08:04.340 | iNode；probability | `anno`；`Probability` | 高置信，低风险 | 否，需替换 | 临床注释热图字段。 |
| 00:08:09.420-00:08:11.460 | 初中 | 卒中 | 高置信，中风险 | 否，需替换 | 医学术语误识别。 |
| 00:08:31.560-00:08:32.440 | Hitmap | heatmap；`pheatmap` | 高置信，低风险 | 否，需替换 | 临床注释热图。 |
| 00:09:00.000-00:09:01.800 | Client3 | Cluster 3 | 高置信，中风险 | 否，需替换 | 分型标签。 |
| 00:09:17.040-00:09:20.880 | 年龄差异口述 | `Age` 组间比较 | 高置信，中风险 | 可改写后入库 | 代码用箱线图和 `stat_compare_means`。 |
| 00:09:43.100-00:10:16.430 | 概率差异口述 | `Probability` 组间比较 | 高置信，中风险 | 可改写后入库 | 代码比较诊断预测概率。 |
| 00:10:19.070-00:10:23.870 | 第二型更容易诊断为 IS | Cluster 2 的诊断概率较高，待运行验证 | 中置信，高风险 | 否 | 属结果解读，需实际数值和统计检验支持。 |
| 00:11:00.560-00:11:15.240 | bar state | `ggbarstats` | 高置信，低风险 | 否，需替换 | 性别构成比较代码。 |
| 00:11:15.240-00:11:31.240 | call names；annual；gender 换成它 | `colnames(anno)`；将 `Gender` 替换为 `Time_after_stroke` | 中置信，中风险 | 否 | 对应 Time_after_stroke 组间比较。 |
| 00:12:00.000-00:13:06.000 | UBC、TOMM20、MFN 激活相关叙述 | mitophagy 基因表达模式和分型解释 | 中置信，高风险 | 否 | 应作为探索性讲解，不宜直接入库为结论。 |
| 00:13:23.000-00:13:24.440 | 相线图 | 箱线图 | 高置信，低风险 | 否，需替换 | 基因表达差异图。 |
| 00:13:28.040-00:13:35.040 | cluster 读取相关口述 | 读取 `cluster.txt`，分组为 1/2/3 | 高置信，中风险 | 可改写后入库 | 代码后续读入聚类分组。 |
| 00:14:43.570-00:14:47.410 | 颜真因子；mcb counter | 炎症因子；`MCPcounter` | 高置信，中风险 | 否，需替换 | 对应免疫浸润和炎症分析部分。 |
| 00:14:57.530-00:15:02.360 | 29/25 个基因进行病人分类 | mitophagy 基因集用于患者分型 | 中置信，高风险 | 否 | 基因数需以 `REACTOME_MITOPHAGY` 和 `gene[3:31]` 实际结果核对。 |
| 00:15:06.200-00:15:07.880 | 临床和免疫特征 | 分型后比较临床变量与免疫浸润特征 | 高置信，中风险 | 可改写后入库 | 对应 day4 下游分析主线。 |
| 00:15:15.720-00:15:18.440 | 29 个基因在疾病中作用 | mitophagy 相关基因的分型和疾病相关性 | 中置信，高风险 | 否 | 属课程总结，需要结果验证后再入库。 |

## 关键术语清单

| 术语 | 标准写法 | 入库建议 |
|---|---|---|
| 共识聚类 | `ConsensusClusterPlus`；consensus clustering | 可入库，需注明参数来自代码。 |
| 聚类参数 | `maxK=10`、`reps=100`、`pItem=0.8`、`pFeature=1`、`clusterAlg="km"`、`distance="euclidean"`、`seed=123456` | 可入库，但不能替代运行验证。 |
| 聚类数选择 | `clusterNum=3` | 可入库为代码事实；选择依据需单独核查。 |
| 上游表达数据 | `key_train_exprSet.Rdata` | 可入库为依赖项；需说明对象内容依赖上游脚本。 |
| 分型输出 | `cluster.txt` | 可入库为输出文件。 |
| 热图 | `pheatmap` | 可入库。 |
| 疾病样本 | IS；缺血性卒中 | 可入库。 |
| 数据集临床信息 | `GSE16561.Rdata`、`GSE58294.Rdata`、`pdata1`、`pdata2` | 可入库，但字段映射需核对。 |
| 临床字段 | `Age`、`Gender`、`Time_after_stroke` | 可入库。 |
| 诊断概率 | `pred_logistic.Rdata`、`pred_df`、`Probability` | 可入库为代码依赖；对象名风险需保留。 |
| 免疫浸润 | `MCPcounter` | 可入库；具体细胞列和删除规则需结合代码 QC。 |
| 炎症基因集 | `BIOCARTA_INFLAM_PATHWAY` | 可入库为代码使用基因集；ASR 对该词未稳定识别。 |
| 炎症因子 | inflammation-related genes/cytokine-related factors | 可入库为规范术语，不入库具体趋势。 |
| 线粒体自噬 | mitophagy；`REACTOME_MITOPHAGY` | 可入库；注意 ASR 多处误识别。 |

## 可用内容

- 可保留 day4 课程主线：从 `key_train_exprSet.Rdata` 中筛选 IS 样本，提取 `REACTOME_MITOPHAGY` 相关基因表达，用 `ConsensusClusterPlus` 做共识聚类，并以 `clusterNum=3` 输出 `cluster.txt`。
- 可保留术语框架：共识聚类、K 值选择、`calcICL`、`pheatmap`、临床注释、诊断概率、`MCPcounter`、`BIOCARTA_INFLAM_PATHWAY`、炎症因子。
- 可作为后续学习线索：分型后比较 `Age`、`Gender`、`Time_after_stroke`、`Probability`、免疫浸润和炎症基因表达。

## 不可直接入库内容

- 不直接入库 ASR 原文中的“线立体自视”“线立体自式”“剧类”“数语机”“初中”等误识别词。
- 不直接入库 K=2/K=3 的口述选择逻辑。代码事实是 `clusterNum=3`，但选择依据需要结合共识矩阵、CDF、ICL 和实际运行图核查。
- 不直接入库“25 个基因”“29 个基因”“155 个样本”等数量表述。代码存在 `gene[3:31]` 硬编码，实际维度需运行确认。
- 不直接入库 UBC、MFN2、TOMM20、TOMM70 或其他基因在各 cluster 中高低表达的结论，除非后续用热图或统计结果确认。
- 不直接入库 Cluster 2/3 与诊断概率、临床变量、免疫浸润或炎症因子的方向性结论。当前 ASR 只能作为课程讲解线索。

## 入库结论

本报告仅作为 day4 ASR 术语核查和课程学习材料。规范术语、文件名、参数和字段名可以进入学习集合的术语候选；具体生物学结论、统计差异和分型解释必须等待代码运行验证与结果文件核对后再考虑入库。当前不写入 wiki。
