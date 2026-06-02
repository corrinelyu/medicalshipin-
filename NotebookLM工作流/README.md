# NotebookLM 工作流

NotebookLM 输出默认属于 AI 草稿层，只能进入 `outputs/notebooklm/` 或 `wiki/洞察/`，不能直接写入长期 `wiki/`。

## 推荐流程

1. 在 `任务/` 中建立任务说明。
2. 明确资料清单、研究问题和输出格式。
3. 将 NotebookLM 输出保存到 `outputs/notebooklm/`。
4. 用质量控制 Agent 标注待核查结论。
5. 只有通过核查的内容才能由知识库整理 Agent 升级到 `wiki/`。

