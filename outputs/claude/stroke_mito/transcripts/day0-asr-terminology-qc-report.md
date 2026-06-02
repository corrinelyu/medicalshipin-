# 术语核查报告：stroke_mito day0 预习课 ASR

## 对象

- 转录稿：`/home/tingtinglv/n_medical/outputs/asr/stroke_mito/day0_预习.md`
- 字幕：`/home/tingtinglv/n_medical/outputs/asr/stroke_mito/day0_预习.srt`
- 原视频：`/home/tingtinglv/n_medical/raw/作曲家 非肿瘤 stroke_mito/讲解视频/day0_预习.mp4`
- 检查日期：2026-05-31
- 检查 Agent：n_medical ASR 质控流程

## 总体判断

- 转录稿已可用于课程切片和初步学习。
- 不能直接进入长期 `wiki/`，原因是生信术语和英文包名存在明显误识别。
- 核查优先级：先修正术语和包名，再对照 `day0_预习.R` 固定代码相关表述。

## 高频误识别词表

| ASR 文本 | 建议修正 | 说明 |
|---|---|---|
| 自示、字式、姿势、体式 | 自噬 | 课程主题是 autophagy 相关基因集 |
| 限力题自示、线理体自示、千里提斯式 | 线粒体自噬 / mitophagy | day0 主线基因集 |
| D字字式 | 脂滴自噬 / lipophagy | 需结合视频画面复核 |
| 聚集体字式 | 聚集体自噬 / aggrephagy | 新型自噬基因集之一 |
| 数学集、数域集 | 基因集 | 例如结尾处“这个数学集就应该舍弃” |
| 玉习 | 预习 | 结尾处出现 |
| GEO 的表现 | GEO 的表达矩阵 | `getGEO()` 相关段落 |
| geocary | GEOquery | R 包名 |
| back manager、Bug Manager | BiocManager | Bioconductor 包管理器 |
| Lima、lima | limma | 差异分析 R 包 |
| Libre | library | R 加载包函数 |
| ggprod2 | ggplot2 | 可视化 R 包 |
| set word、setwood、setboot | setwd | R 工作目录设置函数 |
| 碳针、探证 | 探针 | 微阵列 probe |
| 注视文件 | 注释文件 | 平台 annotation file |
| iNote、Ino | anno | 代码中的注释表对象名 |
| Mytos Fidget | mitophagy | 需结合视频/代码复核 |
| 脑毒中、输中 | 脑卒中 | disease 示例 |

## 关键术语清单

- GEO
- GSE58294
- GSE22255
- GPL570
- ExpressionSet
- exprSet
- pData / pdata
- group_list
- CT / Control
- IS / ischemic stroke
- RStudio
- setwd
- install.packages
- BiocManager::install
- GEOquery
- limma
- pheatmap
- normalizeBetweenArrays
- log2
- ID conversion
- Gene Symbol
- probe / 探针
- mitophagy / 线粒体自噬
- aggrephagy / 聚集体自噬
- lipophagy / 脂滴自噬
- pexophagy / 过氧化物酶体自噬

## 可用内容

- 课程目标和主题结构可用。
- GEO 数据下载、表达矩阵、样本信息、分组构造、ID 转换和初步差异分析的流程可用。
- R 包安装原则可用，但包名需统一校正。
- 结尾的学习要求可用：先用示例数据跑通，判断目标基因集在疾病/对照中是否有差异，再决定是否进入后续深入分析。

## 不可直接入库内容

- 具体医学结论，例如“线粒体自噬是重要 marker”，只能作为课程讲解观点，不能作为长期医学事实。
- 视频中提到的差异显著性、基因数量和样本数量，需对照代码和实际运行结果。
- ASR 中所有英文包名、函数名和基因集名，需统一与 `day0_预习.R` 校对。

## 入库结论

- 是否允许进入长期 `wiki/`：暂不允许。
- 当前建议位置：继续保留在 `outputs/asr/` 和 `outputs/claude/stroke_mito/`。
- 下一步：
  - 基于本报告生成课程切片。
  - 用 `day0_预习.R` 校对函数名、包名、对象名和输出文件。
  - 生成 day0 课程切片 QC 后，再决定哪些概念能进入长期 `wiki/`。
