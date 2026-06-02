# 课程切片：sc_NMF pre1 预习课

## 元数据

- 课程名：sc_NMF 发文计划
- 视频名：pre1.mp4
- 源文件：`/mnt/c/baiduyun/sc_NMF(1)/每日视频/pre1.mp4`
- 转录稿：`/home/tingtinglv/n_medical/outputs/asr/sc_NMF/pre1.md`
- 生成日期：2026-05-24
- 生成 Agent：n_medical 主控 Agent
- 质量状态：ASR 草稿，需人工术语核查；不得直接进入长期 `wiki/`

## 总体主题

本节是 sc_NMF 项目的预习课，目标是说明课程的发文思路，并带学员完成 R/RStudio 环境、R 包安装、TCGA bulk 表达矩阵预处理、单细胞三联文件读取、Seurat 对象构建、基础质控/降维/聚类和分组可视化的入门流程。

## 时间轴切片

| 起止时间戳 | 核心主题 | 涉及内容 | 推荐分派 | 待核查项 |
|---|---|---|---|---|
| 00:00:00-00:04:28 | 课程整体发文设计 | 从单细胞肿瘤分析切入，参考 NMF 类文章，用目标基因集在不同细胞类型中定义新亚群，再连接细胞通讯、SCENIC、代谢评分、预后和 ICB 预测 | 03-course-slicing-agent / 04-medical-extraction-agent / 10-bioinformatics-agent | ASR 中期刊名、疾病/癌种、基因集名称和“非负矩阵分解”等术语需核查 |
| 00:04:28-00:08:30 | R 环境与包安装 | R/RStudio、设置镜像、`library()` 与 `install.packages()` 的区别、Warning 与 Error 的处理 | 05-code-assets-agent / 13-code-tutor-agent | 包名如 limma、tidyverse、BiocManager 是否识别正确 |
| 00:08:30-00:15:10 | TCGA bulk 表达矩阵预处理 | 下载 STAD FPKM 表达矩阵，列转行名，去 log，FPKM 转 TPM，去版本号，用 GTF 注释将 Ensembl ID 转 gene symbol，按 symbol 聚合并保存 | 05-code-assets-agent / 10-bioinformatics-agent | ASR 中 `GTEx/GTF/CTF`、`aggregate`、`FPKM/TPM` 相关词需对照代码确认 |
| 00:15:10-00:21:53 | 单细胞数据格式与 Seurat 对象 | 三联文件、10x 数据格式、读取表达矩阵、构建 Seurat 对象、元数据标签、`active.ident` 概念 | 05-code-assets-agent / 10-bioinformatics-agent | `CreateSeuratObject`、`active.ident`、样本命名 CT/PR 需对照代码 |
| 00:21:53-00:30:53 | 单细胞标准流程与可视化 | 质控、标准化、找高变基因、PCA/UMAP、聚类、`DimPlot`、`group.by`、`split.by`、按组织或患者拆分展示 | 05-code-assets-agent / 10-bioinformatics-agent / 12-plot-template-agent | 具体函数名和参数需从 `day0_pre_study*.R` 对齐 |
| 00:30:53-结尾 | 保存中间结果与后续衔接 | 保存处理后的 bulk 矩阵和 Seurat 对象，为后续 day1/day2 分析复用 | 05-code-assets-agent / 06-kb-organizer-agent | 输出文件名、保存路径和后续脚本依赖需核查 |

## 关键概念

| 概念 | 学习解释 | 来源证据 | 状态 |
|---|---|---|---|
| NMF | 非负矩阵分解，用于基于给定基因集对细胞或样本进行分型/亚型发现 | `pre1.md` 00:01:09、00:03:01 附近 | 需核查 |
| 目标基因集 | 可围绕 M6A、M7G、自噬、铁死亡等主题构建，建议基因数在 30 个以上以提高稳定性 | `pre1.md` 00:02:16-00:02:58 | 需核查 |
| FPKM 转 TPM | bulk 表达矩阵预处理步骤，用于获得更适合比较的表达量矩阵 | `pre1.md` 00:10:45-00:11:06 | 需核查 |
| GTF 注释 | 用基因组注释文件将基因 ID 映射为 gene symbol，并处理重复 symbol 聚合 | `pre1.md` 00:11:28-00:12:31 | 需核查 |
| 单细胞三联文件 | 常见 10x 格式，包括 barcode、feature/gene、matrix 三类文件 | `pre1.md` 00:15:35-00:16:45 附近 | 需核查 |
| Seurat 对象 | 单细胞分析中承载表达矩阵、元数据、降维、聚类等结果的对象 | `pre1.md` 00:19:00 附近 | 需核查 |
| active.ident | Seurat 对象的当前主身份标签，影响后续分组、差异分析和绘图默认分组 | `pre1.md` 00:20:48-00:21:09、00:30:17-00:30:27 | 需核查 |
| group.by / split.by | Seurat 绘图中控制颜色分组和分面拆分的参数 | `pre1.md` 00:29:43-00:30:13 | 需核查 |

## 易混点

- `library(pkg)` 是加载已安装包；首次使用未安装包时需要先安装。
- `Warning` 不等于 `Error`；课程中强调先关注 Error。
- FPKM、TPM、log 转换和 ID 转换是不同步骤，不能混在一起理解。
- Ensembl ID 去版本号后再做 symbol 映射，具体实现需按代码核查。
- `group.by` 是本次绘图分组，`active.ident` 是对象当前身份标签，两者不完全等价。
- CT/PR、patient、tissue type 等样本标签需要在元数据中保持清晰，避免后续分组错误。

## 后续应优先处理的材料

| 材料 | 路径 | 处理目的 |
|---|---|---|
| 课程说明 | `/mnt/c/baiduyun/sc_NMF(1)/课程说明.md` 或本地 raw 对应文件 | 校准课程目标、术语和文件结构 |
| pre2.mp4 | `/mnt/c/baiduyun/sc_NMF(1)/每日视频/pre2.mp4` | 继续预习课转录 |
| day1_pipeline.mp4 | `/mnt/c/baiduyun/sc_NMF(1)/每日视频/day1_pipeline.mp4` | 进入正式 pipeline |
| day0_pre_study.R | `/mnt/c/baiduyun/sc_NMF(1)/day0_pre_study.R` | 对齐本节代码步骤 |
| day0_pre_study_2.R | `/mnt/c/baiduyun/sc_NMF(1)/day0_pre_study_2.R` | 对齐本节代码步骤 |
| 流程图.pptx | `/mnt/c/baiduyun/sc_NMF(1)/流程图.pptx` | 校准整体分析框架 |

## 不足与下一步

- 本切片仅基于 ASR 转录稿，没有直接核对视频画面、讲义页码或 R 脚本。
- 多个专有名词疑似被 ASR 误识别，必须在进入 `wiki/` 前校正。
- 下一步建议由 `05-code-assets-agent` 解析 `day0_pre_study*.R`，并将代码步骤与本切片逐段对应。
