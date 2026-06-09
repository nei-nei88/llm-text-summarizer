import os
import argparse
from datetime import datetime
from pathlib import Path

from dotenv import load_dotenv
from openai import OpenAI


def load_input(file_path: str) -> str:
    """读取输入文本文件"""
    with open(file_path, "r", encoding="utf-8") as f:
        return f.read()


def build_prompt(text: str) -> str:
    """构建提示词"""
    return f"""
请你阅读下面的文本，并按照指定格式输出总结。

要求：
1. 用中文回答
2. 不要编造原文没有的信息
3. 输出结构清晰
4. 尽量适合研究生学习笔记使用

请按照以下格式输出：

# 一句话总结
...

# 三个核心要点
1. ...
2. ...
3. ...

# 关键词
- ...
- ...
- ...

# 可以继续追问的问题
1. ...
2. ...

待总结文本：
{text}
"""


def call_llm(prompt: str) -> str:
    """调用 DeepSeek 大模型 API"""

    base_dir = Path(__file__).resolve().parent
    load_dotenv(base_dir / ".env")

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
            {
                "role": "system",
                "content": "你是一个严谨、清晰的中文文本总结助手。你必须基于用户提供的文本进行总结，不要编造原文没有的信息。",
            },
            {
                "role": "user",
                "content": prompt,
            },
        ],
    )

    return response.choices[0].message.content


def save_output(content: str, output_dir: str) -> str:
    """保存总结结果为 Markdown 文件"""

    os.makedirs(output_dir, exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    output_path = os.path.join(output_dir, f"summary_{timestamp}.md")

    with open(output_path, "w", encoding="utf-8") as f:
        f.write(content)

    return output_path


def parse_args():
    """解析命令行参数"""

    parser = argparse.ArgumentParser(description="LLM 文本总结器")

    parser.add_argument(
        "--input",
        type=str,
        default="input.txt",
        help="输入文本文件路径，默认是 input.txt",
    )

    parser.add_argument(
        "--output_dir",
        type=str,
        default="outputs",
        help="输出文件夹路径，默认是 outputs",
    )

    return parser.parse_args()


def main():
    args = parse_args()

    print("正在读取输入文本...")
    text = load_input(args.input)

    if not text.strip():
        raise ValueError(f"{args.input} 是空的，请先写入要总结的文本")

    print("正在构建提示词...")
    prompt = build_prompt(text)

    print("正在调用大模型，请稍等...")
    summary = call_llm(prompt)

    print("正在保存结果...")
    output_path = save_output(summary, args.output_dir)

    print(f"总结完成，结果已保存到：{output_path}")


if __name__ == "__main__":
    main()