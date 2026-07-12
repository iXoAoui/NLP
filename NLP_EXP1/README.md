# NLP Exp 1：词向量实验

本项目整理自“自然语言处理实验 1：词向量实验”，主程序为课程参考代码 `参考代码.py`。代码完成 jieba 分词、gensim Word2Vec 训练、词语相似度计算、最相似词查询、词向量类比和 PCA 可视化。

## 项目结构

```text
NLP_Exp1/
├── 参考代码.py                 # 实验主程序
├── data/
│   └── raw/
│       └── README.md          # 数据放置说明
├── outputs/
│   └── README.md              # 运行结果说明
├── requirements.txt           # Python 依赖
├── .gitignore                 # GitHub 忽略规则
└── README.md
```

`data/raw/` 和 `outputs/` 默认被 `.gitignore` 忽略，避免把数据集、模型文件和 100MB 以上的词向量文本误传到 GitHub。

## 实验要求对应关系

- 使用 `jieba.cut(text)` 对语料分词
- 使用 `gensim.models.word2vec.Word2Vec` 训练词向量
- 使用 `model.wv.similarity('中国', '中华')` 做词语相似度比较
- 使用 `model.wv.most_similar(positive=['武汉'], topn=5)` 查询最相似词
- 使用 `model.wv.most_similar(positive=['湖北', '成都'], negative=['武汉'], topn=5)` 做词向量类比
- 使用 `sklearn.decomposition.PCA` 降维，并用 `matplotlib` 生成可视化图片

## 运行环境

本地验证环境：

- Python 3.12.5
- jieba 0.42.1
- gensim 4.4.0
- numpy 2.4.4
- scikit-learn 1.8.0
- matplotlib 3.10.8
- seaborn 0.13.2

## 从零运行

1. 进入项目目录：

```powershell
cd D:\pycharm\NLP_Exp1
```

2. 创建并激活虚拟环境：

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

3. 安装依赖：

```powershell
pip install -r requirements.txt
```

4. 准备数据集。

如果 `data\raw\实验一数据集.txt` 不存在，从课程目录复制：

```powershell
Copy-Item -LiteralPath "D:\Desktop\专业课\自然语言处理实验\1 词向量实验\1词向量实验代码\词向量实验数据集.txt" -Destination ".\data\raw\实验一数据集.txt"
```

5. 运行实验：

```powershell
python .\参考代码.py
```

6. 查看结果：

```text
outputs/tokenized.txt
outputs/word2vec.model
outputs/vectors.txt
outputs/word_vectors_pca.png
```
