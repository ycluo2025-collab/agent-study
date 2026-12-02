# 资料来源与答案审校

[返回首页](README.md)

## 核验范围

逐题检查问题与答案是否对应、机制与边界是否完整，核对关键定义，并运行两道代码练习及算例。工程方案是可行设计建议；未进行所有模型和框架版本的兼容测试。

资料核验日期为 2026 年 12 月 2 日。在线文档会变化，实现时应核对所用版本。

<a id="s1"></a>

### S1 Anthropic  工作流与 Agent 的架构区别

[查看原文](https://www.anthropic.com/research/building-effective-agents)

支持第 2 题的定义。文章发布于 2024 年，本文只使用稳定架构概念，不据此判断当前 API。

<a id="s2"></a>

### S2 Anthropic  Effective context engineering for AI agents

[查看原文](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents)

支持第 31 题的上下文工程与按需加载概念。

<a id="s3"></a>

### S3 OpenAI  Function calling

[查看原文](https://developers.openai.com/api/docs/guides/function-calling)

支持第 13 题的调用链和模型与应用执行职责。

<a id="s4"></a>

### S4 OpenAI  Structured model outputs

[查看原文](https://developers.openai.com/api/docs/guides/structured-outputs)

支持第 15 题的 schema 约束及结构化结果仍可能有内容错误。

<a id="s5"></a>

### S5 MCP  Architecture  2025 06 18

[查看原文](https://modelcontextprotocol.io/specification/2025-06-18/architecture)

支持第 17 题的 host client server 和资源工具提示模板。这是明确版本的架构规范，不声称是最新版本。

<a id="s6"></a>

### S6 MCP  Security Best Practices

[查看原文](https://modelcontextprotocol.io/docs/draft/tutorials/security/security_best_practices)

支持第 18 题的第三方服务与权限风险。链接为 draft，具体实现以项目锁定规范为准。

<a id="s7"></a>

### S7 Elastic  Reciprocal rank fusion

[查看原文](https://www.elastic.co/docs/reference/elasticsearch/rest-apis/reciprocal-rank-fusion)

支持第 21 题和代码题的 RRF 公式；实现中的常数应通过评测选择。

<a id="s8"></a>

### S8 Ragas  Faithfulness

[查看原文](https://docs.ragas.io/en/stable/concepts/metrics/available_metrics/faithfulness/)

支持第 26 题关于忠实于上下文与事实正确性不等价的说明。

<a id="s9"></a>

### S9 LangChain  Open Source Agent Stack

[查看原文](https://www.langchain.com/oss-overview)

支持第 34 题当前框架定位。

<a id="s10"></a>

### S10 LangGraph  Persistence

[查看原文](https://docs.langchain.com/oss/python/langgraph/persistence)

支持第 35 题 checkpointer 与 store 的作用域。

<a id="s11"></a>

### S11 ReAct  Synergizing Reasoning and Acting in Language Models

[查看原文](https://arxiv.org/abs/2210.03629)

支持第 7 题关于交替推理与行动的基本概念。

<a id="s12"></a>

### S12 LangGraph  Interrupts

[查看原文](https://docs.langchain.com/oss/python/langgraph/interrupts)

支持第 36 题暂停、恢复和节点重执行的说明。

<a id="s13"></a>

### S13 LoRA  Low Rank Adaptation of Large Language Models

[查看原文](https://arxiv.org/abs/2106.09685)

支持第 58 题冻结基础权重与低秩更新的概念。

<a id="s14"></a>

### S14 DPO  Your Language Model is Secretly a Reward Model

[查看原文](https://arxiv.org/abs/2305.18290)

补充第 59 题的 DPO 定义，经典方法不需要显式独立奖励模型。

<a id="s15"></a>

### S15 Hugging Face  GenerationConfig

[查看原文](https://huggingface.co/docs/transformers/main/main_classes/text_generation)

补充第 4 题的采样参数含义。不同托管 API 支持的参数须独立检查。

<a id="b1"></a>

### B1 B 站  七天系统吃透大模型应用开发面试  公开选集

[查看原文](https://www.bilibili.com/video/BV1mdxj6FEqr/)

读取到选集标题，含权限、上下文、并发与数据更新；仅用于选题，不声称看完视频或认可营销承诺。

<a id="b2"></a>

### B2 B 站  Agent 项目的追踪 评估和可观测  公开选集

[查看原文](https://www.bilibili.com/video/BV18ggh6AEQh)

读取到选集标题，含状态、人工介入、工具调用与评估；仅用于选题。

<a id="x1"></a>

### X1 小红书  十六  用户推荐主页

[查看原文](https://xhslink.cn/o/57QVdtzKwxg)

浏览器读取到主页与公开笔记标题，含意图路由、结构化输出、RAG 压缩和项目质量。正文受登录限制，未作为技术事实来源。

<a id="x2"></a>

### X2 小红书  小哲讲大模型  用户推荐主页

[查看原文](https://xhslink.cn/o/SSorb7SLzV)

浏览器读取到主页与公开笔记标题，含权限隔离、Trace 与熔断、读写并发、降级和超时重复扣款。正文未能读取，未归因任何具体答案给作者。

## 社区资料使用范围

B 站参考公开选集标题。小红书已访问用户推荐的两个主页，只读取到主页简介与可见笔记标题，正文受登录限制。社区资料用于发现选题，不作为技术结论的唯一依据，也不把这里的答案归为作者原话。
