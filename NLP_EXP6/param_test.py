import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ.get("DASHSCOPE_API_KEY"),
    base_url="https://dashscope.aliyuncs.com/compatible-mode/v1"
)

def call_qwen(prompt, temperature, top_p):
    response = client.chat.completions.create(
        model="qwen-plus",
        messages=[{"role": "user", "content": prompt}],
        temperature=temperature,
        top_p=top_p,
        max_tokens=150
    )
    return response.choices[0].message.content.strip()

prompt = "写一首关于夏天的七言绝句"

temperatures = [0.1, 0.5, 0.9]
top_ps = [0.3, 0.7, 1.0]

print("参数影响实验结果：")
print("="*60)
results = []
for t in temperatures:
    for p in top_ps:
        print(f"\n--- temperature={t}, top_p={p} ---")
        result = call_qwen(prompt, t, p)
        print(result)
        results.append((t, p, result))
        print("-"*40)