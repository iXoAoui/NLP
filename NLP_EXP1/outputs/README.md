# 输出目录

运行实验脚本后会在本目录生成：

- `tokenized.txt`：jieba 分词后的语料
- `word2vec.model`：gensim Word2Vec 模型
- `word2vec.model.*.npy`：gensim 模型配套数组文件
- `vectors.txt`：词向量文本文件
- `word_vectors_pca.png`：PCA 可视化结果

这些文件由脚本生成，体积较大，默认不会上传到 GitHub。
