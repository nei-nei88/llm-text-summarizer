# 1. 变量
name = "Alex"
topic = "LLM Agent"

print("我的名字是：", name)
print("我正在学习：", topic)


# 2. 列表
skills = ["Python", "API", "RAG", "Agent"]

print("我要学习的技能：")
for skill in skills:
    print("-", skill)


# 3. 字典
project = {
    "name": "llm-text-summarizer",
    "goal": "调用大模型 API 完成文本总结",
    "week": 1
}

print("项目名称：", project["name"])
print("项目目标：", project["goal"])


# 4. 函数
def summarize_rule_based(text):
    return text[:50] + "..."


sample_text = "Agent 是由大模型、工具调用、记忆、规划和执行反馈组成的智能应用。"

result = summarize_rule_based(sample_text)

print("简单摘要：", result)


# 5. 写入文件
with open("output.txt", "w", encoding="utf-8") as f:
    f.write(result)


# 6. 读取文件
with open("output.txt", "r", encoding="utf-8") as f:
    content = f.read()

print("从文件读取的内容：", content)