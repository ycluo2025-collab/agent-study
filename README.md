# 大模型 Agent 应用开发面试宝典

面向大模型应用开发、Agent 工程与后端转 AI 岗位。包含 **62 道问答、3 道系统设计、2 道代码练习和 5 张流程图**。

每题包含参考答案、可展开的追问与回答、易错点。重点是讲清实现机制、技术取舍和验证方法。

## 从这里开始

- [面试前速查](quick-reference.md)：时间有限时的优先题目、常见误区和七天复习安排。
- [系统设计练习](system-design.md)：企业知识库、退款助手和线上故障排查。
- [代码练习](coding.md)：RRF 融合与最小 Agent 循环，附可运行示例。
- [答案审校与资料来源](sources.md)：官方文档、论文及社区选题参考。

![Agent 的执行与反馈循环](assets/agent-loop.svg)

## 分章阅读

| 题号 | 章节 | 重点 |
| --- | --- | --- |
| 01–06 | [模型基础与技术选型](chapters/01-foundations.md) | Agent 定义、选型、采样参数与预算 |
| 07–12 | [Agent 决策与任务控制](chapters/02-agent-control.md) | ReAct、规划、停止条件与多 Agent |
| 13–18 | [工具调用与 MCP](chapters/03-tools-mcp.md) | 调用链、schema、幂等与 MCP |
| 19–24 | [RAG 数据处理与检索](chapters/04-rag-retrieval.md) | 分块、混合检索、重排与文档解析 |
| 25–30 | [RAG 诊断与知识治理](chapters/05-rag-quality.md) | 诊断、评测、引用、更新与多租户 |
| 31–36 | [上下文 记忆与状态恢复](chapters/06-context-memory.md) | 上下文、长期记忆、checkpoint 与人工介入 |
| 37–42 | [评测 可观测与实验设计](chapters/07-evaluation.md) | 评测集、模型裁判、trace 与实验 |
| 43–48 | [安全 权限与可信执行](chapters/08-security.md) | 注入、最小权限、SQL 与代码沙箱 |
| 49–54 | [性能 成本与生产运行](chapters/09-production.md) | 延迟、成本、并发、流式、降级与发布 |
| 55–60 | [项目表达 微调与综合追问](chapters/10-projects.md) | 项目表达、优化证据、微调与岗位基础 |
| 61–62 | [意图路由与读写并发](chapters/11-routing-concurrency.md) | 多意图澄清、话题切换与写入冲突 |

## 图解索引

| 图解 | 对应知识 |
| --- | --- |
| [Agent 执行循环](assets/agent-loop.svg) | 模型决策、工具反馈与任务停止 |
| [RAG 全流程](assets/rag-pipeline.svg) | 离线入库、在线检索与权限过滤 |
| [工具执行边界](assets/tool-safety.svg) | 参数校验、审批、幂等与结果未知 |
| [上下文与记忆](assets/context-memory.svg) | 每轮装载、跨会话存储与压缩 |
| [Agent 评测](assets/evaluation.svg) | 结果、约束、效率与回归 |

## 使用方式

先尝试用一分钟回答主问题，再展开追问核对。系统设计题先明确需求与假设，再讲调用链、失败分支和验收指标。项目中的收益应使用自己的真实实验数据。

资料核验日期：2026 年 12 月 2 日。示例数字为练习算例。用户推荐的小红书作者“十六”和“小哲讲大模型”仅参考了公开主页标题；正文未能读取。技术答案根据官方资料与工程分析编写，详见[来源与审校说明](sources.md)。
