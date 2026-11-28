# NLP Exp 6：Qwen 系列模型应用

调用通义千问（Qwen）API 完成 Prompt 设计、代码生成与参数调优实验，并实现一个「输入任务描述 → 返回生成代码」的 Flask 网页应用。

## 项目结构

```text
NLP_EXP6/
├── api.py                  # 摘要生成 / 代码生成的最小封装
├── prompt_experiments.py   # 多种场景 Prompt 设计与对比（摘要、情感分析、知识问答等）
├── code_generation.py      # 代码生成 + 自动执行 + 结果校验
├── param_test.py           # temperature / top_p 参数扫描
├── web_app.py              # Flask 应用：POST /generate 返回生成的代码
├── test_web.py             # 网页接口测试脚本
├── temp_fetch_save.py      # 生成代码的示例任务：抓取 API 并保存 CSV
├── posts.csv               # 上述任务的抓取结果示例
└── requirements.txt
```

## 环境与 API Key

```bash
pip install -r requirements.txt
```

**仓库中不含任何 API Key**，所有脚本都是从环境变量读取：

```powershell
# PowerShell（当前会话生效）
$env:DASHSCOPE_API_KEY = "sk-你的key"

# 或永久写入用户环境变量
setx DASHSCOPE_API_KEY "sk-你的key"
```

Key 在[阿里云百炼平台](https://bailian.console.aliyun.com/)创建。**请勿把 Key 写进代码或提交到仓库。**

## 运行

```bash
python api.py                 # 摘要 + 代码生成示例
python prompt_experiments.py  # Prompt 对比实验
python code_generation.py     # 代码生成并执行
python param_test.py          # temperature / top_p 参数实验
python web_app.py             # 启动 Flask（默认 http://127.0.0.1:5000）
python test_web.py            # 另开终端测试接口
```

## 实验内容

1. **Prompt 设计**：同一任务用不同措辞 / 角色设定 / 输出格式约束对比效果；覆盖摘要生成、情感分析、概念解释、语言转换等场景。
2. **代码生成**：让模型生成排序、回文判断、API 抓取存 CSV 等函数，检查正确性并调试；`code_generation.py` 会直接执行生成的代码验证结果。
3. **参数影响**：固定 prompt，扫描 `temperature`（0–1）与 `top_p`，观察输出多样性、稳定性与重复度。
4. **Web 应用**：Flask + Qwen，前端提交任务描述，后端返回生成代码并可一键执行。

## 说明

课程实验代码，调用 `qwen-plus` 模型（OpenAI 兼容接口），用于对比大模型与自训练小模型（Exp2–Exp4）在泛化性、可控性与成本上的差异。
