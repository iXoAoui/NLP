# NLP Exp 2：中文文本分类实验

基于 PyTorch 的中文文本分类实验，数据集为 THUCNews 新闻标题子集（10 类，每类 2 万条），在 TextCNN、TextRNN、FastText、TextRCNN、TextRNN_Att、DPCNN、Transformer 以及自实现的 BiLSTM 上对比效果，并完成学习率、batch size、词向量维度、隐层维度、dropout 的超参数实验。

## 项目结构

```text
NLP_EXP2/
├── run.py                  # 训练入口（--model 选择模型）
├── train_eval.py           # 训练 / 评估流程
├── utils.py                # 字符级数据加载、词向量加载
├── utils_fasttext.py       # FastText 专用的数据加载
├── models/                 # 各模型定义（TextCNN、TextRNN、BiLSTM……）
├── generate_all_plots.py   # 从 TensorBoard 日志批量生成对比曲线
├── experiment_plots/       # 超参数实验结果曲线（已上传）
├── experiment_logs/        # TensorBoard 原始日志
├── THUCNews/               # 数据集（本地放置，不上传）
├── requirements.txt
└── README_original.md      # 上游项目原始说明
```

## 数据准备

数据默认不上传，需要在 `THUCNews/` 下放置（`THUCNews/README.md` 有说明）：

| 文件 | 内容 |
| --- | --- |
| `train.txt` / `dev.txt` / `test.txt` | 每行 `文本\t类别`，UTF-8 |
| `class.txt` | 10 个类别名称，每行一个 |
| `embedding_SougouNews.npz` | 搜狗新闻 300 维预训练字向量（`--embedding random` 时可不放） |

数据集来自 [THUCNews](http://thuctc.thunlp.org/)，本实验使用其中 20 万条新闻标题；预训练字向量为 [Chinese-Word-Vectors](https://github.com/Embedding/Chinese-Word-Vectors) 的搜狗新闻版本。

## 环境

```bash
pip install -r requirements.txt
```

## 运行

```bash
python run.py --model TextCNN            # 可选：TextCNN/TextRNN/FastText/TextRCNN/TextRNN_Att/DPCNN/Transformer/BiLSTM
python run.py --model BiLSTM --embedding random
python generate_all_plots.py             # 由 experiment_logs 生成 experiment_plots 中的对比图
```

## 实验内容

1. **模型对比**：在相同数据划分下训练 8 个模型，比较验证集/测试集准确率与收敛速度。
2. **超参数实验**（TextCNN 与 BiLSTM 各一组，曲线见 `experiment_plots/`）：

| 超参数 | 取值 |
| --- | --- |
| learning rate | 1e-2 / 1e-3 / 1e-4 |
| batch size | 8 / 16 / 32 / 64 / 128 |
| embedding dim | 64 / 128 / 256 / 400 |
| hidden size | 64 / 128 / 256 |
| dropout | 0.1 / 0.2 / 0.3 / 0.4 / 0.5 |

各组训练/验证 loss 曲线已保存在 `experiment_plots/`，文件名形如 `BiLSTM_lr_train_loss.png`，具体分析与结论见实验报告。

## 说明

上游基线代码来自 `Chinese-Text-Classification-Pytorch`（Anti-996 License，见 `LICENSE` 与 `README_original.md`），本人在此基础上新增 BiLSTM 模型、超参数实验脚本与结果绘图脚本，并完成全部实验与结果分析。
