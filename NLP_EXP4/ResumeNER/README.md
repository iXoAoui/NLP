# 数据目录（ResumeNER，不上传）

本目录内容被 `.gitignore` 忽略，仅保留本说明文件。运行前请放置：

```text
ResumeNER/
├── train.char.bmes
├── dev.char.bmes
├── test.char.bmes
└── pretrained_word_emb/
    └── word2vec.txt    # 预训练字向量，--use_w2v 时需要
```

- 格式：每行「字 标签」，句子之间空一行；标签集 BME（B 实体开始、M 实体中间、E 实体结束、O 非实体）
- 来源：ACL 2018 *Chinese NER using Lattice LSTM* <https://github.com/jiesutd/LatticeLSTM> 中的 ResumeNER
- 词向量路径与维度在 `models/config.py` 的 `TrainingConfig` 中修改
