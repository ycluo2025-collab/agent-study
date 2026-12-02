# 代码练习

[返回首页](README.md)

下面两道练习使用 Python 标准库，无需模型 API key。

## 练习 1 RRF 检索融合

输入多路按相关性排序的文档 ID 列表，返回融合后的前 limit 个结果。约定 ID 为字符串；同一榜单重复 ID 去重后重新编号；跨榜单贡献累加；同分按 ID 排序。[公式来源](https://www.elastic.co/docs/reference/elasticsearch/rest-apis/reciprocal-rank-fusion)

```python
from collections import defaultdict

def rrf(rankings, k=60, limit=10):
    if k <= 0 or limit < 0:
        raise ValueError("invalid k or limit")
    scores = defaultdict(float)
    for ranking in rankings:
        seen = set()
        rank = 0
        for doc_id in ranking:
            if doc_id in seen:
                continue
            seen.add(doc_id)
            rank += 1
            scores[doc_id] += 1.0 / (k + rank)
    return sorted(scores.items(),
                  key=lambda x: (-x[1], x[0]))[:limit]
```

遍历复杂度 O(N)，最终排序 O(U log U)，空间 O(U)。N 为所有榜单条目数，U 为唯一文档数。k=60 是演示默认值，需用业务集评估。输入来源和权限过滤在调用前完成。

## 练习 2 最小 Agent 循环

用可注入的 model 函数和只读工具字典，实现模型决策、工具执行、反馈再决策。此处为练习用消息协议，无真实模型 API；工具包装器需事先做好参数校验和资源鉴权。

```python
def run_agent(model, tools, messages, max_steps=5):
    history = list(messages)
    for _ in range(max_steps):
        action = model(history)
        if action["type"] == "final":
            return {"status": "answered",
                    "answer": action["text"]}
        if action["type"] != "tool":
            raise ValueError("invalid action")
        name = action["name"]
        if name not in tools:
            raise ValueError("unknown tool")
        # Tools in this exercise are validated read-only wrappers.
        result = tools[name](action["args"])
        history.append({"role": "assistant",
                        "action": action})
        history.append({"role": "tool",
                        "call_id": action["call_id"],
                        "result": result})
    return {"status": "budget_exhausted"}
```

返回 answered 只表示模型给出答案，不表示业务已验证成功。生产还需总时长和 token 预算、完整 schema 检查、持久化、异常分类、取消和结果核验。增加写工具时，需另做审批与幂等设计。

## 运行验证

```bash
python3 examples/verify_examples.py
```

覆盖空输入、融合、去重、同分排序、非法参数，以及直接回答、工具后回答、耗尽步数、未知工具和非法动作。源代码位于 [examples](examples/)。
