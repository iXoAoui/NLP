import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ.get("DASHSCOPE_API_KEY"),
    base_url="https://dashscope.aliyuncs.com/compatible-mode/v1"
)


def call_qwen(prompt, temperature=0.7, max_tokens=300, top_p=0.9):
    response = client.chat.completions.create(
        model="qwen-plus",
        messages=[{"role": "user", "content": prompt}],
        temperature=temperature,
        top_p=top_p,
        max_tokens=max_tokens
    )
    return response.choices[0].message.content.strip()


if __name__ == "__main__":
    # ========== 1. 新闻摘要（优化前后对比） ==========
    title = "中国科学家成功研制出新型量子计算原型机‘九章三号’"

    # 初始 Prompt（未加长度限制）
    prompt_raw = f"请根据以下新闻标题生成摘要：{title}"
    print("【新闻摘要 - 初始Prompt】")
    print(call_qwen(prompt_raw, temperature=0.3))
    print("\n--- 优化后（限制20字以内） ---")
    prompt_optimized = f"请根据以下新闻标题生成一句话摘要，不超过20字：{title}"
    print(call_qwen(prompt_optimized, temperature=0.3))

    print("\n" + "=" * 60 + "\n")

    # ========== 2. 情感分析（带格式要求） ==========
    text = "等了两个小时还没轮到，服务态度极差，再也不会来了。"
    prompt_sentiment = "分析以下文本的情感极性（积极/消极/中性），输出格式：情感：XXX，置信度：XX%\n文本：" + text
    print("【情感分析】")
    print(call_qwen(prompt_sentiment, temperature=0.2))

    print("\n" + "=" * 60 + "\n")

    # ========== 3. 语言转换（中文→英文） ==========
    chinese = "深度学习是机器学习的一个子集，它使用多层神经网络来学习数据的表示。"
    prompt_translate = f"将以下中文翻译成英文，要求语法准确、表达自然：{chinese}"
    print("【语言转换】")
    print(call_qwen(prompt_translate, temperature=0.1))

    print("\n" + "=" * 60 + "\n")

    # ========== 4. 知识问答（通俗解释） ==========
    prompt_explain = "请用小学生能听懂的话解释什么是‘云计算’。"
    print("【知识问答】")
    print(call_qwen(prompt_explain, temperature=0.5))

    print("\n" + "=" * 60 + "\n")

    # ========== 5. 诗歌生成（创意任务） ==========
    prompt_poem = "写一首描写夏天的五言绝句，要求押韵。"
    print("【诗歌生成】")
    print(call_qwen(prompt_poem, temperature=0.8))