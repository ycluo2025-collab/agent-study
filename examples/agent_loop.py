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
