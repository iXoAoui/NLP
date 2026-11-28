# 数据目录（CTB5.1 + 预训练词向量，不上传）

本目录内容被 `.gitignore` 忽略，仅保留本说明文件。运行前请放置：

```text
Data/
├── ctb51/
│   ├── train.conll
│   ├── dev.conll
│   └── test.conll
└── Embed/
    └── sgns.baidubaike.bigram-char    # 中文预训练字向量
```

- 树库：NLP&CC 2013 技术评测样例 <http://tcci.ccf.org.cn/conference/2013/dldoc/evsam05.zip>，需转换为 CoNLL 格式（词、头、依存关系）
- 词向量：<https://github.com/Embedding/Chinese-Word-Vectors>（百度百科 / 微博 / 搜狗等，用于不同领域对比）
- 路径在 `Config/config.cfg` 中配置（`[Data]` 与 `[Embed]` 段），换词向量时同时修改 `pretrained_embed_file` 与 `embed_dim`
