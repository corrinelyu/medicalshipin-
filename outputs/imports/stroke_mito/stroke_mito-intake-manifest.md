# 资料摄入清单：stroke_mito

## 基本信息

- 任务名：stroke_mito 课程资料摄入清单
- 建立日期：2026-05-24
- 所属课程/项目：生信作曲家非肿瘤暑期创新发文计划 ultra / stroke_mito
- 处理人/Agent：n_medical 资料摄入 Agent + 主控 Agent
- 来源目录：`/home/tingtinglv/n_medical/raw/作曲家 非肿瘤 stroke_mito`
- 处理状态：已盘点；尚未批量 ASR；尚未运行代码；尚未进入长期 `wiki/`

## 资料概览

| 类别 | 数量/规模 | 说明 |
|---|---:|---|
| 课程说明 | 1 | `课程说明.md`，包含课程主题、day0-day4 说明和网盘来源 |
| 讲解视频 | 7 | day0-day6，约 369 MB |
| 答疑视频 | 5 | day1-day5 答疑，约 303 MB |
| R 脚本 | 7 | day0-day6 主流程脚本 |
| GEO/bulk 数据 | 多个 | GSE16561、GSE58294、GPL570 注释、合并矩阵、模型结果 |
| 基因集 | 5+ | BIOCARTA 炎症通路、REACTOME AGGREPHAGY/LIPOPHAGY/MITOPHAGY/PEXOPHAGY |
| 单细胞资料 | 约 2.8 GB | GSE174574、MCAO/sham 三联文件、SCENIC、CellChat、拟时序、通讯图 |
| 结果图/表 | 多个 | cluster、final_cluster、热图、proteomics、Metascape、模型系数 |
| 工具/安装包 | 多个 | IOBR、CellChat、本地安装包和装包说明 |

## 资料清单

| 文件名/目录 | 文件类型 | 来源路径 | 是否 OCR | 是否字幕/ASR | 是否含代码 | 是否含表格/变量 | 推荐 subagent | 建议存放位置 | 备注 |
|---|---|---|---|---|---|---|---|---|---|
| 课程说明.md | 课程说明 | `raw/作曲家 非肿瘤 stroke_mito/课程说明.md` | 否 | 否 | 否 | 否 | 03-course-slicing-agent / 06-kb-organizer-agent | `outputs/claude/stroke_mito/course-slices` | 已用于生成课程概览 |
| 装包.html | 安装说明 | `raw/作曲家 非肿瘤 stroke_mito/装包.html` | 否 | 否 | 是 | 否 | 05-code-assets-agent / 13-code-tutor-agent | `outputs/claude/stroke_mito/code-assets` | 用于整理 R 包安装 SOP |
| 推荐所有科研民工掌握的GEO数据库ID转换.pdf | 讲义/PDF | `raw/作曲家 非肿瘤 stroke_mito/推荐所有科研民工掌握的GEO数据库ID转换.pdf` | 待检查 | 否 | 可能 | 可能 | 03-course-slicing-agent / 05-code-assets-agent | `outputs/claude/stroke_mito/source-notes` | GEO ID 转换教程，建议后续 OCR/文本抽取 |
| day0_预习.R | R 脚本 | `raw/作曲家 非肿瘤 stroke_mito/day0_预习.R` | 否 | 否 | 是 | 是 | 05-code-assets-agent / 10-bioinformatics-agent | `outputs/claude/stroke_mito/code-assets` | 已生成初版代码卡 |
| day1_clear.R | R 脚本 | `raw/作曲家 非肿瘤 stroke_mito/day1_clear.R` | 否 | 否 | 是 | 是 | 05-code-assets-agent / 10-bioinformatics-agent | `outputs/claude/stroke_mito/code-assets` | 数据清洗、合并和去批次 |
| day2_diff.R | R 脚本 | `raw/作曲家 非肿瘤 stroke_mito/day2_diff.R` | 否 | 否 | 是 | 是 | 05-code-assets-agent / 11-machine-learning-agent | `outputs/claude/stroke_mito/code-assets` | 差异分析、SVM-RFE、随机森林、逻辑回归 |
| day3_immune.R | R 脚本 | `raw/作曲家 非肿瘤 stroke_mito/day3_immune.R` | 否 | 否 | 是 | 是 | 05-code-assets-agent / 10-bioinformatics-agent | `outputs/claude/stroke_mito/code-assets` | IOBR、CIBERSORT、MCPcounter、炎症相关分析 |
| day4_cluster.R | R 脚本 | `raw/作曲家 非肿瘤 stroke_mito/day4_cluster.R` | 否 | 否 | 是 | 是 | 05-code-assets-agent / 10-bioinformatics-agent | `outputs/claude/stroke_mito/code-assets` | ConsensusClusterPlus 分型 |
| day5_WGCNA.R | R 脚本 | `raw/作曲家 非肿瘤 stroke_mito/day5_WGCNA.R` | 否 | 否 | 是 | 是 | 05-code-assets-agent / 10-bioinformatics-agent | `outputs/claude/stroke_mito/code-assets` | WGCNA、fgsea、蛋白组相关 |
| day6_scRNA.R | R 脚本 | `raw/作曲家 非肿瘤 stroke_mito/day6_scRNA.R` | 否 | 否 | 是 | 是 | 05-code-assets-agent / 10-bioinformatics-agent | `outputs/claude/stroke_mito/code-assets` | 单细胞分析 |
| 讲解视频/day0_预习.mp4 | 视频 | `raw/作曲家 非肿瘤 stroke_mito/讲解视频/day0_预习.mp4` | 否 | 需 ASR | 否 | 否 | 02-video-transcript-agent / 03-course-slicing-agent | `outputs/asr/stroke_mito` | 下一步优先转录 |
| 讲解视频/day1_clear.mp4 | 视频 | `raw/作曲家 非肿瘤 stroke_mito/讲解视频/day1_clear.mp4` | 否 | 需 ASR | 否 | 否 | 02-video-transcript-agent / 03-course-slicing-agent | `outputs/asr/stroke_mito` | 与 day1 脚本对应 |
| 讲解视频/day2-diff.mp4 | 视频 | `raw/作曲家 非肿瘤 stroke_mito/讲解视频/day2-diff.mp4` | 否 | 需 ASR | 否 | 否 | 02-video-transcript-agent / 03-course-slicing-agent | `outputs/asr/stroke_mito` | 与 day2 脚本对应 |
| 讲解视频/day3_immune.mp4 | 视频 | `raw/作曲家 非肿瘤 stroke_mito/讲解视频/day3_immune.mp4` | 否 | 需 ASR | 否 | 否 | 02-video-transcript-agent / 03-course-slicing-agent | `outputs/asr/stroke_mito` | 与 day3 脚本对应 |
| 讲解视频/day4_cluster.mp4 | 视频 | `raw/作曲家 非肿瘤 stroke_mito/讲解视频/day4_cluster.mp4` | 否 | 需 ASR | 否 | 否 | 02-video-transcript-agent / 03-course-slicing-agent | `outputs/asr/stroke_mito` | 与 day4 脚本对应 |
| 讲解视频/day5_WGCNA_fgsea_prote.mp4 | 视频 | `raw/作曲家 非肿瘤 stroke_mito/讲解视频/day5_WGCNA_fgsea_prote.mp4` | 否 | 需 ASR | 否 | 否 | 02-video-transcript-agent / 03-course-slicing-agent | `outputs/asr/stroke_mito` | WGCNA、fgsea、蛋白组 |
| 讲解视频/day6_scRNA.mp4 | 视频 | `raw/作曲家 非肿瘤 stroke_mito/讲解视频/day6_scRNA.mp4` | 否 | 需 ASR | 否 | 否 | 02-video-transcript-agent / 03-course-slicing-agent | `outputs/asr/stroke_mito` | 单细胞 |
| 答疑视频/ | 视频目录 | `raw/作曲家 非肿瘤 stroke_mito/答疑视频/` | 否 | 需 ASR | 否 | 否 | 02-video-transcript-agent / 07-retrieval-qa-agent | `outputs/asr/stroke_mito/qa` | 建议主课完成后转录，用于 FAQ |
| GPL570-55999.txt | 平台注释表 | `raw/作曲家 非肿瘤 stroke_mito/GPL570-55999.txt` | 否 | 否 | 否 | 是 | 05-code-assets-agent / 10-bioinformatics-agent | `outputs/claude/stroke_mito/data-assets` | day0 ID 转换依赖 |
| GSE58294.* | GEO 数据 | `raw/作曲家 非肿瘤 stroke_mito/GSE58294*` | 否 | 否 | 否 | 是 | 10-bioinformatics-agent | `outputs/claude/stroke_mito/data-assets` | day0 示例数据之一 |
| GSE16561.* | GEO 数据 | `raw/作曲家 非肿瘤 stroke_mito/GSE16561*` | 否 | 否 | 否 | 是 | 10-bioinformatics-agent | `outputs/claude/stroke_mito/data-assets` | bulk 分析数据 |
| merge.preNorm.txt / merge.normalzie.txt | 合并表达矩阵 | `raw/作曲家 非肿瘤 stroke_mito/merge.*.txt` | 否 | 否 | 否 | 是 | 10-bioinformatics-agent | `outputs/claude/stroke_mito/data-assets` | day1 去批次前后结果，文件名 `normalzie` 疑似拼写错误但保留原名 |
| REACTOME_*PHAGY*.gmt | 基因集 | `raw/作曲家 非肿瘤 stroke_mito/REACTOME_*.gmt` | 否 | 否 | 否 | 是 | 10-bioinformatics-agent / 04-medical-extraction-agent | `outputs/claude/stroke_mito/data-assets` | 四类新型自噬主题基因集 |
| BIOCARTA_INFLAM_PATHWAY.v7.5.1.gmt | 基因集 | `raw/作曲家 非肿瘤 stroke_mito/BIOCARTA_INFLAM_PATHWAY.v7.5.1.gmt` | 否 | 否 | 否 | 是 | 10-bioinformatics-agent / 04-medical-extraction-agent | `outputs/claude/stroke_mito/data-assets` | 炎症通路相关 |
| alldiff_mito.csv / alldiff_sig.csv | 差异结果 | `raw/作曲家 非肿瘤 stroke_mito/alldiff_*.csv` | 否 | 否 | 否 | 是 | 10-bioinformatics-agent | `outputs/claude/stroke_mito/data-assets` | 差异分析结果 |
| gene_rfe_rf.Rdata / genecoef.csv / pred_logistic.Rdata | 建模结果 | `raw/作曲家 非肿瘤 stroke_mito/gene_rfe_rf.Rdata` 等 | 否 | 否 | 可能 | 是 | 11-machine-learning-agent / 09-clinical-data-analysis-agent | `outputs/claude/stroke_mito/data-assets` | day2 机器学习/逻辑回归结果 |
| cluster/ final_cluster/ cluster_heatmap.pdf | 聚类结果 | `raw/作曲家 非肿瘤 stroke_mito/cluster*`、`final_cluster/` | 否 | 否 | 否 | 是 | 10-bioinformatics-agent / 12-plot-template-agent | `outputs/claude/stroke_mito/data-assets` | day4 聚类图和热图 |
| IOBR-master.zip / ciber.Rdata | 免疫分析工具/结果 | `raw/作曲家 非肿瘤 stroke_mito/IOBR-master.zip`、`ciber.Rdata` | 否 | 否 | 可能 | 是 | 10-bioinformatics-agent | `outputs/claude/stroke_mito/data-assets` | day3 免疫浸润 |
| metascape.zip | 富集结果 | `raw/作曲家 非肿瘤 stroke_mito/metascape.zip` | 否 | 否 | 否 | 是 | 10-bioinformatics-agent / 04-medical-extraction-agent | `outputs/claude/stroke_mito/data-assets` | 富集分析结果 |
| prote_c2.tsv / prote_c3.tsv / PRTOM-block.1.RData | 蛋白组资料 | `raw/作曲家 非肿瘤 stroke_mito/prote_*`、`PRTOM-block.1.RData` | 否 | 否 | 可能 | 是 | 10-bioinformatics-agent | `outputs/claude/stroke_mito/data-assets` | day5 蛋白组相关 |
| scRNA/ | 单细胞目录 | `raw/作曲家 非肿瘤 stroke_mito/scRNA/` | 否 | 否 | 可能 | 是 | 10-bioinformatics-agent / 05-code-assets-agent | `outputs/claude/stroke_mito/data-assets` | 约 2.8 GB，含三联文件、SCENIC、CellChat、拟时序 |
| CellChat-master.zip | 工具包 | `raw/作曲家 非肿瘤 stroke_mito/CellChat-master.zip` | 否 | 否 | 是 | 否 | 10-bioinformatics-agent / 05-code-assets-agent | `outputs/claude/stroke_mito/code-assets` | day6/单细胞通讯可能依赖 |

## 分派建议

- 优先处理：
  - `课程说明.md`
  - `day0_预习.R`
  - `讲解视频/day0_预习.mp4`
  - `装包.html`
  - `GPL570-55999.txt`
  - `REACTOME_MITOPHAGY.v7.5.1.gmt`
- 第二批处理：
  - `day1_clear.R` + `讲解视频/day1_clear.mp4`
  - `day2_diff.R` + `讲解视频/day2-diff.mp4`
  - `merge.preNorm.txt`、`merge.normalzie.txt`
  - `gene_rfe_rf.Rdata`、`genecoef.csv`、`pred_logistic.Rdata`
- 暂缓处理：
  - `scRNA/` 大目录，等 day6 学到时再展开。
  - `答疑视频/`，等主课笔记完成后作为 FAQ 补充。
  - 大型压缩包和 RData，等明确要运行或核查结果时再载入。
- 需要人工确认：
  - 是否先批量 ASR 所有讲解视频，还是按 day0 -> day1 顺序逐个转录。
  - 是否需要实际运行 R 脚本；如果运行，需要确认 R 包安装环境、网络和计算时间。
  - `merge.normalzie.txt` 文件名疑似拼写错误，应保留原名但在笔记中标注。

## 当前已生成衍生产物

- `outputs/claude/stroke_mito/course-slices/stroke_mito-course-overview.md`
- `outputs/claude/stroke_mito/code-assets/day0-prestudy-code-card.md`
- `outputs/claude/stroke_mito/code-assets/r-package-install-sop.md`
- `outputs/claude/stroke_mito/qc/day0-code-qc-report.md`
- `outputs/asr/stroke_mito/day0-asr-attempt.md`

## 下一步

1. 使用更快 ASR 策略重新处理 `讲解视频/day0_预习.mp4`：小模型或分段转录。
2. 继续解析 `day1_clear.R`，建立 day1 数据清洗/去批次代码卡。
3. 把 `r-package-install-sop.md` 中的包清单与 day0-day6 脚本实际调用做交叉核对。
