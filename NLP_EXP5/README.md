# Simple BERT from Scratch with PyTorch

基于 **PyTorch** 从零实现的简易 BERT 模型，完成 **Masked Language Model (MLM)** 和 **Next Sentence Prediction (NSP)** 两个预训练任务。

本项目为课程实验，实现了 BERT 的主要组成部分，包括词向量、位置编码、多头自注意力、Transformer Encoder、MLM 和 NSP，并在一个小型英文对话语料上进行训练与测试。

---

## 项目结构

```text
.
├── bert.py            # BERT完整实现（数据处理、模型、训练、测试）
├── README.md
├── requirements.txt
└── .gitignore
```

---

## 环境

- Python 3.10+
- PyTorch
- NumPy

安装依赖：

```bash
pip install -r requirements.txt
```

`requirements.txt`

```txt
torch>=2.0
numpy>=1.24
```

---

## 运行

```bash
python bert.py
```

程序将自动完成：

1. 文本预处理
2. 构建词表
3. 生成 MLM / NSP 数据
4. 构建 BERT 模型
5. 模型训练
6. 输出测试结果

---

## 模型结构

本项目实现了 BERT 的主要模块：

- Token Embedding
- Position Embedding
- Segment Embedding
- Scaled Dot-Product Attention
- Multi-Head Self-Attention
- Feed Forward Network
- Transformer Encoder
- Masked Language Model (MLM)
- Next Sentence Prediction (NSP)

模型整体流程如下：

```text
Input
   │
Embedding
(Token + Position + Segment)
   │
Transformer Encoder × N
   │
 ├───────────────┐
 │               │
MLM Head     NSP Head
```

---

## 默认参数

主要参数位于 `bert.py` 顶部：

| 参数          | 默认值 |
| ------------- | -----: |
| maxlen        |     30 |
| batch_size    |      6 |
| max_pred      |      5 |
| n_layers      |      2 |
| n_heads       |     12 |
| d_model       |    768 |
| d_ff          |   3072 |
| d_k / d_v     |     64 |
| learning_rate |  0.001 |
| epochs        |    200 |

修改对应变量即可完成参数实验。

---

## 实现内容

本项目主要实现了：

- 文本预处理与词表构建
- MLM 数据生成
- NSP 数据生成
- Attention Mask
- 多头注意力机制
- Transformer Encoder
- 联合训练 MLM 与 NSP
- 模型测试

训练过程中同时计算：

```text
Loss = MLM Loss + NSP Loss
```

测试阶段输出：

- 原始输入
- Masked Token 预测结果
- NSP 预测结果

---

## 实验说明

训练语料采用一个小型英文对话数据集，仅用于演示 BERT 预训练流程。

实验过程中发现：

- 标准 BERT 参数在小数据集上较难收敛；
- 减少 Encoder 层数能够提高训练效果；
- 固定随机种子能够提高实验结果的可复现性。

---

## License

本项目仅用于课程学习与实验研究。
