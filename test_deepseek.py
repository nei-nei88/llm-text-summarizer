import os
from dotenv import load_dotenv
from openai import OpenAI


load_dotenv()

api_key = os.getenv("DEEPSEEK_API_KEY")
base_url = os.getenv("DEEPSEEK_BASE_URL")
model = os.getenv("DEEPSEEK_MODEL")

if not api_key:
    raise ValueError("没有找到 DEEPSEEK_API_KEY，请检查 .env 文件")

if not base_url:
    raise ValueError("没有找到 DEEPSEEK_BASE_URL，请检查 .env 文件")

if not model:
    raise ValueError("没有找到 DEEPSEEK_MODEL，请检查 .env 文件")


client = OpenAI(
    api_key=api_key,
    base_url=base_url,
)


response = client.chat.completions.create(
    model=model,
    messages=[
        {"role": "system", "content": "你是一个简洁、严谨的中文学习助手。"},
        {"role": "user", "content": "请用三句话解释什么是 LLM Agent。"},
    ],
)


print(response.choices[0].message.content)

