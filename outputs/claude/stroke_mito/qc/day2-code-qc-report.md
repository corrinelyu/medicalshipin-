# 质量控制报告：stroke_mito day2 代码资产

## 对象

- 代码文件：`/home/tingtinglv/n_medical/raw/作曲家 非肿瘤 stroke_mito/day2_diff.R`
- 派生草稿：`/home/tingtinglv/n_medical/outputs/claude/stroke_mito/code-assets/day2-diff-ml-code-card.md`
- 检查日期：2026-05-26
- 检查 Agent：n_medical 质量控制流程

## 通过项

- 代码卡片保留了原始脚本路径和上游输入文件。
- 已记录 day2 主流程：差异分析、mitophagy 基因提取、可视化、SVM-RFE、随机森林、logistic 模型、ROC、bootstrap、nomogram、校准曲线和 DCA。
- 已明确标记建模阶段的数据泄漏、硬编码列号、硬编码基因名和阈值风险。
- 未将草稿写入长期 `wiki/`。

## 问题项

| 问题 | 风险等级 | 证据 | 修正建议 |
|---|---|---|---|
| 特征筛选和模型评估使用同一合并数据 | 高 | SVM-RFE、随机森林、logistic、ROC、bootstrap 都基于 `key_train_exprSet.Rdata` | 至少保留一个队列作外部验证，或按队列/批次设计训练验证流程 |
| 合并数据已全样本 ComBat 后再建模 | 高 | day1 输出 `merge.normalzie.txt` 后 day2 直接建模 | 评估批次与分组混杂；外部验证时避免用验证集信息参与去批次参数估计 |
| 分组向量硬编码 | 高 | `group_list1=c(rep('IS',39),rep('CT',24))`、`group_list2=c(rep('CT',23),rep('IS',69))` | 从 `pdata` 字段提取并核查样本顺序 |
| 建模列号硬编码 | 高 | `rfe(rt[,1:25], rt[,26])`、`x=rt[,1:25]` | 根据 `setdiff(colnames(rt), 'group')` 动态选择特征列 |
| DCA 基因名硬编码 | 中 | `group ~ TOMM40 + TOMM20 + ...` | 使用当前 `gene` 自动构造公式 |
| bootstrap 阈值硬编码 | 中 | `ifelse(glm.pred>0.523,1,0)` | 从 ROC 最优阈值或预设临床阈值生成，并记录来源 |
| 相关性函数来源不明 | 中 | `cor.mtest(rt, conf.level = .95)` | 确认函数定义或替换为明确包函数/自定义函数 |
| 缺少运行记录 | 中 | 当前仅代码阅读，未执行脚本 | 运行关键片段，记录 R 版本、包版本、输入尺寸、输出尺寸和报错 |
| 统计结论可能被过度表述 | 中 | 内部 bootstrap 不能替代外部验证 | 输出时标注为探索性/内部验证，不写成稳定泛化性能 |

## 入库结论

- 是否允许进入长期 `wiki/`：暂不允许。
- 当前可作为 `outputs/` 中的 day2 代码资产草稿。
- 入库前需要：
  - 对照 `day2-diff.mp4` 补充视频时间戳。
  - 实际运行或抽样运行 day2 关键片段。
  - 重新设计训练/验证策略，至少明确内部验证和外部验证边界。
  - 将硬编码列号、基因名和阈值改写为可复用模板说明。
- 需要更新的索引/日志：`log.md`、`projects/000-first-course-run.md`、`health-check.md`。
