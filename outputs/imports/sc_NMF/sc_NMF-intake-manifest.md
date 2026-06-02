# 资料摄入清单：sc_NMF

## 基本信息

- 任务名：sc_NMF 教学资料摄入检查
- 建立日期：2026-05-21
- 所属课程/项目：sc_NMF
- 处理人/Agent：n_medical 资料摄入 Agent + 主控 Agent
- 来源目录：`/mnt/c/baiduyun/sc_NMF(1)`
- 原始目录处理方式：只读；未复制、未修改、未转录

## 文件类型统计

| 类型 | 数量 |
|---|---:|
| 讲义/文档/PDF | 38 |
| 表格/文本/基因集 | 33 |
| 数据/压缩包 | 28 |
| 视频 | 16 |
| 代码/脚本 | 10 |
| R 会话文件 | 2 |
| 其他 | 1 |

## 视频概览

- 视频数量：16
- 总时长：06:32:01
- 外部字幕文件：未发现 `.srt/.vtt/.ass/.ssa`
- 内嵌字幕流：本次 ffprobe 未发现字幕流
- 后续处理建议：如需学习视频内容，使用 `02-video-transcript-agent` 进行 ASR。

## 资料清单

| 文件名 | 文件类型 | 来源路径 | 是否 OCR | 是否字幕/ASR | 是否含代码 | 是否含表格/变量 | 推荐 subagent | 建议存放位置 | 备注 |
|---|---|---|---|---|---|---|---|---|---|
| .RData | R 会话文件 | `/mnt/c/baiduyun/sc_NMF(1)/.RData` | 否 | 否 | 否 | 否 | 01-ingestion-agent | `outputs/imports/sc_NMF` |  |
| .Rhistory | R 会话文件 | `/mnt/c/baiduyun/sc_NMF(1)/.Rhistory` | 否 | 否 | 否 | 否 | 01-ingestion-agent | `outputs/imports/sc_NMF` |  |
| ACRG.Rdata | 数据/压缩包 | `/mnt/c/baiduyun/sc_NMF(1)/ACRG.Rdata` | 否 | 否 | 否 | 否 | 10-bioinformatics-agent / 05-code-assets-agent | `raw/09-archive 或 outputs/imports/sc_NMF` |  |
| AGGREPHAGY.Rproj | 其他 | `/mnt/c/baiduyun/sc_NMF(1)/AGGREPHAGY.Rproj` | 否 | 否 | 是 | 否 | 05-code-assets-agent | `outputs/claude/sc_NMF/code-assets` |  |
| CAF_subtype.txt | 表格/文本/基因集 | `/mnt/c/baiduyun/sc_NMF(1)/CAF_subtype.txt` | 否 | 否 | 否 | 是 | 05-code-assets-agent / 10-bioinformatics-agent | `outputs/claude/sc_NMF/data-assets` |  |
| CAF_subtype.xlsx | 表格/文本/基因集 | `/mnt/c/baiduyun/sc_NMF(1)/CAF_subtype.xlsx` | 否 | 否 | 否 | 是 | 05-code-assets-agent / 10-bioinformatics-agent | `outputs/claude/sc_NMF/data-assets` |  |
| CAF_分型.pdf | 讲义/文档/PDF | `/mnt/c/baiduyun/sc_NMF(1)/CAF_分型.pdf` | 是 | 否 | 否 | 否 | 03-course-slicing-agent / 04-medical-extraction-agent | `outputs/claude/sc_NMF/source-notes` |  |
| CD8_subtype.txt | 表格/文本/基因集 | `/mnt/c/baiduyun/sc_NMF(1)/CD8_subtype.txt` | 否 | 否 | 否 | 是 | 05-code-assets-agent / 10-bioinformatics-agent | `outputs/claude/sc_NMF/data-assets` |  |
| CLASSICAL_M1_VS_ALTERNATIVE_M2_MACROPHAGE_DN.gmt | 表格/文本/基因集 | `/mnt/c/baiduyun/sc_NMF(1)/CLASSICAL_M1_VS_ALTERNATIVE_M2_MACROPHAGE_DN.gmt` | 否 | 否 | 否 | 是 | 05-code-assets-agent / 10-bioinformatics-agent | `outputs/claude/sc_NMF/data-assets` |  |
| CLASSICAL_M1_VS_ALTERNATIVE_M2_MACROPHAGE_UP.gmt | 表格/文本/基因集 | `/mnt/c/baiduyun/sc_NMF(1)/CLASSICAL_M1_VS_ALTERNATIVE_M2_MACROPHAGE_UP.gmt` | 否 | 否 | 否 | 是 | 05-code-assets-agent / 10-bioinformatics-agent | `outputs/claude/sc_NMF/data-assets` |  |
| GSE14323-GPL571_series_matrix.txt.gz | 数据/压缩包 | `/mnt/c/baiduyun/sc_NMF(1)/GSE14323-GPL571_series_matrix.txt.gz` | 否 | 否 | 否 | 否 | 10-bioinformatics-agent / 05-code-assets-agent | `raw/09-archive 或 outputs/imports/sc_NMF` |  |
| GSE14323-GPL96_series_matrix.txt.gz | 数据/压缩包 | `/mnt/c/baiduyun/sc_NMF(1)/GSE14323-GPL96_series_matrix.txt.gz` | 否 | 否 | 否 | 否 | 10-bioinformatics-agent / 05-code-assets-agent | `raw/09-archive 或 outputs/imports/sc_NMF` |  |
| GSM5101013_Pt1_Normal_CountMatrix.txt | 表格/文本/基因集 | `/mnt/c/baiduyun/sc_NMF(1)/GSM5101013_Pt1_Normal_CountMatrix.txt` | 否 | 否 | 否 | 是 | 05-code-assets-agent / 10-bioinformatics-agent | `outputs/claude/sc_NMF/data-assets` |  |
| GSM5101014_Pt1_Superficial_CountMatrix.txt | 表格/文本/基因集 | `/mnt/c/baiduyun/sc_NMF(1)/GSM5101014_Pt1_Superficial_CountMatrix.txt` | 否 | 否 | 否 | 是 | 05-code-assets-agent / 10-bioinformatics-agent | `outputs/claude/sc_NMF/data-assets` |  |
| GSM5101015_Pt1_Deep_CountMatrix.txt | 表格/文本/基因集 | `/mnt/c/baiduyun/sc_NMF(1)/GSM5101015_Pt1_Deep_CountMatrix.txt` | 否 | 否 | 否 | 是 | 05-code-assets-agent / 10-bioinformatics-agent | `outputs/claude/sc_NMF/data-assets` |  |
| ICB_TIDE.pdf | 讲义/文档/PDF | `/mnt/c/baiduyun/sc_NMF(1)/ICB_TIDE.pdf` | 是 | 否 | 否 | 否 | 03-course-slicing-agent / 04-medical-extraction-agent | `outputs/claude/sc_NMF/source-notes` |  |
| ICB_dotplot.pdf | 讲义/文档/PDF | `/mnt/c/baiduyun/sc_NMF(1)/ICB_dotplot.pdf` | 是 | 否 | 否 | 否 | 03-course-slicing-agent / 04-medical-extraction-agent | `outputs/claude/sc_NMF/source-notes` |  |
| ICB——TCGA.pdf | 讲义/文档/PDF | `/mnt/c/baiduyun/sc_NMF(1)/ICB——TCGA.pdf` | 是 | 否 | 否 | 否 | 03-course-slicing-agent / 04-medical-extraction-agent | `outputs/claude/sc_NMF/source-notes` |  |
| M1M2.pdf | 讲义/文档/PDF | `/mnt/c/baiduyun/sc_NMF(1)/M1M2.pdf` | 是 | 否 | 否 | 否 | 03-course-slicing-agent / 04-medical-extraction-agent | `outputs/claude/sc_NMF/source-notes` |  |
| REACTOME_AGGREPHAGY.v7.5.1.gmt | 表格/文本/基因集 | `/mnt/c/baiduyun/sc_NMF(1)/REACTOME_AGGREPHAGY.v7.5.1.gmt` | 否 | 否 | 否 | 是 | 05-code-assets-agent / 10-bioinformatics-agent | `outputs/claude/sc_NMF/data-assets` |  |
| CD8_scenic.pdf | 讲义/文档/PDF | `/mnt/c/baiduyun/sc_NMF(1)/SCENIC/CD8_scenic.pdf` | 是 | 否 | 否 | 否 | 03-course-slicing-agent / 04-medical-extraction-agent | `outputs/claude/sc_NMF/source-notes` |  |
| hg19-500bp-upstream-7species.mc9nr.feather | 数据/压缩包 | `/mnt/c/baiduyun/sc_NMF(1)/SCENIC/SCENIC/hg19-500bp-upstream-7species.mc9nr.feather` | 否 | 否 | 否 | 否 | 10-bioinformatics-agent / 05-code-assets-agent | `raw/09-archive 或 outputs/imports/sc_NMF` |  |
| hg19-tss-centered-10kb-7species.mc9nr.feather | 数据/压缩包 | `/mnt/c/baiduyun/sc_NMF(1)/SCENIC/SCENIC/hg19-tss-centered-10kb-7species.mc9nr.feather` | 否 | 否 | 否 | 否 | 10-bioinformatics-agent / 05-code-assets-agent | `raw/09-archive 或 outputs/imports/sc_NMF` |  |
| dotplot_mac.pdf | 讲义/文档/PDF | `/mnt/c/baiduyun/sc_NMF(1)/SCENIC/dotplot_mac.pdf` | 是 | 否 | 否 | 否 | 03-course-slicing-agent / 04-medical-extraction-agent | `outputs/claude/sc_NMF/source-notes` |  |
| 1.1_genesKept.Rds | 数据/压缩包 | `/mnt/c/baiduyun/sc_NMF(1)/SCENIC/int/1.1_genesKept.Rds` | 否 | 否 | 否 | 否 | 10-bioinformatics-agent / 05-code-assets-agent | `raw/09-archive 或 outputs/imports/sc_NMF` |  |
| 1.2_corrMat.Rds | 数据/压缩包 | `/mnt/c/baiduyun/sc_NMF(1)/SCENIC/int/1.2_corrMat.Rds` | 否 | 否 | 否 | 否 | 10-bioinformatics-agent / 05-code-assets-agent | `raw/09-archive 或 outputs/imports/sc_NMF` |  |
| cellInfo.Rds | 数据/压缩包 | `/mnt/c/baiduyun/sc_NMF(1)/SCENIC/int/cellInfo.Rds` | 否 | 否 | 否 | 否 | 10-bioinformatics-agent / 05-code-assets-agent | `raw/09-archive 或 outputs/imports/sc_NMF` |  |
| mac_metabolism.pdf | 讲义/文档/PDF | `/mnt/c/baiduyun/sc_NMF(1)/SCENIC/mac_metabolism.pdf` | 是 | 否 | 否 | 否 | 03-course-slicing-agent / 04-medical-extraction-agent | `outputs/claude/sc_NMF/source-notes` |  |
| scenicOptions.Rds | 数据/压缩包 | `/mnt/c/baiduyun/sc_NMF(1)/SCENIC/scenicOptions.Rds` | 否 | 否 | 否 | 否 | 10-bioinformatics-agent / 05-code-assets-agent | `raw/09-archive 或 outputs/imports/sc_NMF` |  |
| scenic_fibro.pdf | 讲义/文档/PDF | `/mnt/c/baiduyun/sc_NMF(1)/SCENIC/scenic_fibro.pdf` | 是 | 否 | 否 | 否 | 03-course-slicing-agent / 04-medical-extraction-agent | `outputs/claude/sc_NMF/source-notes` |  |
| STAD_tpm.Rdata | 数据/压缩包 | `/mnt/c/baiduyun/sc_NMF(1)/STAD_tpm.Rdata` | 否 | 否 | 否 | 否 | 10-bioinformatics-agent / 05-code-assets-agent | `raw/09-archive 或 outputs/imports/sc_NMF` |  |
| TCGA-STAD.htseq_fpkm.tsv | 表格/文本/基因集 | `/mnt/c/baiduyun/sc_NMF(1)/TCGA-STAD.htseq_fpkm.tsv` | 否 | 否 | 否 | 是 | 05-code-assets-agent / 10-bioinformatics-agent | `outputs/claude/sc_NMF/data-assets` |  |
| TCGA-STAD.survival.tsv | 表格/文本/基因集 | `/mnt/c/baiduyun/sc_NMF(1)/TCGA-STAD.survival.tsv` | 否 | 否 | 否 | 是 | 05-code-assets-agent / 10-bioinformatics-agent | `outputs/claude/sc_NMF/data-assets` |  |
| TIDE_ACRG_output.csv | 表格/文本/基因集 | `/mnt/c/baiduyun/sc_NMF(1)/TIDE_ACRG_output.csv` | 否 | 否 | 否 | 是 | 05-code-assets-agent / 10-bioinformatics-agent | `outputs/claude/sc_NMF/data-assets` |  |
| TIDE_input.txt | 表格/文本/基因集 | `/mnt/c/baiduyun/sc_NMF(1)/TIDE_input.txt` | 否 | 否 | 否 | 是 | 05-code-assets-agent / 10-bioinformatics-agent | `outputs/claude/sc_NMF/data-assets` |  |
| TIDE_output.csv | 表格/文本/基因集 | `/mnt/c/baiduyun/sc_NMF(1)/TIDE_output.csv` | 否 | 否 | 否 | 是 | 05-code-assets-agent / 10-bioinformatics-agent | `outputs/claude/sc_NMF/data-assets` |  |
| TME_gene.txt | 表格/文本/基因集 | `/mnt/c/baiduyun/sc_NMF(1)/TME_gene.txt` | 否 | 否 | 否 | 是 | 05-code-assets-agent / 10-bioinformatics-agent | `outputs/claude/sc_NMF/data-assets` |  |
| T_subtype.pdf | 讲义/文档/PDF | `/mnt/c/baiduyun/sc_NMF(1)/T_subtype.pdf` | 是 | 否 | 否 | 否 | 03-course-slicing-agent / 04-medical-extraction-agent | `outputs/claude/sc_NMF/source-notes` |  |
| Tcell_subtype.pdf | 讲义/文档/PDF | `/mnt/c/baiduyun/sc_NMF(1)/Tcell_subtype.pdf` | 是 | 否 | 否 | 否 | 03-course-slicing-agent / 04-medical-extraction-agent | `outputs/claude/sc_NMF/source-notes` |  |
| Texhau.xlsx | 表格/文本/基因集 | `/mnt/c/baiduyun/sc_NMF(1)/Texhau.xlsx` | 否 | 否 | 否 | 是 | 05-code-assets-agent / 10-bioinformatics-agent | `outputs/claude/sc_NMF/data-assets` |  |
| aggre.rar | 数据/压缩包 | `/mnt/c/baiduyun/sc_NMF(1)/aggre.rar` | 否 | 否 | 否 | 否 | 10-bioinformatics-agent / 05-code-assets-agent | `raw/09-archive 或 outputs/imports/sc_NMF` |  |
| aggre_celltype.txt | 表格/文本/基因集 | `/mnt/c/baiduyun/sc_NMF(1)/aggre_celltype.txt` | 否 | 否 | 否 | 是 | 05-code-assets-agent / 10-bioinformatics-agent | `outputs/claude/sc_NMF/data-assets` |  |
| aggre_celltype.xlsx | 表格/文本/基因集 | `/mnt/c/baiduyun/sc_NMF(1)/aggre_celltype.xlsx` | 否 | 否 | 否 | 是 | 05-code-assets-agent / 10-bioinformatics-agent | `outputs/claude/sc_NMF/data-assets` |  |
| all_cell_chat_pubble.pdf | 讲义/文档/PDF | `/mnt/c/baiduyun/sc_NMF(1)/all_cell_chat_pubble.pdf` | 是 | 否 | 否 | 否 | 03-course-slicing-agent / 04-medical-extraction-agent | `outputs/claude/sc_NMF/source-notes` |  |
| all_cellchat.pdf | 讲义/文档/PDF | `/mnt/c/baiduyun/sc_NMF(1)/all_cellchat.pdf` | 是 | 否 | 否 | 否 | 03-course-slicing-agent / 04-medical-extraction-agent | `outputs/claude/sc_NMF/source-notes` |  |
| allcell_chat.pdf | 讲义/文档/PDF | `/mnt/c/baiduyun/sc_NMF(1)/allcell_chat.pdf` | 是 | 否 | 否 | 否 | 03-course-slicing-agent / 04-medical-extraction-agent | `outputs/claude/sc_NMF/source-notes` |  |
| cell_interaction.pdf | 讲义/文档/PDF | `/mnt/c/baiduyun/sc_NMF(1)/cell_interaction.pdf` | 是 | 否 | 否 | 否 | 03-course-slicing-agent / 04-medical-extraction-agent | `outputs/claude/sc_NMF/source-notes` |  |
| cell_interaction_fibro_epi.pdf | 讲义/文档/PDF | `/mnt/c/baiduyun/sc_NMF(1)/cell_interaction_fibro_epi.pdf` | 是 | 否 | 否 | 否 | 03-course-slicing-agent / 04-medical-extraction-agent | `outputs/claude/sc_NMF/source-notes` |  |
| cellchat.csv | 表格/文本/基因集 | `/mnt/c/baiduyun/sc_NMF(1)/cellchat.csv` | 否 | 否 | 否 | 是 | 05-code-assets-agent / 10-bioinformatics-agent | `outputs/claude/sc_NMF/data-assets` |  |
| cellchat_caf_epi.pdf | 讲义/文档/PDF | `/mnt/c/baiduyun/sc_NMF(1)/cellchat_caf_epi.pdf` | 是 | 否 | 否 | 否 | 03-course-slicing-agent / 04-medical-extraction-agent | `outputs/claude/sc_NMF/source-notes` |  |
| co-inhibi.txt | 表格/文本/基因集 | `/mnt/c/baiduyun/sc_NMF(1)/co-inhibi.txt` | 否 | 否 | 否 | 是 | 05-code-assets-agent / 10-bioinformatics-agent | `outputs/claude/sc_NMF/data-assets` |  |
| co-stimu.txt | 表格/文本/基因集 | `/mnt/c/baiduyun/sc_NMF(1)/co-stimu.txt` | 否 | 否 | 否 | 是 | 05-code-assets-agent / 10-bioinformatics-agent | `outputs/claude/sc_NMF/data-assets` |  |
| day0_pre_study.R | 代码/脚本 | `/mnt/c/baiduyun/sc_NMF(1)/day0_pre_study.R` | 否 | 否 | 是 | 否 | 05-code-assets-agent | `outputs/claude/sc_NMF/code-assets` |  |
| day0_pre_study_2.R | 代码/脚本 | `/mnt/c/baiduyun/sc_NMF(1)/day0_pre_study_2.R` | 否 | 否 | 是 | 否 | 05-code-assets-agent | `outputs/claude/sc_NMF/code-assets` |  |
| day1_pipeline.R | 代码/脚本 | `/mnt/c/baiduyun/sc_NMF(1)/day1_pipeline.R` | 否 | 否 | 是 | 否 | 05-code-assets-agent | `outputs/claude/sc_NMF/code-assets` |  |
| day2_CAF.R | 代码/脚本 | `/mnt/c/baiduyun/sc_NMF(1)/day2_CAF.R` | 否 | 否 | 是 | 否 | 05-code-assets-agent | `outputs/claude/sc_NMF/code-assets` |  |
| day3_T.R | 代码/脚本 | `/mnt/c/baiduyun/sc_NMF(1)/day3_T.R` | 否 | 否 | 是 | 否 | 05-code-assets-agent | `outputs/claude/sc_NMF/code-assets` |  |
| day4_2_Bcell.R | 代码/脚本 | `/mnt/c/baiduyun/sc_NMF(1)/day4_2_Bcell.R` | 否 | 否 | 是 | 否 | 05-code-assets-agent | `outputs/claude/sc_NMF/code-assets` |  |
| day4_Mac.R | 代码/脚本 | `/mnt/c/baiduyun/sc_NMF(1)/day4_Mac.R` | 否 | 否 | 是 | 否 | 05-code-assets-agent | `outputs/claude/sc_NMF/code-assets` |  |
| day5_bulk.R | 代码/脚本 | `/mnt/c/baiduyun/sc_NMF(1)/day5_bulk.R` | 否 | 否 | 是 | 否 | 05-code-assets-agent | `outputs/claude/sc_NMF/code-assets` |  |
| day6_ICB.R | 代码/脚本 | `/mnt/c/baiduyun/sc_NMF(1)/day6_ICB.R` | 否 | 否 | 是 | 否 | 05-code-assets-agent | `outputs/claude/sc_NMF/code-assets` |  |
| deg_B_cell.csv | 表格/文本/基因集 | `/mnt/c/baiduyun/sc_NMF(1)/deg_B_cell.csv` | 否 | 否 | 否 | 是 | 05-code-assets-agent / 10-bioinformatics-agent | `outputs/claude/sc_NMF/data-assets` |  |
| deg_cd8T.csv | 表格/文本/基因集 | `/mnt/c/baiduyun/sc_NMF(1)/deg_cd8T.csv` | 否 | 否 | 否 | 是 | 05-code-assets-agent / 10-bioinformatics-agent | `outputs/claude/sc_NMF/data-assets` |  |
| deg_fibro.csv | 表格/文本/基因集 | `/mnt/c/baiduyun/sc_NMF(1)/deg_fibro.csv` | 否 | 否 | 否 | 是 | 05-code-assets-agent / 10-bioinformatics-agent | `outputs/claude/sc_NMF/data-assets` |  |
| deg_mac.csv | 表格/文本/基因集 | `/mnt/c/baiduyun/sc_NMF(1)/deg_mac.csv` | 否 | 否 | 否 | 是 | 05-code-assets-agent / 10-bioinformatics-agent | `outputs/claude/sc_NMF/data-assets` |  |
| dotplot_km.pdf | 讲义/文档/PDF | `/mnt/c/baiduyun/sc_NMF(1)/dotplot_km.pdf` | 是 | 否 | 否 | 否 | 03-course-slicing-agent / 04-medical-extraction-agent | `outputs/claude/sc_NMF/source-notes` |  |
| example.pdf | 讲义/文档/PDF | `/mnt/c/baiduyun/sc_NMF(1)/example.pdf` | 是 | 否 | 否 | 否 | 03-course-slicing-agent / 04-medical-extraction-agent | `outputs/claude/sc_NMF/source-notes` |  |
| expTime.txt | 表格/文本/基因集 | `/mnt/c/baiduyun/sc_NMF(1)/expTime.txt` | 否 | 否 | 否 | 是 | 05-code-assets-agent / 10-bioinformatics-agent | `outputs/claude/sc_NMF/data-assets` |  |
| expTime_acrg.txt | 表格/文本/基因集 | `/mnt/c/baiduyun/sc_NMF(1)/expTime_acrg.txt` | 否 | 否 | 否 | 是 | 05-code-assets-agent / 10-bioinformatics-agent | `outputs/claude/sc_NMF/data-assets` |  |
| expcli_IMvigor210.Rdata | 数据/压缩包 | `/mnt/c/baiduyun/sc_NMF(1)/expcli_IMvigor210.Rdata` | 否 | 否 | 否 | 否 | 10-bioinformatics-agent / 05-code-assets-agent | `raw/09-archive 或 outputs/imports/sc_NMF` |  |
| gtf_df.Rdata | 数据/压缩包 | `/mnt/c/baiduyun/sc_NMF(1)/gtf_df.Rdata` | 否 | 否 | 否 | 否 | 10-bioinformatics-agent / 05-code-assets-agent | `raw/09-archive 或 outputs/imports/sc_NMF` |  |
| TUBA1A+B_cell-C2.pdf | 讲义/文档/PDF | `/mnt/c/baiduyun/sc_NMF(1)/k_m/TUBA1A+B_cell-C2.pdf` | 是 | 否 | 否 | 否 | 03-course-slicing-agent / 04-medical-extraction-agent | `outputs/claude/sc_NMF/source-notes` |  |
| TUBA1A+CAF-C2.pdf | 讲义/文档/PDF | `/mnt/c/baiduyun/sc_NMF(1)/k_m/TUBA1A+CAF-C2.pdf` | 是 | 否 | 否 | 否 | 03-course-slicing-agent / 04-medical-extraction-agent | `outputs/claude/sc_NMF/source-notes` |  |
| TUBB4B+B_cell-C1.pdf | 讲义/文档/PDF | `/mnt/c/baiduyun/sc_NMF(1)/k_m/TUBB4B+B_cell-C1.pdf` | 是 | 否 | 否 | 否 | 03-course-slicing-agent / 04-medical-extraction-agent | `outputs/claude/sc_NMF/source-notes` |  |
| TUBB4B+CAF-C1.pdf | 讲义/文档/PDF | `/mnt/c/baiduyun/sc_NMF(1)/k_m/TUBB4B+CAF-C1.pdf` | 是 | 否 | 否 | 否 | 03-course-slicing-agent / 04-medical-extraction-agent | `outputs/claude/sc_NMF/source-notes` |  |
| TUBB4B+CD8+T_cells-C2.pdf | 讲义/文档/PDF | `/mnt/c/baiduyun/sc_NMF(1)/k_m/TUBB4B+CD8+T_cells-C2.pdf` | 是 | 否 | 否 | 否 | 03-course-slicing-agent / 04-medical-extraction-agent | `outputs/claude/sc_NMF/source-notes` |  |
| VCP+Mac_C1.pdf | 讲义/文档/PDF | `/mnt/c/baiduyun/sc_NMF(1)/k_m/VCP+Mac_C1.pdf` | 是 | 否 | 否 | 否 | 03-course-slicing-agent / 04-medical-extraction-agent | `outputs/claude/sc_NMF/source-notes` |  |
| PARK7+CD8+T_cells-C1.pdf | 讲义/文档/PDF | `/mnt/c/baiduyun/sc_NMF(1)/k_m_acrg/PARK7+CD8+T_cells-C1.pdf` | 是 | 否 | 否 | 否 | 03-course-slicing-agent / 04-medical-extraction-agent | `outputs/claude/sc_NMF/source-notes` |  |
| TUBA1A+CAF-C2.pdf | 讲义/文档/PDF | `/mnt/c/baiduyun/sc_NMF(1)/k_m_acrg/TUBA1A+CAF-C2.pdf` | 是 | 否 | 否 | 否 | 03-course-slicing-agent / 04-medical-extraction-agent | `outputs/claude/sc_NMF/source-notes` |  |
| TUBA1A+CD8+T_cells-C4.pdf | 讲义/文档/PDF | `/mnt/c/baiduyun/sc_NMF(1)/k_m_acrg/TUBA1A+CD8+T_cells-C4.pdf` | 是 | 否 | 否 | 否 | 03-course-slicing-agent / 04-medical-extraction-agent | `outputs/claude/sc_NMF/source-notes` |  |
| TUBB4B+B_cell-C1.pdf | 讲义/文档/PDF | `/mnt/c/baiduyun/sc_NMF(1)/k_m_acrg/TUBB4B+B_cell-C1.pdf` | 是 | 否 | 否 | 否 | 03-course-slicing-agent / 04-medical-extraction-agent | `outputs/claude/sc_NMF/source-notes` |  |
| TUBB4B+CAF-C1.pdf | 讲义/文档/PDF | `/mnt/c/baiduyun/sc_NMF(1)/k_m_acrg/TUBB4B+CAF-C1.pdf` | 是 | 否 | 否 | 否 | 03-course-slicing-agent / 04-medical-extraction-agent | `outputs/claude/sc_NMF/source-notes` |  |
| TUBB4B+CD8+T_cells-C2.pdf | 讲义/文档/PDF | `/mnt/c/baiduyun/sc_NMF(1)/k_m_acrg/TUBB4B+CD8+T_cells-C2.pdf` | 是 | 否 | 否 | 否 | 03-course-slicing-agent / 04-medical-extraction-agent | `outputs/claude/sc_NMF/source-notes` |  |
| VCP+Mac_C1.pdf | 讲义/文档/PDF | `/mnt/c/baiduyun/sc_NMF(1)/k_m_acrg/VCP+Mac_C1.pdf` | 是 | 否 | 否 | 否 | 03-course-slicing-agent / 04-medical-extraction-agent | `outputs/claude/sc_NMF/source-notes` |  |
| kegg.pdf | 讲义/文档/PDF | `/mnt/c/baiduyun/sc_NMF(1)/kegg.pdf` | 是 | 否 | 否 | 否 | 03-course-slicing-agent / 04-medical-extraction-agent | `outputs/claude/sc_NMF/source-notes` |  |
| logistic_TIDE_acrg.txt | 表格/文本/基因集 | `/mnt/c/baiduyun/sc_NMF(1)/logistic_TIDE_acrg.txt` | 否 | 否 | 否 | 是 | 05-code-assets-agent / 10-bioinformatics-agent | `outputs/claude/sc_NMF/data-assets` |  |
| logistic_TIDE_tcga.txt | 表格/文本/基因集 | `/mnt/c/baiduyun/sc_NMF(1)/logistic_TIDE_tcga.txt` | 否 | 否 | 否 | 是 | 05-code-assets-agent / 10-bioinformatics-agent | `outputs/claude/sc_NMF/data-assets` |  |
| m1m2.Rdata | 数据/压缩包 | `/mnt/c/baiduyun/sc_NMF(1)/m1m2.Rdata` | 否 | 否 | 否 | 否 | 10-bioinformatics-agent / 05-code-assets-agent | `raw/09-archive 或 outputs/imports/sc_NMF` |  |
| markergene.xlsx | 表格/文本/基因集 | `/mnt/c/baiduyun/sc_NMF(1)/markergene.xlsx` | 否 | 否 | 否 | 是 | 05-code-assets-agent / 10-bioinformatics-agent | `outputs/claude/sc_NMF/data-assets` |  |
| barcodes.tsv.gz | 数据/压缩包 | `/mnt/c/baiduyun/sc_NMF(1)/pre_study/CT/barcodes.tsv.gz` | 否 | 否 | 否 | 否 | 10-bioinformatics-agent / 05-code-assets-agent | `raw/09-archive 或 outputs/imports/sc_NMF` |  |
| features.tsv.gz | 数据/压缩包 | `/mnt/c/baiduyun/sc_NMF(1)/pre_study/CT/features.tsv.gz` | 否 | 否 | 否 | 否 | 10-bioinformatics-agent / 05-code-assets-agent | `raw/09-archive 或 outputs/imports/sc_NMF` |  |
| matrix.mtx.gz | 数据/压缩包 | `/mnt/c/baiduyun/sc_NMF(1)/pre_study/CT/matrix.mtx.gz` | 否 | 否 | 否 | 否 | 10-bioinformatics-agent / 05-code-assets-agent | `raw/09-archive 或 outputs/imports/sc_NMF` |  |
| GSE84402_series_matrix.txt.gz | 数据/压缩包 | `/mnt/c/baiduyun/sc_NMF(1)/pre_study/GSE84402_series_matrix.txt.gz` | 否 | 否 | 否 | 否 | 10-bioinformatics-agent / 05-code-assets-agent | `raw/09-archive 或 outputs/imports/sc_NMF` |  |
| barcodes.tsv.gz | 数据/压缩包 | `/mnt/c/baiduyun/sc_NMF(1)/pre_study/PR/barcodes.tsv.gz` | 否 | 否 | 否 | 否 | 10-bioinformatics-agent / 05-code-assets-agent | `raw/09-archive 或 outputs/imports/sc_NMF` |  |
| features.tsv.gz | 数据/压缩包 | `/mnt/c/baiduyun/sc_NMF(1)/pre_study/PR/features.tsv.gz` | 否 | 否 | 否 | 否 | 10-bioinformatics-agent / 05-code-assets-agent | `raw/09-archive 或 outputs/imports/sc_NMF` |  |
| matrix.mtx.gz | 数据/压缩包 | `/mnt/c/baiduyun/sc_NMF(1)/pre_study/PR/matrix.mtx.gz` | 否 | 否 | 否 | 否 | 10-bioinformatics-agent / 05-code-assets-agent | `raw/09-archive 或 outputs/imports/sc_NMF` |  |
| scRNA_anno.RDS | 数据/压缩包 | `/mnt/c/baiduyun/sc_NMF(1)/pre_study/scRNA_anno.RDS` | 否 | 否 | 否 | 否 | 10-bioinformatics-agent / 05-code-assets-agent | `raw/09-archive 或 outputs/imports/sc_NMF` |  |
| 推荐所有科研民工掌握的GEO数据库ID转换.pdf | 讲义/文档/PDF | `/mnt/c/baiduyun/sc_NMF(1)/pre_study/推荐所有科研民工掌握的GEO数据库ID转换.pdf` | 是 | 否 | 否 | 否 | 03-course-slicing-agent / 04-medical-extraction-agent | `outputs/claude/sc_NMF/source-notes` |  |
| pseu_fibro.pdf | 讲义/文档/PDF | `/mnt/c/baiduyun/sc_NMF(1)/pseu_fibro.pdf` | 是 | 否 | 否 | 否 | 03-course-slicing-agent / 04-medical-extraction-agent | `outputs/claude/sc_NMF/source-notes` |  |
| refdata_singleR.Rdata | 数据/压缩包 | `/mnt/c/baiduyun/sc_NMF(1)/refdata_singleR.Rdata` | 否 | 否 | 否 | 否 | 10-bioinformatics-agent / 05-code-assets-agent | `raw/09-archive 或 outputs/imports/sc_NMF` |  |
| scRNA_Bcell_NMF.RDS | 数据/压缩包 | `/mnt/c/baiduyun/sc_NMF(1)/scRNA_Bcell_NMF.RDS` | 否 | 否 | 否 | 否 | 10-bioinformatics-agent / 05-code-assets-agent | `raw/09-archive 或 outputs/imports/sc_NMF` |  |
| scRNA_T_NMF.RDS | 数据/压缩包 | `/mnt/c/baiduyun/sc_NMF(1)/scRNA_T_NMF.RDS` | 否 | 否 | 否 | 否 | 10-bioinformatics-agent / 05-code-assets-agent | `raw/09-archive 或 outputs/imports/sc_NMF` |  |
| scRNA_anno.rds | 数据/压缩包 | `/mnt/c/baiduyun/sc_NMF(1)/scRNA_anno.rds` | 否 | 否 | 否 | 否 | 10-bioinformatics-agent / 05-code-assets-agent | `raw/09-archive 或 outputs/imports/sc_NMF` |  |
| scRNA_fibro_NMF.RDS | 数据/压缩包 | `/mnt/c/baiduyun/sc_NMF(1)/scRNA_fibro_NMF.RDS` | 否 | 否 | 否 | 否 | 10-bioinformatics-agent / 05-code-assets-agent | `raw/09-archive 或 outputs/imports/sc_NMF` |  |
| scRNA_mac_NMF.RDS | 数据/压缩包 | `/mnt/c/baiduyun/sc_NMF(1)/scRNA_mac_NMF.RDS` | 否 | 否 | 否 | 否 | 10-bioinformatics-agent / 05-code-assets-agent | `raw/09-archive 或 outputs/imports/sc_NMF` |  |
| time.txt | 表格/文本/基因集 | `/mnt/c/baiduyun/sc_NMF(1)/time.txt` | 否 | 否 | 否 | 是 | 05-code-assets-agent / 10-bioinformatics-agent | `outputs/claude/sc_NMF/data-assets` |  |
| uniCox_acrg.txt | 表格/文本/基因集 | `/mnt/c/baiduyun/sc_NMF(1)/uniCox_acrg.txt` | 否 | 否 | 否 | 是 | 05-code-assets-agent / 10-bioinformatics-agent | `outputs/claude/sc_NMF/data-assets` |  |
| uniCox_tcga.txt | 表格/文本/基因集 | `/mnt/c/baiduyun/sc_NMF(1)/uniCox_tcga.txt` | 否 | 否 | 否 | 是 | 05-code-assets-agent / 10-bioinformatics-agent | `outputs/claude/sc_NMF/data-assets` |  |
| day1_pipeline.mp4 | 视频 | `/mnt/c/baiduyun/sc_NMF(1)/每日视频/day1_pipeline.mp4` | 否 | 需检查字幕；无字幕则 ASR | 否 | 否 | 02-video-transcript-agent | `outputs/asr/sc_NMF` |  |
| day2_CAF.mp4 | 视频 | `/mnt/c/baiduyun/sc_NMF(1)/每日视频/day2_CAF.mp4` | 否 | 需检查字幕；无字幕则 ASR | 否 | 否 | 02-video-transcript-agent | `outputs/asr/sc_NMF` |  |
| day3_Tcells.mp4 | 视频 | `/mnt/c/baiduyun/sc_NMF(1)/每日视频/day3_Tcells.mp4` | 否 | 需检查字幕；无字幕则 ASR | 否 | 否 | 02-video-transcript-agent | `outputs/asr/sc_NMF` |  |
| day4_mac.mp4 | 视频 | `/mnt/c/baiduyun/sc_NMF(1)/每日视频/day4_mac.mp4` | 否 | 需检查字幕；无字幕则 ASR | 否 | 否 | 02-video-transcript-agent | `outputs/asr/sc_NMF` |  |
| day4_part2_Bcells.mp4 | 视频 | `/mnt/c/baiduyun/sc_NMF(1)/每日视频/day4_part2_Bcells.mp4` | 否 | 需检查字幕；无字幕则 ASR | 否 | 否 | 02-video-transcript-agent | `outputs/asr/sc_NMF` |  |
| day5_survival.mp4 | 视频 | `/mnt/c/baiduyun/sc_NMF(1)/每日视频/day5_survival.mp4` | 否 | 需检查字幕；无字幕则 ASR | 否 | 否 | 02-video-transcript-agent | `outputs/asr/sc_NMF` |  |
| day6_ICB.mp4 | 视频 | `/mnt/c/baiduyun/sc_NMF(1)/每日视频/day6_ICB.mp4` | 否 | 需检查字幕；无字幕则 ASR | 否 | 否 | 02-video-transcript-agent | `outputs/asr/sc_NMF` |  |
| pre1.mp4 | 视频 | `/mnt/c/baiduyun/sc_NMF(1)/每日视频/pre1.mp4` | 否 | 需检查字幕；无字幕则 ASR | 否 | 否 | 02-video-transcript-agent | `outputs/asr/sc_NMF` |  |
| pre2.mp4 | 视频 | `/mnt/c/baiduyun/sc_NMF(1)/每日视频/pre2.mp4` | 否 | 需检查字幕；无字幕则 ASR | 否 | 否 | 02-video-transcript-agent | `outputs/asr/sc_NMF` |  |
| 流程图.pptx | 讲义/文档/PDF | `/mnt/c/baiduyun/sc_NMF(1)/流程图.pptx` | 是 | 否 | 否 | 否 | 03-course-slicing-agent / 04-medical-extraction-agent | `outputs/claude/sc_NMF/source-notes` |  |
| day1答疑.mp4 | 视频 | `/mnt/c/baiduyun/sc_NMF(1)/答疑视频/day1答疑.mp4` | 否 | 需检查字幕；无字幕则 ASR | 否 | 否 | 02-video-transcript-agent | `outputs/asr/sc_NMF` |  |
| day2答疑.mp4 | 视频 | `/mnt/c/baiduyun/sc_NMF(1)/答疑视频/day2答疑.mp4` | 否 | 需检查字幕；无字幕则 ASR | 否 | 否 | 02-video-transcript-agent | `outputs/asr/sc_NMF` |  |
| day3答疑.mp4 | 视频 | `/mnt/c/baiduyun/sc_NMF(1)/答疑视频/day3答疑.mp4` | 否 | 需检查字幕；无字幕则 ASR | 否 | 否 | 02-video-transcript-agent | `outputs/asr/sc_NMF` |  |
| day4答疑.mp4 | 视频 | `/mnt/c/baiduyun/sc_NMF(1)/答疑视频/day4答疑.mp4` | 否 | 需检查字幕；无字幕则 ASR | 否 | 否 | 02-video-transcript-agent | `outputs/asr/sc_NMF` |  |
| day5答疑.mp4 | 视频 | `/mnt/c/baiduyun/sc_NMF(1)/答疑视频/day5答疑.mp4` | 否 | 需检查字幕；无字幕则 ASR | 否 | 否 | 02-video-transcript-agent | `outputs/asr/sc_NMF` |  |
| day6答疑.mp4 | 视频 | `/mnt/c/baiduyun/sc_NMF(1)/答疑视频/day6答疑.mp4` | 否 | 需检查字幕；无字幕则 ASR | 否 | 否 | 02-video-transcript-agent | `outputs/asr/sc_NMF` |  |
| day7答疑.mp4 | 视频 | `/mnt/c/baiduyun/sc_NMF(1)/答疑视频/day7答疑.mp4` | 否 | 需检查字幕；无字幕则 ASR | 否 | 否 | 02-video-transcript-agent | `outputs/asr/sc_NMF` |  |
| 装包(new）.html | 代码/脚本 | `/mnt/c/baiduyun/sc_NMF(1)/装包(new）.html` | 否 | 否 | 是 | 否 | 05-code-assets-agent | `outputs/claude/sc_NMF/code-assets` |  |
| 课程说明.md | 讲义/文档/PDF | `/mnt/c/baiduyun/sc_NMF(1)/课程说明.md` | 否 | 否 | 否 | 否 | 03-course-slicing-agent / 04-medical-extraction-agent | `outputs/claude/sc_NMF/source-notes` |  |
| 课程说明.pdf | 讲义/文档/PDF | `/mnt/c/baiduyun/sc_NMF(1)/课程说明.pdf` | 是 | 否 | 否 | 否 | 03-course-slicing-agent / 04-medical-extraction-agent | `outputs/claude/sc_NMF/source-notes` |  |

## 分派建议

- 优先处理：课程说明、流程图、每日视频、对应 `day*.R` 脚本。
- 暂缓处理：大型表达矩阵、RData/RDS、压缩包，等待明确分析目标后再载入。
- 需要人工确认：是否允许长时间运行 ASR；是否使用 `medium` 还是 `large-v3` 模型；是否需要把原始资料复制进 `raw/`。
