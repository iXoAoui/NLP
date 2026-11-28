# 数据目录（THUCNews 子集，不上传）

本目录内容被 `.gitignore` 忽略，仅保留本说明文件。运行前请把数据放在这里：

```text
THUCNews/
├── train.txt      # 训练集，每行「文本\t类别」
├── dev.txt        # 验证集
├── test.txt       # 测试集
├── class.txt      # 10 个类别，每行一个
└── embedding_SougouNews.npz   # 300 维预训练字向量（--embedding random 时不需要）
```

数据集：<https://github.com/649453932/Chinese-Text-Classification-Pytorch>（THUCNews 20 万条新闻标题）
预训练字向量：<https://github.com/Embedding/Chinese-Word-Vectors>（搜狗新闻 Word+Character 300d）
