import os
import re
import subprocess
import requests
import csv
from openai import OpenAI

client = OpenAI(
    api_key=os.environ.get("DASHSCOPE_API_KEY"),
    base_url="https://dashscope.aliyuncs.com/compatible-mode/v1"
)

def generate_code(prompt_description, temperature=0.2):
    response = client.chat.completions.create(
        model="qwen-plus",
        messages=[{"role": "user", "content": prompt_description}],
        temperature=temperature,
        max_tokens=600
    )
    return response.choices[0].message.content.strip()

def extract_code(text):
    """从包含markdown代码块的文本中提取Python代码"""
    pattern = r"```python\n(.*?)```"
    match = re.search(pattern, text, re.DOTALL)
    if match:
        return match.group(1)
    # 如果没有代码块标记，直接返回原文本
    return text

# 任务1：生成回文判断函数
prompt1 = """
请生成一个Python函数 is_palindrome(s)，判断输入的字符串s是否为回文。
要求：
- 忽略大小写和非字母数字字符（只考虑字母和数字）
- 如果是回文返回True，否则返回False
- 只输出函数定义，不要包含测试代码。
"""
print("【生成回文函数】")
code1_raw = generate_code(prompt1)
code1 = extract_code(code1_raw)
print("生成的代码：")
print(code1)

# 自动测试回文函数
exec_globals = {}
try:
    exec(code1, exec_globals)
    is_palindrome = exec_globals['is_palindrome']
    test1 = is_palindrome("A man, a plan, a canal: Panama")
    test2 = is_palindrome("race a car")
    print(f"\n测试1 ('A man, a plan, a canal: Panama'): {test1} (预期 True)")
    print(f"测试2 ('race a car'): {test2} (预期 False)")
except Exception as e:
    print(f"代码执行错误: {e}")

print("\n" + "="*60 + "\n")

# 任务2：生成从API获取数据并保存为CSV的脚本
prompt2 = """
请编写一个完整的Python脚本，实现以下功能：
1. 使用requests库从 https://jsonplaceholder.typicode.com/posts 获取数据
2. 提取每条数据的 userId, id, title 三个字段
3. 使用csv模块将数据保存到当前目录下的 posts.csv 文件中（包含表头）
4. 打印"保存成功，共保存X条记录"
只输出代码，不要额外解释。
"""
print("【生成API数据保存脚本】")
code2_raw = generate_code(prompt2)
code2 = extract_code(code2_raw)
print("生成的脚本：")
print(code2)

# 可选择是否自动执行生成的脚本（谨慎）
# 将脚本保存到临时文件并执行
with open("temp_fetch_save.py", "w", encoding="utf-8") as f:
    f.write(code2)
print("\n已将脚本保存为 temp_fetch_save.py，请手动运行以验证。")