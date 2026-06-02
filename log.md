# n的宝库运行日志

## 2026-05-18

- 创建知识库 Agent 项目 `n_medical`。
- 建立三层目录结构：`raw/`、`outputs/`、`wiki/`。
- 初始化 MVP subagents、扩展 subagents、模板、索引和健康检查文件。

## 2026-05-24

- 读取项目记忆，继续 `n_medical` 原有最小闭环。
- 确认 `sc_NMF` 已有资料摄入清单、视频检查报告和 `pre1.mp4` ASR 转录稿。
- 新增 `outputs/claude/sc_NMF/course-slices/pre1-course-slices.md`，作为 `pre1` 预习课课程切片草稿。
- 新增 `outputs/claude/sc_NMF/qc/pre1-asr-qc-report.md`，标注 ASR 术语风险和入库限制。
- 当前结论：`pre1` 草稿仅可留在 `outputs/`，需对照代码、讲义和视频画面核查后才能进入长期 `wiki/`。
- 进一步核查 `raw/` 后确认当前真实第一门课程为 `stroke_mito`，课程全名为“生信作曲家非肿瘤暑期创新发文计划 ultra”。
- 新增 `outputs/claude/stroke_mito/course-slices/stroke_mito-course-overview.md`。
- 新增 `outputs/claude/stroke_mito/code-assets/day0-prestudy-code-card.md`。
- 新增 `outputs/claude/stroke_mito/qc/day0-code-qc-report.md`。
- 后续优先围绕 `stroke_mito` 推进，避免与历史 `sc_NMF` 中间产物混淆。
- 新增 `outputs/imports/stroke_mito/stroke_mito-intake-manifest.md`，完成 `stroke_mito` 课程级资料摄入清单。
- 尝试使用 `faster-whisper-medium` 转录 `讲解视频/day0_预习.mp4`；CPU 转录长时间未产出，已停止进程并记录到 `outputs/asr/stroke_mito/day0-asr-attempt.md`。
- 解析 `装包.html` 中的 R 代码块，新增 `outputs/claude/stroke_mito/code-assets/r-package-install-sop.md`。

## 2026-05-26

- 继续按 `n_medical` 主控 Agent 规范读取项目记忆，确认当前主线为 `stroke_mito`，旧 `sc_NMF` 仅作为历史中间产物保留。
- 新增 `outputs/claude/stroke_mito/code-assets/day1-clear-code-card.md`，整理 `day1_clear.R` 的多队列 GEO 整理、ID 转换、合并、ComBat 去批次、PCA 和 ssGSEA 流程。
- 新增 `outputs/claude/stroke_mito/qc/day1-code-qc-report.md`，标注 day1 脚本中的硬编码路径、手工分组、批次/分组混杂、注释列号和运行记录缺失风险。
- 复查 day0 ASR：本地仅有 `faster-whisper-medium` 模型；截取 `day0_预习.mp4` 前 60 秒音频后，使用 medium + CPU + beam size 1 转录，180 秒超时仍未产出。
- ASR 结论更新：当前 CPU + medium 不适合常规转录，需准备更小本地模型、GPU 或外部 ASR 后再补视频时间戳。
- 按用户选择的“继续代码学习 + 本地小模型转录”路线执行：尝试通过 `huggingface_hub` 下载 `Systran/faster-whisper-base` 到 `models/faster-whisper-base`。
- 模型下载结果：沙箱内 DNS 解析失败；授权联网后仍报 `Network is unreachable`，当前环境没有可用外网出口，无法自动下载小模型。
- 新增 `outputs/claude/stroke_mito/code-assets/day2-diff-ml-code-card.md`，整理 `day2_diff.R` 的差异分析、可视化、SVM-RFE、随机森林、logistic 诊断模型、ROC、bootstrap、nomogram、校准曲线和 DCA。
- 新增 `outputs/claude/stroke_mito/qc/day2-code-qc-report.md`，重点标注特征筛选与模型评估使用同一数据、全样本 ComBat 后建模、硬编码列号/基因名/阈值等风险。
- 用户要求再次尝试小模型下载：直连下载 `Systran/faster-whisper-tiny` 失败，报 `Network is unreachable`；使用 `HF_ENDPOINT=https://hf-mirror.com` 镜像超过 6 分钟无输出且无文件落地，已结束挂起进程。
- 再次确认本地 `models/` 仍只有 `faster-whisper-medium`，本地小模型 ASR 暂不能继续。
- 用户再次要求重试：授权联网后测试 `https://huggingface.co` 仍报 `Network is unreachable`，`https://hf-mirror.com` 未在 45 秒内完成；90 秒超时下载 `Systran/faster-whisper-tiny` 仍无文件落地，无残留下载进程。
- 用户提供低资源运行参考后，已改造 `tools/transcribe.py` 支持 `cpu_threads`、`num_workers`、`vad_filter`、`condition_on_previous_text` 和 `temperature` 参数。
- 使用现有 `models/faster-whisper-medium` 加低资源参数 `beam_size=1`、`cpu_threads=2`、`num_workers=1`、`vad_filter=True` 成功转录 day0：先通过 10 秒和 60 秒片段验证，再将完整 `day0_预习.mp4` 切为 26 个 60 秒片段全部转录。
- 新增合并转录稿 `outputs/asr/stroke_mito/day0_预习.md` 和 `outputs/asr/stroke_mito/day0_预习.srt`；转录稿仍需术语核查，不能直接入长期 `wiki/`。

## 2026-05-31

- 对 `outputs/asr/stroke_mito/day0_预习.md` 做第一轮术语核查，新增 `outputs/claude/stroke_mito/transcripts/day0-asr-terminology-qc-report.md`。
- 新增 `outputs/claude/stroke_mito/course-slices/day0-prestudy-course-slices.md`，将 day0 预习课切分为课程目标、GEO 数据集选择、RStudio 工作目录、R 包安装、GEOquery、标准化、ID 转换、limma 差异分析和预习作业等 10 个学习单元。
- 当前结论：day0 转录稿和课程切片可作为 `outputs/` 学习草稿，但因 ASR 术语误识别和代码未运行验证，仍不能进入长期 `wiki/`。
- 针对转录过慢问题新增 `tools/transcribe_batch.py`：一次加载 faster-whisper 模型后连续处理多个音频片段，并可自动合并 Markdown/SRT。
- 批量脚本验证：用两个 10 秒 day0 测试片段运行，通过一次模型加载连续转录并生成 `outputs/asr/stroke_mito/batch_test/day0_test.md` 和 `.srt`。后续 day1-day6 应优先使用批量脚本，而不是每段单独调用 `tools/transcribe.py`。
- 继续处理 `stroke_mito` 学习集合：使用批量脚本转录 `讲解视频/day1_clear.mp4`。视频约 1198 秒，切成 20 个 60 秒 wav 片段，一次加载 `faster-whisper-medium` 后全部转录完成。
- 新增合并转录稿 `outputs/asr/stroke_mito/day1_clear.md` 和 `outputs/asr/stroke_mito/day1_clear.srt`。抽样发现仍有术语误识别，如“脑足中”应为“脑卒中”，“基由芯片”应为“基因芯片”，“数学集”应为“数据集”，后续需做 day1 术语核查和课程切片。
- 新增 `outputs/claude/stroke_mito/transcripts/day1-asr-terminology-qc-report.md`，对 day1 ASR 中的脑卒中、GEO 数据集、R 包/函数、ComBat、PCA、GSVA/ssGSEA 和 mitophagy 等术语做第一轮核查。
- 新增 `outputs/claude/stroke_mito/course-slices/day1-clear-course-slices.md`，将 day1 主课切分为 GSE16561 整理、GSE58294 CEL/RMA 处理、ID 转换、共同基因合并、ComBat 去批次、PCA 检查、样本顺序重建和 mitophagy ssGSEA 等 12 个学习单元。
- 完成 day2 ASR：`讲解视频/day2-diff.mp4` 约 1367 秒，切为 23 个 60 秒 wav 片段后，用 `tools/transcribe_batch.py` + `faster-whisper-medium` 低资源参数批量转录并合并输出 `outputs/asr/stroke_mito/day2-diff.md` 和 `outputs/asr/stroke_mito/day2-diff.srt`。抽样发现 ASR 仍有术语误识别，如“基优”应为 GEO，“确认性粗中/确诊素中”应结合上下文核查为缺血性卒中，“线粒体自视”应为线粒体自噬，后续需做 day2 术语核查和课程切片。
- 新增 `outputs/claude/stroke_mito/transcripts/day2-asr-terminology-qc-report.md`，对 day2 ASR 中的 GEO、缺血性卒中、mitophagy、limma、allDiff、图形类型、SVM-RFE、randomForest、logistic、ROC、bootstrap、nomogram、calibration 和 DCA 等术语做第一轮核查。
- 新增 `outputs/claude/stroke_mito/course-slices/day2-diff-course-slices.md`，将 day2 主课切分为去批次矩阵输入、limma 差异分析、热图/火山图/箱线图、相关性分析、SVM-RFE、随机森林、logistic/ROC、bootstrap、nomogram/calibration 和 DCA 等 12 个学习单元。
- 完成 day3 ASR：`讲解视频/day3_immune.mp4` 约 950 秒，切为 16 个 60 秒 wav 片段后，用 `tools/transcribe_batch.py` + `faster-whisper-medium` 低资源参数批量转录并合并输出 `outputs/asr/stroke_mito/day3_immune.md` 和 `outputs/asr/stroke_mito/day3_immune.srt`。抽样发现 ASR 仍有术语误识别，如“限理体自式/线离体自始”应为线粒体自噬，“LBR/IoBr”应为 IOBR，“净润”应为浸润，后续需做 day3 术语核查和课程切片。
- 新增 `outputs/claude/stroke_mito/transcripts/day3-asr-terminology-qc-report.md`，对 day3 ASR 中的 IOBR、CIBERSORT、MCPcounter、免疫浸润、线粒体自噬、中性粒细胞、TOMM20/TOMM22/TOMM40、炎症因子、干扰素和 TGFβ 等术语做第一轮核查。
- 新增 `outputs/claude/stroke_mito/course-slices/day3-immune-course-slices.md`，将 day3 主课切分为 IOBR 安装、CIBERSORT 输出整理、mitophagy-免疫细胞相关性、诊断基因相关性、MCPcounter、相关性散点图、炎症因子相关性和 discussion 方向等 10 个学习单元。
- 完成 day4 ASR：`讲解视频/day4_cluster.mp4` 约 925 秒，切为 16 个 60 秒 wav 片段后，用 `tools/transcribe_batch.py` + `faster-whisper-medium` 低资源参数批量转录并合并输出 `outputs/asr/stroke_mito/day4_cluster.md` 和 `outputs/asr/stroke_mito/day4_cluster.srt`。抽样发现 ASR 仍有术语误识别，如“数语机/数据机”应为数据集，“线立体自视/自式”应为线粒体自噬，“ano”应为 `anno`，“short”需结合画面核查为分型/聚类相关操作，后续需做 day4 术语核查和课程切片。
- 新增 `outputs/claude/stroke_mito/code-assets/day3-immune-code-card.md`，整理 `day3_immune.R` 的 IOBR/CIBERSORT、MCPcounter、mitophagy/诊断基因与免疫细胞相关性、TOMM20 散点图和炎症通路相关分析流程。
- 新增 `outputs/claude/stroke_mito/qc/day3-immune-code-qc-report.md`，标注 IOBR 本地安装、上游 RData 强依赖、样本顺序、CIBERSORT 列号硬删、`gene[3:31]`、缺少 `dplyr`/`tidyverse` 加载、孤立 `B` 行和未运行验证等风险。
- 新增 `outputs/claude/stroke_mito/code-assets/day4-cluster-code-card.md`，整理 `day4_cluster.R` 的 IS 样本 mitophagy 共识聚类、cluster 热图、临床信息合并、预测概率比较、MCPcounter 免疫评分和炎症因子组间比较流程。
- 新增 `outputs/claude/stroke_mito/qc/day4-cluster-code-qc-report.md`，标注 `key_train_exprSet.Rdata` 上游依赖、`clusterNum=3` 主观选择、`setwd()` 工作目录副作用、临床合并错配、`pred_df` 隐式对象名、MCPcounter 列号硬删和未运行验证等风险。
- 新增 `outputs/claude/stroke_mito/code-assets/day5-wgcna-fgsea-code-card.md` 和 `outputs/claude/stroke_mito/qc/day5-wgcna-fgsea-code-qc-report.md`，整理 day5 的 WGCNA module-trait、turquoise 模块、cluster marker FGSEA、GO BP 热图和 Proteomaps 导出流程，并标注 `cluster.txt` 样本顺序、`softPower`、随机通路抽样、FGSEA `pval`/`padj` 和 UNIPROT 映射风险。
- 新增 `outputs/claude/stroke_mito/code-assets/day6-scrna-code-card.md` 和 `outputs/claude/stroke_mito/qc/day6-scrna-code-qc-report.md`，整理 day6 的 Seurat 10X 读取、QC、降维聚类、SingleR 注释、mitophagy module score、Endothelial cells 拟时序和 CellChat 流程，并标注样本选择、`gene[3:31]`、人鼠基因转换、伪重复、多重检验和 CellChat 物种/阈值风险。
