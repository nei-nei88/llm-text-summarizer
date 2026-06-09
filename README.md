# LLM Text Summarizer

这是我在 LLM Agent 学习路线第一周完成的基础项目。

该项目实现了一个基于 DeepSeek API 的文本总结器，支持读取本地文本文件，调用大模型生成结构化总结，并将结果保存为 Markdown 文件。

## 项目功能

- 读取本地 txt 文本
- 调用 DeepSeek 大模型 API
- 生成一句话总结
- 生成三个核心要点
- 生成关键词
- 生成可继续追问的问题
- 保存为 Markdown 文件
- 支持命令行参数指定输入文件和输出目录

## 技术栈

- Python
- DeepSeek API
- OpenAI Compatible API
- python-dotenv
- argparse

## 项目结构

```text
llm-text-summarizer/
├── .env.example
├── .gitignore
├── README.md
├── input.txt
├── requirements.txt
├── summarizer.py
└── outputs/