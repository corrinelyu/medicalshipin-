# 课程切片：stroke_mito day3 免疫浸润与相关性分析

## 元数据

- 课程名：生信作曲家非肿瘤暑期创新发文计划 ultra / stroke_mito
- 视频名：`day3_immune.mp4`
- 原视频路径：`/home/tingtinglv/n_medical/raw/作曲家 非肿瘤 stroke_mito/讲解视频/day3_immune.mp4`
- ASR 转录稿：`/home/tingtinglv/n_medical/outputs/asr/stroke_mito/day3_immune.md`
- 对应代码文件：`/home/tingtinglv/n_medical/raw/作曲家 非肿瘤 stroke_mito/day3_immune.R`
- 参考代码卡片：`/home/tingtinglv/n_medical/outputs/claude/stroke_mito/code-assets/day3-immune-code-card.md`
- 生成日期：2026-05-31
- 质量状态：基于 ASR + 代码卡的课程切片草稿；ASR 术语和相关性解释仍需对照视频画面与代码运行二次复核

## 切片总览

| 切片 | 约略时间 | 核心主题 | 对应代码/资料 | 入库状态 |
|---|---:|---|---|---|
| 1 | 00:00-01:00 | day3 目标：免疫系统与 mitophagy 的关系 | `day3_immune.R` | 草稿 |
| 2 | 01:00-04:45 | IOBR 安装：GitHub 与本地 zip | `IOBR-master.zip`、`devtools::install_local()` | 草稿 |
| 3 | 04:45-05:35 | CIBERSORT 输出整理与样本顺序检查 | `deconvo_cibersort()`、`identical()` | 草稿 |
| 4 | 05:35-07:25 | mitophagy 基因与 CIBERSORT 免疫细胞相关性 | `psych::corr.test()` | 草稿 |
| 5 | 07:25-08:40 | CIBERSORT 相关热图与生物学讨论 | `ggplot2` 相关热图 | 草稿 |
| 6 | 08:40-10:05 | 诊断基因与 CIBERSORT 免疫细胞相关性 | `gene_rfe_rf.Rdata` | 草稿 |
| 7 | 10:05-12:00 | MCPcounter 免疫浸润估计与相关性 | `deconvo_mcpcounter()` | 草稿 |
| 8 | 12:00-13:00 | 相关性散点图与图形保存 | `ggstatsplot::ggscatterstats()` | 草稿 |
| 9 | 13:00-14:35 | 炎症因子基因集与诊断基因相关性 | `BIOCARTA_INFLAM_PATHWAY` | 草稿 |
| 10 | 14:35-15:50 | 干扰素/TGFβ 等讨论与课程总结 | 炎症通路相关热图 | 草稿 |

## 切片 1：day3 目标：免疫系统与 mitophagy 的关系

- 起止时间戳：约 00:00-01:00
- 核心主题：在 day2 的诊断基因和 mitophagy 差异基础上，进一步探索免疫细胞浸润与线粒体自噬相关基因之间的关系。
- 涉及内容：
  - 免疫细胞浸润是生信分析中常见的扩展分析。
  - 课程将围绕 IOBR 评估免疫细胞，并与 mitophagy/诊断基因做相关性分析。
  - 当前是表达相关和免疫浸润估计，不是机制实验证据。
- 关键词：
  - 免疫浸润
  - mitophagy
  - 线粒体自噬
  - immune microenvironment
  - stroke_mito
- 待核查项：
  - ASR 将“线粒体自噬”识别为“限理体自式/线离体自始”等。
  - ASR 将“生信分析”识别为“生性分析”。

## 切片 2：IOBR 安装：GitHub 与本地 zip

- 起止时间戳：约 01:00-04:45
- 核心主题：说明 IOBR 包较大、依赖多，GitHub 安装不稳定时建议本地 zip 安装。
- 涉及内容：
  - `IOBR` 可从 GitHub 获取。
  - 国内网络访问 GitHub 可能失败或很慢。
  - 课程建议下载 zip 后用 `devtools::install_local('IOBR-master.zip')` 本地安装。
  - 依赖包可能需要先通过 `BiocManager` 安装。
  - raw 目录已有 `IOBR-master.zip`，可作为本地安装来源。
- 关键词：
  - IOBR
  - GitHub
  - devtools
  - install_local
  - BiocManager
  - IOBR-master.zip
- 待核查项：
  - ASR 将 `IOBR` 识别为“LBR/IoBr”。
  - ASR 将 `BiocManager` 识别为“bug manager”。
  - 当前未实际安装或运行 IOBR，代码卡仍为阅读草稿。

## 切片 3：CIBERSORT 输出整理与样本顺序检查

- 起止时间戳：约 04:45-05:35
- 核心主题：运行 CIBERSORT 后整理免疫细胞比例矩阵，并反复检查样本顺序。
- 涉及内容：
  - `IOBR::deconvo_cibersort(eset = rt, arrays = T, perm = 100)`。
  - 输出中 `ID` 是样本名。
  - 删除 `ID` 列，将样本 ID 设为 rownames。
  - 删除后几列统计量或 P 值相关列，得到 22 种免疫细胞比例。
  - 使用 `identical(ciber$ID, rownames(anno))` 和 `identical(rownames(ciber), rownames(anno))` 检查样本顺序。
- 关键词：
  - CIBERSORT
  - deconvo_cibersort
  - ID
  - rownames
  - anno
  - identical
  - immune cell fraction
- 待核查项：
  - ASR 将 CIBERSORT 识别为“Cybersoft/Cybersault”。
  - 代码中 `ciber[, -(23:25)]` 是按列号硬删，正式复用应按列名和输出结构判断。
  - `identical()` 只打印 TRUE/FALSE，正式脚本应失败即停止。

## 切片 4：mitophagy 基因与 CIBERSORT 免疫细胞相关性

- 起止时间戳：约 05:35-07:25
- 核心主题：提取 mitophagy 基因表达，与 CIBERSORT 免疫细胞比例做 Spearman 相关性分析。
- 涉及内容：
  - 读取 `REACTOME_MITOPHAGY.v7.5.1.gmt`。
  - 课程口述仍为 29 个 mitophagy 基因，代码中 `gene[3:31,]`。
  - 将 `rt` 转置为 sample x gene。
  - 检查 CIBERSORT 中全 0 或无变异的免疫细胞列。
  - 删除全 0 的细胞列，如代码卡中列出的 `Plasma_cells_CIBERSORT`、`T_cells_follicular_helper_CIBERSORT`、`Dendritic_cells_resting_CIBERSORT`。
  - `psych::corr.test(rt, ciber, method = "spearman", adjust = "fdr")` 得到相关系数和 FDR 校正 P 值。
- 关键词：
  - REACTOME_MITOPHAGY
  - Spearman
  - FDR
  - corr.test
  - Plasma cells
  - follicular helper T cells
  - resting dendritic cells
- 待核查项：
  - `gene[3:31,]` 是硬编码。
  - 删除列应根据当前输出数据自动判断，而不是固定列号或固定列名。
  - 相关性分析不能解释为因果。

## 切片 5：CIBERSORT 相关热图与生物学讨论

- 起止时间戳：约 07:25-08:40
- 核心主题：将 mitophagy 基因与 CIBERSORT 免疫细胞的相关性画成热图，并提出探索性生物学解释。
- 涉及内容：
  - 将相关系数和 P 值整理成长表。
  - 用 `ggplot2` 绘制相关性热图，显著性用星号标注。
  - 课程重点关注 TOMM40/TOMM20/TOMM22 与 NK 细胞、中性粒细胞等免疫细胞的相关性。
  - 课程中提出：若 mitophagy 相关基因在疾病组下降，可能与中性粒细胞升高、炎症加剧有关。
- 关键词：
  - correlation heatmap
  - TOMM40
  - TOMM20
  - TOMM22
  - NK cells
  - neutrophils
  - inflammation
- 待核查项：
  - ASR 将 neutrophils 识别为“NitroFuel/中性力细胞”。
  - “炎症更剧烈”“机制有意义”属于课程讨论，不能直接作为医学事实入库。

## 切片 6：诊断基因与 CIBERSORT 免疫细胞相关性

- 起止时间戳：约 08:40-10:05
- 核心主题：把 day2 筛选出的 8 个诊断基因单独拿出来，再与 CIBERSORT 免疫细胞做相关性。
- 涉及内容：
  - 载入 `gene_rfe_rf.Rdata`。
  - 仅保留诊断基因表达矩阵。
  - 与 CIBERSORT 结果重新做 Spearman/FDR 相关性分析。
  - 继续关注中性粒细胞等免疫细胞。
  - 转录中 08:59-09:27 出现重复“我和你一起去”，很可能是 ASR 幻觉/背景音误识别，不能使用。
- 关键词：
  - gene_rfe_rf.Rdata
  - diagnostic genes
  - CIBERSORT
  - neutrophils
  - Spearman
  - FDR
- 待核查项：
  - 代码 QC 已标注：`gene` 变量在 mitophagy/诊断基因/炎症基因之间复用，容易接错对象。
  - ASR 重复句应忽略，不能当作课程内容。

## 切片 7：MCPcounter 免疫浸润估计与相关性

- 起止时间戳：约 10:05-12:00
- 核心主题：用 MCPcounter 作为第二种免疫浸润估计方法，与 CIBERSORT 结果互相印证。
- 涉及内容：
  - `IOBR::deconvo_mcpcounter(eset = rt)`。
  - MCPcounter 更接近绝对丰度/绝对分数，CIBERSORT 是相对比例。
  - 删除 `ID` 列并设置 rownames。
  - 检查样本顺序。
  - 对外周血/PBMC 数据，代码中删除 Endothelial cells 和 Fibroblasts 相关列。
  - 重新做 mitophagy/诊断基因与 MCPcounter 免疫得分的相关性。
- 关键词：
  - MCPcounter
  - deconvo_mcpcounter
  - absolute score
  - CIBERSORT
  - PBMC
  - endothelial cells
  - fibroblasts
- 待核查项：
  - ASR 将 MCPcounter 识别为“MCB counter”。
  - ASR 将 peripheral blood/PBMC 识别为“万手雪/PBMC”。
  - 删除 Endothelial/Fibroblasts 需要记录理由，不能盲目照抄。

## 切片 8：相关性散点图与图形保存

- 起止时间戳：约 12:00-13:00
- 核心主题：用散点图进一步展示关键基因与免疫细胞之间的相关关系，并提醒需要保存图形。
- 涉及内容：
  - `ggstatsplot::ggscatterstats()`。
  - 示例：`TOMM20` 与 `Neutrophils_MCPcounter`、`T_cells_MCPcounter`。
  - 课程提醒不是每张图都在示范中保存，但实际整理时要保存关键图。
- 关键词：
  - ggstatsplot
  - ggscatterstats
  - TOMM20
  - Neutrophils_MCPcounter
  - T_cells_MCPcounter
  - scatter plot
- 待核查项：
  - ASR 将 ggstatsplot 识别为“GG State Plot”。
  - 绘图前必须确认目标基因和免疫细胞列存在且非全 0。

## 切片 9：炎症因子基因集与诊断基因相关性

- 起止时间戳：约 13:00-14:35
- 核心主题：读取炎症相关基因集，分析炎症因子与诊断基因/mitophagy 关键基因的相关性。
- 涉及内容：
  - 读取 `BIOCARTA_INFLAM_PATHWAY.v7.5.1.gmt`。
  - 提取炎症因子相关基因表达矩阵。
  - 载入 day2 诊断基因。
  - 反复用 `identical()` 确认样本顺序。
  - 使用 Spearman/FDR 相关性分析。
  - 课程提到白细胞抗原、TGFβ/TGFβ1、干扰素等炎症相关方向。
- 关键词：
  - BIOCARTA_INFLAM_PATHWAY
  - inflammatory factors
  - interferon
  - TGFβ
  - leukocyte antigen
  - Spearman
  - FDR
- 待核查项：
  - ASR 将“炎症因子”识别为“言性/严性因子”，将“基因集”识别为“数语集”。
  - 代码 QC 已标注：炎症部分 `rt2` 可能未正确使用诊断基因，需要实际核查。

## 切片 10：干扰素/TGFβ 等讨论与课程总结

- 起止时间戳：约 14:35-15:50
- 核心主题：基于炎症相关性结果，提出 discussion 中可讨论的方向，并总结本节课重点。
- 涉及内容：
  - 课程讨论 TOMM20/TOMM22/TOMM40 在疾病组下调，与部分炎症因子或通路可能呈负相关。
  - 干扰素相关因子可能涉及免疫功能变化，但讲师也提醒可在 discussion 中探讨。
  - 本节核心不是定论，而是建立“免疫系统与线粒体自噬关系”的分析线索。
  - 课程最后强调需要完成 IOBR 包安装。
- 关键词：
  - interferon
  - TGFβ
  - TOMM20
  - TOMM22
  - TOMM40
  - immune function
  - discussion
  - IOBR
- 待核查项：
  - “导致免疫功能低下”等属于机制假设，不能写成因果结论。
  - 所有医学解释需要文献或实验依据，当前只能作为课程讨论点。

## 推荐分派

- `08-quality-control-agent`：核查 day3 ASR 术语、IOBR/CIBERSORT/MCPcounter 名称和免疫细胞名称。
- `05-code-assets-agent`：将 day3 脚本拆成 IOBR 安装、CIBERSORT、MCPcounter、炎症因子相关四个可复用模板。
- `10-bioinformatics-agent`：将免疫浸润和相关性分析整理为长期知识卡候选，但必须保留探索性边界。

## 入库结论

- 是否允许进入长期 `wiki/`：暂不允许。
- 原因：
  - day3 ASR 中仍有明显术语误识别。
  - day3 代码尚未在当前环境实际运行验证。
  - 免疫浸润输出、样本顺序、全 0 列删除和炎症基因集读取均需运行核查。
  - 课程中的炎症和免疫机制解释属于探索性讨论，不能写成医学事实。
- 下一步：
  - 完成 day3 ASR 术语 QC。
  - 对 `day3_immune.R` 关键片段做运行验证或至少记录现有对象维度。
  - 将 day3 拆成“IOBR 安装”“CIBERSORT 相关性”“MCPcounter 相关性”“炎症因子相关性”四个长期知识卡候选。
