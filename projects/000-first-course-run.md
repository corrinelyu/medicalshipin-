# 第一门课程跑通任务

目标：用一门课程或一个小型项目跑通“n的宝库”的最小闭环。

## 步骤

- [x] 将原始资料放入 `raw/`
- [x] 用 `templates/intake-manifest.md` 建立资料清单
- [x] 判断是否需要 OCR、字幕提取或 ASR
- [ ] 对课程视频/字幕进行转录和术语核查
- [x] 用课程切片 Agent 生成学习单元
- [ ] 抽取医学知识卡片
- [ ] 抽取代码资产卡片
- [x] 输出草稿到 `outputs/` 或 `wiki/洞察/`
- [x] 运行质量控制
- [ ] 将合格内容写入 `wiki/`
- [x] 更新 `index.md`、`log.md`、`health-check.md`

## 2026-05-24 进展

- 已读取项目记忆并确认当前最小闭环围绕 `sc_NMF` 课程资料推进。
- 已有资料摄入清单：`outputs/imports/sc_NMF/sc_NMF-intake-manifest.md`。
- 已有视频检查报告：`outputs/asr/sc_NMF/sc_NMF-video-check.md`。
- 已完成 `pre1.mp4` ASR 转录：`outputs/asr/sc_NMF/pre1.md`、`outputs/asr/sc_NMF/pre1.srt`。
- 新增 `pre1` 课程切片草稿：`outputs/claude/sc_NMF/course-slices/pre1-course-slices.md`。
- 新增 `pre1` ASR 质控报告：`outputs/claude/sc_NMF/qc/pre1-asr-qc-report.md`。
- 已校正当前 `raw/` 中真实第一门课程为 `stroke_mito`：`生信作曲家非肿瘤暑期创新发文计划 ultra`。
- 新增 `stroke_mito` 正式资料摄入清单：`outputs/imports/stroke_mito/stroke_mito-intake-manifest.md`。
- 新增 `stroke_mito` 课程概览：`outputs/claude/stroke_mito/course-slices/stroke_mito-course-overview.md`。
- 新增 `stroke_mito` day0 代码资产草稿：`outputs/claude/stroke_mito/code-assets/day0-prestudy-code-card.md`。
- 新增 `stroke_mito` day0 质控报告：`outputs/claude/stroke_mito/qc/day0-code-qc-report.md`。
- 记录 `day0_预习.mp4` ASR 尝试：`outputs/asr/stroke_mito/day0-asr-attempt.md`，medium CPU 转录耗时过长且未产出。
- 新增 R 包安装 SOP：`outputs/claude/stroke_mito/code-assets/r-package-install-sop.md`。
- 2026-05-26 参考低资源配置后，使用现有 `faster-whisper-medium` 成功完成 `day0_预习.mp4` 分段转录，生成 `outputs/asr/stroke_mito/day0_预习.md` 和 `outputs/asr/stroke_mito/day0_预习.srt`。
- 2026-05-31 新增 day0 术语核查报告：`outputs/claude/stroke_mito/transcripts/day0-asr-terminology-qc-report.md`。
- 2026-05-31 新增 day0 课程切片：`outputs/claude/stroke_mito/course-slices/day0-prestudy-course-slices.md`。
- 2026-05-31 使用批量转录脚本完成 `day1_clear.mp4` 主课转录，生成 `outputs/asr/stroke_mito/day1_clear.md` 和 `outputs/asr/stroke_mito/day1_clear.srt`。
- 2026-05-31 新增 day1 术语核查报告：`outputs/claude/stroke_mito/transcripts/day1-asr-terminology-qc-report.md`。
- 2026-05-31 新增 day1 课程切片：`outputs/claude/stroke_mito/course-slices/day1-clear-course-slices.md`。
- 2026-05-31 完成 `day2-diff.mp4` 批量 ASR，生成 `outputs/asr/stroke_mito/day2-diff.md` 和 `outputs/asr/stroke_mito/day2-diff.srt`。
- 2026-05-31 新增 day2 术语核查报告：`outputs/claude/stroke_mito/transcripts/day2-asr-terminology-qc-report.md`。
- 2026-05-31 新增 day2 课程切片：`outputs/claude/stroke_mito/course-slices/day2-diff-course-slices.md`。
- 2026-05-31 完成 `day3_immune.mp4` 批量 ASR，生成 `outputs/asr/stroke_mito/day3_immune.md` 和 `outputs/asr/stroke_mito/day3_immune.srt`。
- 2026-05-31 新增 day3 术语核查报告：`outputs/claude/stroke_mito/transcripts/day3-asr-terminology-qc-report.md`。
- 2026-05-31 新增 day3 课程切片：`outputs/claude/stroke_mito/course-slices/day3-immune-course-slices.md`。
- 2026-05-31 完成 `day4_cluster.mp4` 批量 ASR，生成 `outputs/asr/stroke_mito/day4_cluster.md` 和 `outputs/asr/stroke_mito/day4_cluster.srt`。
- 2026-05-31 新增 day3 免疫分析代码卡：`outputs/claude/stroke_mito/code-assets/day3-immune-code-card.md`。
- 2026-05-31 新增 day3 免疫分析代码 QC：`outputs/claude/stroke_mito/qc/day3-immune-code-qc-report.md`。
- 2026-05-31 新增 day4 聚类代码卡：`outputs/claude/stroke_mito/code-assets/day4-cluster-code-card.md`。
- 2026-05-31 新增 day4 聚类代码 QC：`outputs/claude/stroke_mito/qc/day4-cluster-code-qc-report.md`。
- 2026-05-31 新增 day5 WGCNA/FGSEA/Proteomaps 代码卡和 QC：`outputs/claude/stroke_mito/code-assets/day5-wgcna-fgsea-code-card.md`、`outputs/claude/stroke_mito/qc/day5-wgcna-fgsea-code-qc-report.md`。
- 2026-05-31 新增 day6 scRNA 代码卡和 QC：`outputs/claude/stroke_mito/code-assets/day6-scrna-code-card.md`、`outputs/claude/stroke_mito/qc/day6-scrna-code-qc-report.md`。

## 当前阻塞/待核查

- `sc_NMF` 是历史中间产物；当前 `raw/` 目录真实课程是 `stroke_mito`，后续优先围绕 `stroke_mito` 推进。
- `stroke_mito` day0 代码卡仍未运行验证，不允许进入长期 `wiki/`。
- `stroke_mito` day1 代码卡和质控报告已生成，但尚未运行验证，不允许进入长期 `wiki/`。
- `stroke_mito` day2 代码卡和质控报告已生成，但尚未运行验证，不允许进入长期 `wiki/`。
- `stroke_mito` day3 代码卡和质控报告已生成，但尚未运行验证，不允许进入长期 `wiki/`。
- `stroke_mito` day4 代码卡和质控报告已生成，但尚未运行验证，不允许进入长期 `wiki/`。
- `stroke_mito` day5 代码卡和质控报告已生成，但尚未运行验证，不允许进入长期 `wiki/`。
- `stroke_mito` day6 代码卡和质控报告已生成，但尚未运行验证，不允许进入长期 `wiki/`。
- 已通过低资源参数解决 day0 转录问题，但转录稿仍需术语核查。
- day0 已完成第一轮术语核查和课程切片，但仍需对照视频画面与 `day0_预习.R` 做二次校正。
- day1 已完成 ASR 转录、第一轮术语核查和课程切片，但仍需对照视频画面与 `day1_clear.R` 做二次校正。
- day2 已完成 ASR 转录、第一轮术语核查和课程切片，但仍需对照视频画面与 `day2_diff.R` 做二次校正。
- day3 已完成 ASR 转录、第一轮术语核查和课程切片，但仍需对照视频画面与 `day3_immune.R` 做二次校正。
- day4 已完成 ASR 转录，但尚未做术语核查和课程切片。
- 已尝试下载 `faster-whisper-base` 小模型，但当前环境外网不可达；需要用户提供本地小模型目录、恢复网络，或改用 GPU/外部 ASR。
- 下一步优先对 day4 转录稿做术语核查和课程切片。

## 推荐首批资料

- 课程目录
- 1 个视频或字幕文件
- 1 份讲义/PDF
- 1 份课程代码
- 1 份变量表或数据字典
