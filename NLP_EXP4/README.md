# NLP Exp 4：命名实体识别（信息抽取）

基于 PyTorch 的中文命名实体识别实验，数据集为 ACL 2018 *Chinese NER using Lattice LSTM* 发布的 ResumeNER 简历数据（BME 标注）。对比 BiLSTM、BiLSTM+CRF、CNN+CRF，以及使用 / 不使用预训练词向量的效果。

## 项目结构

```text
NLP_EXP4/
├── main.py          # 训练入口（--model cnn/bilstm --crf --use_w2v）
├── data.py          # 语料读取、词表构建、词向量加载
├── utils.py         # tag 映射扩展、CRF 数据预处理
├── evaluate.py      # 训练 + 评估流程
├── evaluating.py    # 分类报告（P/R/F1）
├── test.py          # 加载 ckpt 单独测试
├── models/          # base_model / cnn / bilstm / crf 等模型定义与 config.py
├── ResumeNER/       # 数据集与预训练词向量（本地放置，不上传）
├── ckpts/           # 训练好的模型（本地生成，不上传）
├── requirements.txt
└── requirement.txt  # 上游原始依赖清单
```

## 数据准备

`ResumeNER/` 不上传，需按 `ResumeNER/README.md` 放置：

```text
ResumeNER/
├── train.char.bmes     # 训练集，每行「字 标签」，空行分句
├── dev.char.bmes
├── test.char.bmes
└── pretrained_word_emb/
    └── word2vec.txt    # 预训练字向量（--use_w2v 时需要）
```

标注集为 BME：B 实体开头、M 实体中间、E 实体结尾、O 非实体。数据来自 [LatticeLSTM](https://github.com/jiesutd/LatticeLSTM) 仓库中的 ResumeNER。

## 环境

```bash
pip install -r requirements.txt
```

## 运行

```bash
python main.py --model bilstm              # BiLSTM
python main.py --model bilstm --crf        # BiLSTM + CRF
python main.py --model cnn --crf           # CNN + CRF
python main.py --model bilstm --crf --use_w2v   # 加预训练词向量
python test.py                             # 用 ckpts/ 里的模型做测试
```

超参数在 `models/config.py`（`TrainingConfig`：batch_size、lr、epoches、emb_size、词向量路径；`LSTMConfig` / `CNNConfig`：隐层维度、CNN 层数）。

## 实验内容

1. BiLSTM vs BiLSTM+CRF：验证 CRF 层对标签序列约束的作用。
2. BiLSTM+CRF vs CNN+CRF：替换编码器为 CNN，并调整卷积核尺寸与 filter/channel 数。
3. 预训练词向量 vs 随机初始化：实现词向量初始化函数并对比 P/R/F1。

评价指标为各实体类别的 precision / recall / F1 与整体 micro-F1。

## 说明

模型结构参考 LatticeLSTM 仓库中的 NER 实现与课程提供的基线代码，本人完成 CRF 层接入、CNN 版本改造、词向量加载与全部对比实验。
