# 健康检查

最近检查日期：2026-05-31

## 结构检查

- [x] `raw/` 原始资料层已创建
- [x] `outputs/` AI 草稿层已创建
- [x] `wiki/` 长期知识层已创建
- [x] `agents/` subagent 提示词目录已创建
- [x] `templates/` 模板目录已创建
- [x] `index.md` 已创建
- [x] `log.md` 已创建

## 质量规则检查

- [ ] 每个长期知识卡片都有来源
- [ ] 每个医学结论都有页码、时间戳或论文/指南依据
- [ ] 每个代码卡片都有原始路径、依赖包、输入输出和常见报错
- [x] AI 草稿没有直接混入长期事实
- [ ] 统计/生信/机器学习内容标注了参数、版本和待核查项
- [ ] 无重复页、死链、孤儿页或冲突观点未处理

## 下一步

- day0 视频已用低资源 faster-whisper 参数完成分段转录，并已生成第一轮术语核查报告和课程切片草稿。
- 将 `r-package-install-sop.md` 的包清单与 day0-day6 脚本实际调用交叉核对，区分必装包和可选包。
- 运行或抽样运行 `day0_预习.R`，为代码卡补充 R 版本、包版本、输出文件和实际报错。
- 运行或抽样运行 `day1_clear.R`，核查 `GSE16561`、`GSE58294` 的样本顺序、分组构造、ComBat 去批次和输出矩阵。
- 运行或抽样运行 `day2_diff.R`，重点核查特征筛选、训练/验证划分、ROC/bootstrap/DCA 是否存在乐观偏倚。
- 运行或抽样运行 `day3_immune.R`，重点核查 `IOBR` 本地安装、`key_train_exprSet.Rdata`/`gene_rfe_rf.Rdata` 对象结构、样本顺序、CIBERSORT/MCPcounter 输出维度和脚本中断点。
- 运行或抽样运行 `day4_cluster.R`，重点核查 IS 样本筛选、ConsensusClusterPlus 聚类数选择、`cluster.txt` 样本顺序、临床信息合并、`pred_logistic.Rdata` 对象名和 MCPcounter 输出列。
- 运行或抽样运行 `day5_WGCNA.R`，重点核查 `cluster.txt` 样本顺序、WGCNA 软阈值和模块选择、FGSEA 显著性筛选、随机通路热图和 Proteomaps UNIPROT 映射。
- 运行或抽样运行 `day6_scRNA.R`，重点核查 10X 样本纳入、Seurat QC 阈值、SingleR 注释复核、mitophagy module score 基因交集、拟时序抽样和 CellChat 物种/分组设置。
- 若继续 day1-day6 本地 ASR，可复用 day0 的 60 秒分段 + `medium/int8/beam_size=1/cpu_threads=2/vad_filter` 参数；当前环境仍无法访问 Hugging Face 下载小模型。
- 后续批量 ASR 应优先使用 `tools/transcribe_batch.py`，避免每个片段重复加载 `faster-whisper-medium`。
- day1 已完成第一轮 ASR 术语核查和课程切片；仍需对照视频画面、`day1_clear.R` 和实际代码运行结果做二次校正。
- day2 主课视频已完成批量 ASR、第一轮术语核查和课程切片；仍需对照视频画面、`day2_diff.R` 和实际代码运行结果做二次校正。
- day3 主课视频已完成批量 ASR，生成 `outputs/asr/stroke_mito/day3_immune.md` 和 `.srt`；后续需要做术语核查和课程切片。
- day3 已完成第一轮 ASR 术语核查和课程切片；仍需对照视频画面、`day3_immune.R` 和实际代码运行结果做二次校正。
- day4 主课视频已完成批量 ASR，生成 `outputs/asr/stroke_mito/day4_cluster.md` 和 `.srt`；后续需要做术语核查和课程切片。
- 对 day0 课程切片做二次 QC：重点核查术语、时间戳、代码对象名和是否存在未经证据支持的医学/生信结论。
- 暂缓将 `stroke_mito` 课程概览和 day0 代码卡写入长期 `wiki/`，直到完成视频和代码运行核查。
