# 课程切片：stroke_mito day0 预习课

## 元数据

- 课程名：生信作曲家非肿瘤暑期创新发文计划 ultra / stroke_mito
- 视频名：`day0_预习.mp4`
- 原视频路径：`/home/tingtinglv/n_medical/raw/作曲家 非肿瘤 stroke_mito/讲解视频/day0_预习.mp4`
- ASR 转录稿：`/home/tingtinglv/n_medical/outputs/asr/stroke_mito/day0_预习.md`
- 对应代码文件：`/home/tingtinglv/n_medical/raw/作曲家 非肿瘤 stroke_mito/day0_预习.R`
- 生成日期：2026-05-31
- 质量状态：基于 ASR + 代码卡的课程切片草稿，术语已做第一轮核查，但仍需人工复核视频画面

## 切片总览

| 切片 | 约略时间 | 核心主题 | 对应代码/资料 | 入库状态 |
|---|---:|---|---|---|
| 1 | 00:00-05:20 | 课程目标与新型自噬基因集 | `课程说明.md`、GMT 基因集 | 草稿 |
| 2 | 05:20-06:05 | GEO 数据集选择：GSE58294 | GEO 页面、GPL570 | 草稿 |
| 3 | 06:05-08:20 | RStudio 工作目录与 `setwd()` | `day0_预习.R` 开头 | 草稿 |
| 4 | 08:20-11:40 | R 包安装原则 | `装包.html`、`r-package-install-sop.md` | 草稿 |
| 5 | 11:40-13:20 | `GEOquery::getGEO()`、`exprs()`、`pData()` | `day0_预习.R` | 草稿 |
| 6 | 13:20-14:05 | 分组、箱线图、标准化与 log2 判断 | `normalizeBetweenArrays()` | 草稿 |
| 7 | 14:05-18:20 | GPL570 平台注释与 ID 转换 | `GPL570-55999.txt` | 草稿 |
| 8 | 18:20-19:30 | 保存表达矩阵与构建设计矩阵 | `save()`、`group_list`、`model.matrix()` | 草稿 |
| 9 | 19:30-22:30 | limma 差异分析与 mitophagy 基因集初筛 | `limma`、`REACTOME_MITOPHAGY` | 草稿 |
| 10 | 22:30-25:38 | 第二示例数据与预习作业要求 | `GSE22255` 示例 | 草稿 |

## 切片 1：课程目标与新型自噬基因集

- 起止时间戳：约 00:00-05:20
- 核心主题：解释本课程为什么选择非肿瘤疾病和新型自噬基因集作为发文切入点。
- 涉及内容：
  - 疾病示例：脑卒中 / ischemic stroke。
  - 基因集方向：mitophagy、aggrephagy、lipophagy、pexophagy。
  - 课程后续流程：差异分析、热图、火山图、机器学习、免疫浸润、聚类分型、WGCNA、单细胞。
- 关键词：
  - 线粒体自噬
  - 聚集体自噬
  - 脂滴自噬
  - 过氧化物酶体自噬
  - GEO
  - 非肿瘤疾病
- 待核查项：
  - ASR 将“自噬”多次识别为“自示/字式/姿势”。
  - 具体英文基因集名称需对照 `.gmt` 文件。

## 切片 2：GEO 数据集选择：GSE58294

- 起止时间戳：约 05:20-06:05
- 核心主题：展示如何在 GEO 中选择用于分析的缺血性卒中数据集。
- 涉及内容：
  - 示例数据集：GSE58294。
  - 平台：GPL570。
  - 样本类型：外周血 / PBMC。
  - 分组：control 与 ischemic stroke。
- 关键词：
  - GEO
  - GSE58294
  - GPL570
  - PBMC
  - Control
  - IS
- 待核查项：
  - ASR 中“58924/85294”应核对为 `GSE58294`。
  - 样本数以代码和 `pdata` 为准。

## 切片 3：RStudio 工作目录与 `setwd()`

- 起止时间戳：约 06:05-08:20
- 核心主题：解释 RStudio 中工作目录的重要性。
- 涉及内容：
  - 打开 `day0_预习.R`。
  - 确认当前工作目录不是默认 home 或“我的文档”。
  - 使用 `setwd('D:/work/stroke_mito/')` 切换到课程文件夹。
  - 进入子目录和返回上级目录。
- 关键词：
  - RStudio
  - working directory
  - setwd
  - R project
  - scRNA
- 待核查项：
  - ASR 中 `setwd` 被识别为“set word / setwood / setboot”。
  - Windows 示例路径需在 WSL 中改为真实项目路径。

## 切片 4：R 包安装原则

- 起止时间戳：约 08:20-11:40
- 核心主题：介绍 CRAN 包和 Bioconductor 包的安装方式。
- 涉及内容：
  - `install.packages()` 用于通用 CRAN 包。
  - `BiocManager::install()` 用于生物信息学相关包。
  - `library()` 用于加载已经安装好的包。
  - Warning 不等于失败，Error 才是需要处理的问题。
  - 示例包：`ggplot2`、`limma`、`pheatmap`、`GEOquery`。
- 关键词：
  - install.packages
  - BiocManager
  - library
  - limma
  - pheatmap
  - GEOquery
  - ggplot2
- 待核查项：
  - ASR 将 `BiocManager` 识别为“back manager / Bug Manager”。
  - ASR 将 `limma` 识别为“Lima/lima”。
  - ASR 将 `ggplot2` 识别为“ggprod2”。

## 切片 5：GEOquery 获取表达矩阵和样本信息

- 起止时间戳：约 11:40-13:20
- 核心主题：使用 `GEOquery` 下载 GEO 数据，并提取表达矩阵和样本信息。
- 涉及内容：
  - `getGEO()` 获取 GEO 数据。
  - `exprs()` 提取表达矩阵。
  - `pData()` 提取样本/临床信息。
  - 根据 `pdata` 确认 control 和 stroke 样本数量。
  - 构造 `group_list`，并用 `factor()` 控制组别顺序。
- 关键词：
  - GEOquery
  - getGEO
  - ExpressionSet
  - exprSet
  - pData
  - group_list
  - factor
- 待核查项：
  - ASR 中 “GEO 的表现”应理解为 GEO 的表达矩阵。
  - 样本数量必须对照 `pdata` 和代码，不直接引用 ASR。

## 切片 6：标准化与 log2 判断

- 起止时间戳：约 13:20-14:05
- 核心主题：初步检查表达矩阵分布，并决定是否需要标准化和 log2 转换。
- 涉及内容：
  - 使用 boxplot 检查样本表达分布。
  - 使用 `limma::normalizeBetweenArrays()` 做标准化。
  - 根据最大值判断是否需要 `log2(exprSet + 1)`。
  - 转成 data frame 供后续处理。
- 关键词：
  - boxplot
  - limma
  - normalizeBetweenArrays
  - log2
  - exprSet
- 待核查项：
  - “最大值 6.63 不需要 log2”只适用于当前示例数据。
  - 换数据集时要重新检查表达值尺度。

## 切片 7：GPL570 平台注释与 ID 转换

- 起止时间戳：约 14:05-18:20
- 核心主题：下载平台注释文件，并把探针 ID 转成 gene symbol。
- 涉及内容：
  - 下载 GPL570 platform table。
  - 清理平台文件开头的注释行。
  - 使用 `data.table::fread()` 读取注释文件。
  - 选择 probe ID 和 Gene Symbol 两列。
  - 删除 Gene Symbol 为空的探针。
  - 多个探针对应同一基因时，保留平均表达量最高的探针。
- 关键词：
  - GPL570
  - platform annotation
  - probe
  - Gene Symbol
  - fread
  - ID conversion
- 待核查项：
  - ASR 将“探针”识别为“碳针/探证”。
  - ASR 将“注释文件”识别为“注视文件”。
  - 代码中 `anno[, c(1, 11)]` 只适用于当前平台文件，换平台必须重新确认列号。

## 切片 8：保存表达矩阵与构建设计矩阵

- 起止时间戳：约 18:20-19:30
- 核心主题：保存整理后的表达矩阵，并准备差异分析设计矩阵。
- 涉及内容：
  - 生成 gene-level `exprSet`。
  - `save(exprSet, pdata, file=...)` 保存 RData。
  - 根据 `group_list` 构造模型设计矩阵。
  - 对照组 CT 在前，疾病组 IS 在后。
- 关键词：
  - save
  - load
  - exprSet
  - pdata
  - model.matrix
  - CT
  - IS
- 待核查项：
  - ASR 中 “safe” 应为 `save()`。
  - 分组顺序必须与表达矩阵列顺序一致。

## 切片 9：limma 差异分析与 mitophagy 初筛

- 起止时间戳：约 19:30-22:30
- 核心主题：使用 limma 做 CT vs IS 差异分析，并查看 mitophagy 相关基因是否有差异。
- 涉及内容：
  - `lmFit()`、`eBayes()`、`topTable()`。
  - `coef=2` 表示比较 IS vs CT。
  - 读取 `REACTOME_MITOPHAGY.v7.5.1.gmt`。
  - 从差异分析结果中筛选 mitophagy 基因。
  - 用 `pheatmap` 看疾病/对照表达差异。
- 关键词：
  - limma
  - lmFit
  - eBayes
  - topTable
  - REACTOME_MITOPHAGY
  - pheatmap
  - heatmap
- 待核查项：
  - ASR 将 `allDiff` 识别为 “audiv/Odif”。
  - ASR 将 mitophagy 多次识别为“线理体自示/千里提斯式”。
  - “重要 marker”属于课程解释，不能直接作为医学事实入库。

## 切片 10：第二示例数据与预习作业要求

- 起止时间戳：约 22:30-25:38
- 核心主题：补充第二个 GEO 示例，并说明预习课的学习要求。
- 涉及内容：
  - 第二示例数据：ASR 中出现 `2255`，需对照代码核查为 `GSE22255`。
  - 同样要检查平台、分组、表达矩阵和 ID 转换。
  - 预习作业不是直接跑自己的数据，而是先把示例数据跑通。
  - 判断目标基因集在疾病组和对照组之间是否有差异；若没有差异，后续深入分析价值有限。
- 关键词：
  - GSE22255
  - Control
  - IS
  - save
  - load
  - 基因集筛选
- 待核查项：
  - ASR 结尾将“基因集”识别为“数学集”。
  - ASR 将“预习”识别为“玉习”。

## 推荐分派

- `05-code-assets-agent`：继续把 day0 脚本整理成可复用代码模板。
- `08-quality-control-agent`：检查 ASR 术语、代码路径和可入库边界。
- `10-bioinformatics-agent`：抽取 GEO、ID 转换、limma、基因集筛选的生信流程。

## 入库结论

- 是否允许进入长期 `wiki/`：暂不允许。
- 原因：
  - ASR 仍有明显误识别。
  - 代码尚未在当前环境实际运行验证。
  - 医学/生信结论需要与代码输出和原视频画面核对。
- 下一步：
  - 对照 `day0_预习.R` 进一步校正包名、函数名、对象名。
  - 将本切片转为更精炼的长期知识卡片候选。
  - 继续转录 day1 或解析 `day3_immune.R`。
