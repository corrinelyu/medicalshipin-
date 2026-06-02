# 课程概览：stroke_mito 非肿瘤自噬发文计划

## 元数据

- 课程名：生信作曲家非肿瘤暑期创新发文计划 ultra
- 项目简称：stroke_mito
- 来源目录：`/home/tingtinglv/n_medical/raw/作曲家 非肿瘤 stroke_mito`
- 核心说明：`/home/tingtinglv/n_medical/raw/作曲家 非肿瘤 stroke_mito/课程说明.md`
- 生成日期：2026-05-24
- 生成 Agent：n_medical 主控 Agent
- 质量状态：基于课程说明和 day0 脚本的草稿，可用于后续学习组织；进入长期 `wiki/` 前仍需核查视频讲解和运行结果

## 核心主题

本课程聚焦非肿瘤疾病中的新型自噬相关生信分析。课程说明以脑卒中为示例疾病，围绕线粒体自噬、聚集体自噬、脂滴自噬和过氧化物酶体自噬等基因集，搭建从 GEO 数据整理、差异分析、机器学习建模、免疫浸润、聚类分型到 WGCNA、fgsea、蛋白组和单细胞分析的发文流程。

## 课程主线

| 阶段 | 文件/材料 | 主要任务 | 输出/学习目标 |
|---|---|---|---|
| 预习/day0 | `课程说明.md`、`day0_预习.R`、`讲解视频/day0_预习.mp4` | 安装 R/RStudio/R 包；下载 GEO 数据；完成表达矩阵标准化、ID 转换、初步差异分析和自噬基因热图 | 理解 GEO 表达矩阵、分组变量、探针注释和基因集筛选 |
| day1 | `day1_clear.R`、`讲解视频/day1_clear.mp4` | 整理多个数据集，去批次，PCA 观察批次校正效果 | 获得可用于后续分析的合并表达矩阵 |
| day2 | `day2_diff.R`、`讲解视频/day2-diff.mp4` | 差异基因、相关性图、SVM-RFE、随机森林、逻辑回归、bootstrap、nomogram、校准曲线、DCA | 构建诊断/预测模型并进行内部验证 |
| day3 | `day3_immune.R`、`讲解视频/day3_immune.mp4` | 使用 IOBR、CIBERSORT、MCPcounter 等评估免疫浸润和炎症因子关联 | 将自噬基因与免疫微环境联系起来 |
| day4 | `day4_cluster.R`、`讲解视频/day4_cluster.mp4` | ConsensusClusterPlus 聚类分型，比较 cluster 的基因表达、临床特征和免疫信息 | 得到疾病亚型和表型差异 |
| day5 | `day5_WGCNA.R`、`讲解视频/day5_WGCNA_fgsea_prote.mp4` | WGCNA、fgsea 和蛋白组相关拓展 | 补强机制解释和多组学证据 |
| day6 | `day6_scRNA.R`、`讲解视频/day6_scRNA.mp4` | 单细胞层面验证或拓展自噬相关发现 | 将 bulk 发现连接到细胞类型和单细胞表达 |

## 关键概念

| 概念 | 课程中的作用 | 来源 |
|---|---|---|
| 线粒体自噬 mitophagy | 课程主推基因集之一，用于脑卒中等非肿瘤疾病分析 | `课程说明.md` |
| 聚集体自噬 AGGREPHAGY | 课程主推基因集之一 | `课程说明.md`、`REACTOME_AGGREPHAGY.v7.5.1.gmt` |
| 脂滴自噬 LIPOPHAGY | 课程主推基因集之一 | `课程说明.md`、`REACTOME_LIPOPHAGY.v7.5.1.gmt` |
| 过氧化物酶体自噬 PEXOPHAGY | 课程主推基因集之一 | `课程说明.md`、`REACTOME_PEXOPHAGY.v7.5.1.gmt` |
| GEO 数据整理 | 预习核心能力，包括下载、表达矩阵读取、分组、标准化、注释和保存 | `day0_预习.R` |
| 探针 ID 转 gene symbol | 微阵列表达数据从平台探针转为基因层面的关键步骤 | `day0_预习.R` |
| limma 差异分析 | day0 中用于初步筛选组间差异基因 | `day0_预习.R` |
| 自噬基因集筛选 | 从差异分析结果中提取目标自噬基因集相关基因并作热图 | `day0_预习.R` |

## 当前学习状态

- 已确认原始资料已在 `raw/作曲家 非肿瘤 stroke_mito/`。
- 已读取课程说明和 `day0_预习.R`。
- 本文件是基于文本/代码的课程概览草稿。
- 尚未转录 `讲解视频/day0_预习.mp4`，因此没有视频时间戳级学习笔记。

## 下一步建议

1. 为 `stroke_mito` 建立正式资料摄入清单，避免沿用 `sc_NMF` 的历史清单。
2. 对 `day0_预习.R` 生成代码资产卡片。
3. 转录 `讲解视频/day0_预习.mp4`，再把视频时间戳补进课程切片。
4. 运行质量控制，确认代码路径、包依赖、输入文件和输出文件。
