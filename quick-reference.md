# 面试前速查与复习安排

[返回首页](README.md)

## 优先复习

按应用岗知识依赖与工程风险安排，不代表真实面试频率排名。

- [02 什么场景用工作流 什么场景用 Agent](chapters/01-foundations.md#q02)
- [03 Prompt RAG 微调分别解决什么问题](chapters/01-foundations.md#q03)
- [07 ReAct 的核心流程是什么](chapters/02-agent-control.md#q07)
- [13 Function Calling 的完整调用链是什么](chapters/03-tools-mcp.md#q13)
- [14 怎样设计模型容易正确使用的工具](chapters/03-tools-mcp.md#q14)
- [16 工具失败时重试和幂等怎么设计](chapters/03-tools-mcp.md#q16)
- [19 请讲一个生产 RAG 的完整流程](chapters/04-rag-retrieval.md#q19)
- [25 RAG 答错了 你如何定位问题](chapters/05-rag-quality.md#q25)
- [26 如何评估检索与答案质量](chapters/05-rag-quality.md#q26)
- [30 企业多租户 RAG 如何防止数据串用](chapters/05-rag-quality.md#q30)
- [35 checkpoint 能否保证断点恢复且不会重复执行](chapters/06-context-memory.md#q35)
- [37 怎样给 Agent 建立评测体系](chapters/07-evaluation.md#q37)
- [43 什么是 prompt injection 应如何防护](chapters/08-security.md#q43)
- [49 Agent 响应慢如何优化](chapters/09-production.md#q49)
- [55 三分钟如何介绍一个 Agent 项目](chapters/10-projects.md#q55)
- [56 面试官问为什么你的项目需要 Agent 应如何回答](chapters/10-projects.md#q56)
- [61 如何设计 Agent 意图识别和路由](chapters/11-routing-concurrency.md#q61)
- [62 代码 Agent 的读写任务如何安全并发](chapters/11-routing-concurrency.md#q62)

## 易错点速记

- RAG 不强制要求向量数据库。
- temperature 为 0 不保证跨系统逐字一致，也不消除幻觉。
- JSON 合法、schema 合规与业务可执行是不同要求。
- 模型提出工具调用，不等于外部业务执行成功。
- MCP 接通不等于自动获得授权或安全保证。
- LangGraph 可以表达循环，checkpoint 不自动保证外部副作用恰好一次。
- interrupt 恢复时节点可能从头运行，前置副作用需要安全重放。
- Faithfulness 衡量上下文支持关系，不等于事实完整正确。
- 写操作超时后先查询真实结果，不能盲目换新幂等键重试。
- 更多 Agent、上下文和候选文档都需要验证收益。

## 七天安排

| 时间 | 学习内容 | 当天产物 |
| --- | --- | --- |
| 第 1 天 | 01–12 | 画出 Agent 循环，练三分钟项目介绍 |
| 第 2 天 | 13–18 与代码题 | 手写工具调用链和超时处理 |
| 第 3 天 | 19–30 | 讲清一个 RAG 失败案例 |
| 第 4 天 | 31–36、61–62 | 设计上下文、状态、路由与并发边界 |
| 第 5 天 | 37–48 | 编写评测规范与权限用例 |
| 第 6 天 | 49–60 | 练延迟分解、容量算例和项目取舍 |
| 第 7 天 | 系统设计与模拟面试 | 完成一次 45 分钟模拟并复盘 |

## 三分钟项目介绍

按业务问题、输入输出与边界、核心调用链、本人贡献、技术取舍、验证结果展开。选一个真实失败案例解释如何定位和修复；指标说明基线、样本量、口径与时间范围。

没有线上数据时，明确说明是离线或模拟结果。没有做过的优化可以讲验证计划，不编造收益。

## 自测方法

每题按概念准确、机制具体、取舍合理、验证可行各记 0–2 分。评分用于找到薄弱点，不预测面试通过率。优先重练概念或安全边界答错的题。
