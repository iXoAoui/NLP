# NLP Exp 3：依存句法分析实验

基于 PyTorch 复现 Deep Biaffine Attention 的图式（graph-based）依存句法分析器，在 CTB5.1 中文树库上训练，完成「不同维度 / 不同领域预训练词向量」与「不同优化器」的对比实验。

## 项目结构

```text
NLP_EXP3/
├── main.py              # 训练 / 测试入口（--config --device --train/--test）
├── trainer.py           # 训练循环、UAS/LAS 评估
├── test.py              # 单独测试已保存模型
├── plot_loss.py         # 绘制训练 loss 曲线
├── run_train_p.sh       # 后台训练脚本
├── Config/              # config.cfg 超参数与路径配置
├── DataUtils/           # 词表、语料读取、词向量加载
├── Dataloader/          # batch 构造、padding、bucket
├── Model/               # BiLSTM + Biaffine 打分器
├── Data/                # 数据集与词向量（本地放置，不上传）
├── Save_All/            # 模型与中间结果（本地生成，不上传）
├── requirements.txt
└── README_original.md   # 上游项目原始说明
```

## 数据准备

`Data/` 不上传，需按 `Data/README.md` 放置：

| 路径 | 内容 |
| --- | --- |
| `Data/ctb51/train.conll`、`dev.conll`、`test.conll` | CTB5.1 转换后的 CoNLL 格式树库 |
| `Data/Embed/sgns.baidubaike.bigram-char` | 中文预训练字向量（换维度/换领域即替换本文件） |

语料来自 NLP&CC 2013 技术评测样例（中文树库），下载：<http://tcci.ccf.org.cn/conference/2013/dldoc/evsam05.zip>；词向量可用 [Chinese-Word-Vectors](https://github.com/Embedding/Chinese-Word-Vectors) 的百度百科 / 微博 / 搜狗等版本，用来做「不同领域」的对比。

## 环境

Python 3.6+、PyTorch（GPU 建议）、NumPy、tqdm、matplotlib。

```bash
pip install -r requirements.txt
```

## 运行

```bash
# 训练（先按需修改 Config/config.cfg 中的路径与超参）
python -u main.py --config ./Config/config.cfg --device cuda:0 --train -p

# 测试 / 只做评估
python -u main.py --config ./Config/config.cfg --device cuda:0 --test -p

# 绘制 loss 曲线
python plot_loss.py
```

`Config/config.cfg` 关键项：`pretrained_embed_file`（词向量路径）、`embed_dim`（词向量维度）、`[Optimizer]` 段的 `adam` / `sgd` 开关与 `learning_rate`。

## 实验内容

1. **不同维度词向量**：修改 `embed_dim` 与对应的 `pretrained_embed_file`，比较 UAS/LAS。
2. **不同领域词向量**：替换为百科 / 新闻 / 微博等领域预训练向量，比较跨领域迁移效果。
3. **不同优化器**：Adam 与 SGD（含学习率、权重衰减、梯度裁剪）对比收敛速度与最终指标。

评测指标为 UAS / LAS，训练日志由 `run_train_p.sh` 重定向到 `log` 文件。

## 说明

代码为 `Deep Biaffine Attention for Neural Dependency Parsing`（arXiv:1611.01734）的 PyTorch 复现，上游见 `README_original.md`；本人完成环境配置、数据转换、参数调整与对比实验。
