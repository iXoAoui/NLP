# NLP 课程实验

自然语言处理课程实验的代码与结果汇总，共 6 个实验，均使用 Python / PyTorch 完成。

> 仓库只保留**代码、配置、实验曲线与说明文档**。数据集、预训练词向量、训练好的模型、虚拟环境与 API Key 均不上传（体积与安全原因），各实验目录的 `README.md` 与数据目录内的说明写明了放置方式。

## 实验一览

| 目录 | 实验 | 主要内容 | 数据集 |
| --- | --- | --- | --- |
| [`NLP_EXP1`](NLP_EXP1/README.md) | 词向量 | jieba 分词 + Word2Vec 训练，词语相似度、类比、PCA 可视化 | 课程提供语料 |
| [`NLP_EXP2`](NLP_EXP2/README.md) | 文本分类 | TextCNN / TextRNN / FastText / TextRCNN / DPCNN / Transformer / BiLSTM 对比 + 超参数实验 | THUCNews 子集 |
| [`NLP_EXP3`](NLP_EXP3/README.md) | 句法分析 | Biaffine Attention 依存解析，不同维度/领域词向量与优化器对比 | CTB5.1 |
| [`NLP_EXP4`](NLP_EXP4/README.md) | 信息抽取 | BiLSTM、BiLSTM+CRF、CNN+CRF 命名实体识别，预训练词向量对比 | ResumeNER |
| [`NLP_EXP5`](NLP_EXP5/README.md) | 预训练模型 | 从零实现 BERT（MLM + NSP）并在小语料上预训练 | 自建小型语料 |
| [`NLP_EXP6`](NLP_EXP6/README.md) | 大模型应用 | Qwen API：Prompt 设计、代码生成、temperature/top_p 实验、Flask 应用 | — |

## 通用约定

每个实验目录下：

```text
NLP_EXPx/
├── README.md          # 实验说明（环境、数据准备、运行方式、实验内容）
├── requirements.txt   # 依赖
└── ...                # 源码、配置、结果图
```

- **数据不进仓库**：放在各实验指定的目录（如 `NLP_EXP2/THUCNews/`、`NLP_EXP3/Data/`、`NLP_EXP4/ResumeNER/`），这些目录内只有一份说明文件。
- **模型与中间产物不进仓库**：`ckpts/`、`Save_All/`、`*.pkl`、`*.pt` 等由训练脚本生成。
- **密钥不进仓库**：`NLP_EXP6` 从环境变量 `DASHSCOPE_API_KEY` 读取 Key，仓库内无任何明文 Key。

## 环境

Python 3.8+，各实验依赖见目录内 `requirements.txt`，建议每个实验单独建虚拟环境：

```bash
cd NLP_EXPx
python -m venv .venv
source .venv/Scripts/activate      # Windows Git Bash；PowerShell 用 .\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

## 说明

部分实验的基线代码来自课程提供的参考实现或开源项目（具体来源在各实验 `README.md` 中注明），实验设计、代码调试、对比实验与结果分析由本人完成。本项目仅用于课程学习。
