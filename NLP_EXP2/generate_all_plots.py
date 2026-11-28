# coding: UTF-8
import os
import numpy as np
import matplotlib.pyplot as plt
from tensorboard.backend.event_processing.event_accumulator import EventAccumulator

# ====================== 全局配置 ======================
# 设置matplotlib中文字体（解决中文显示问题）
plt.rcParams['font.sans-serif'] = ['SimHei']  # 用黑体显示中文
plt.rcParams['axes.unicode_minus'] = False  # 正常显示负号

# 图表样式配置
FIG_SIZE = (10, 7)  # 图表大小
DPI = 300  # 图片分辨率
FONT_SIZE_TITLE = 18
FONT_SIZE_LABEL = 14
FONT_SIZE_LEGEND = 12
FONT_SIZE_TICKS = 12
GRID_ALPHA = 0.7
LINE_WIDTH = 2

# 定义统一的颜色和线条样式
COLORS = ['#1f77b4', '#ff7f0e', '#2ca02c', '#d62728', '#9467bd']
LINESTYLES = ['-', '-', '-', '-', '-']

# 基础日志目录（你手动创建的那个）
BASE_LOG_DIR = 'experiment_logs'

# 图片保存目录
SAVE_DIR = 'experiment_plots'
if not os.path.exists(SAVE_DIR):
    os.makedirs(SAVE_DIR)


# ====================== 核心函数 ======================
def read_tb_log(log_dir, tag='loss/train'):
    """
    读取TensorBoard日志文件中的数据
    :param log_dir: 日志目录路径
    :param tag: 要读取的标签，原代码中是'loss/train'和'loss/dev'
    :return: steps数组, values数组
    """
    try:
        event_acc = EventAccumulator(log_dir)
        event_acc.Reload()

        # 获取所有scalar数据
        scalar_tags = event_acc.Tags()['scalars']
        if tag not in scalar_tags:
            print(f"警告：日志目录 {log_dir} 中没有找到标签 {tag}")
            return np.array([]), np.array([])

        # 提取数据
        events = event_acc.Scalars(tag)
        steps = np.array([event.step for event in events])
        values = np.array([event.value for event in events])

        return steps, values
    except Exception as e:
        print(f"读取日志目录 {log_dir} 时出错：{e}")
        return np.array([]), np.array([])


def plot_comparison(log_info, title, xlabel='训练步数', ylabel='损失值', save_path=None, tag='loss/train'):
    """
    绘制多条曲线在同一张图上
    :param log_info: 字典，键为图例名称，值为日志目录路径
    :param title: 图表标题
    :param xlabel: x轴标签
    :param ylabel: y轴标签
    :param save_path: 图片保存路径
    :param tag: 要绘制的标签，'loss/train'或'loss/dev'
    """
    plt.figure(figsize=FIG_SIZE)

    for i, (label, log_dir) in enumerate(log_info.items()):
        steps, values = read_tb_log(log_dir, tag=tag)
        if len(steps) == 0:
            continue
        plt.plot(steps, values,
                 color=COLORS[i % len(COLORS)],
                 linestyle=LINESTYLES[i % len(LINESTYLES)],
                 linewidth=LINE_WIDTH,
                 label=label)

    plt.title(title, fontsize=FONT_SIZE_TITLE)
    plt.xlabel(xlabel, fontsize=FONT_SIZE_LABEL)
    plt.ylabel(ylabel, fontsize=FONT_SIZE_LABEL)
    plt.legend(fontsize=FONT_SIZE_LEGEND)
    plt.grid(True, linestyle='--', alpha=GRID_ALPHA)
    plt.tick_params(axis='both', labelsize=FONT_SIZE_TICKS)

    if save_path:
        plt.savefig(save_path, dpi=DPI, bbox_inches='tight')
        print(f"图片已保存到：{save_path}")
    else:
        plt.show()

    plt.close()


# ====================== 批量生成所有图表 ======================
if __name__ == '__main__':
    print("开始生成所有对比图...")

    # ====================== TextCNN 图表 ======================
    print("\n正在生成TextCNN的图表...")

    # 1. Batch Size 对比
    textcnn_batchsize_logs = {
        'batch_size=8': os.path.join(BASE_LOG_DIR, 'TextCNN', 'batchsize_8'),
        'batch_size=16': os.path.join(BASE_LOG_DIR, 'TextCNN', 'batchsize_16'),
        'batch_size=32': os.path.join(BASE_LOG_DIR, 'TextCNN', 'batchsize_32'),
        'batch_size=64': os.path.join(BASE_LOG_DIR, 'TextCNN', 'batchsize_64'),
        'batch_size=128': os.path.join(BASE_LOG_DIR, 'TextCNN', 'batchsize_128')
    }
    plot_comparison(
        textcnn_batchsize_logs,
        title='TextCNN不同Batch Size训练集损失对比',
        save_path=os.path.join(SAVE_DIR, 'TextCNN_batchsize_train_loss.png'),
        tag='loss/train'
    )
    plot_comparison(
        textcnn_batchsize_logs,
        title='TextCNN不同Batch Size验证集损失对比',
        save_path=os.path.join(SAVE_DIR, 'TextCNN_batchsize_dev_loss.png'),
        tag='loss/dev'
    )

    # 2. Learning Rate 对比
    textcnn_lr_logs = {
        'lr=1e-2': os.path.join(BASE_LOG_DIR, 'TextCNN', 'lr_1e-2'),
        'lr=5e-3': os.path.join(BASE_LOG_DIR, 'TextCNN', 'lr_5e-3'),
        'lr=1e-3': os.path.join(BASE_LOG_DIR, 'TextCNN', 'lr_1e-3'),
        'lr=5e-4': os.path.join(BASE_LOG_DIR, 'TextCNN', 'lr_5e-4'),
        'lr=1e-4': os.path.join(BASE_LOG_DIR, 'TextCNN', 'lr_1e-4')
    }
    plot_comparison(
        textcnn_lr_logs,
        title='TextCNN不同学习率训练集损失对比',
        save_path=os.path.join(SAVE_DIR, 'TextCNN_lr_train_loss.png'),
        tag='loss/train'
    )
    plot_comparison(
        textcnn_lr_logs,
        title='TextCNN不同学习率验证集损失对比',
        save_path=os.path.join(SAVE_DIR, 'TextCNN_lr_dev_loss.png'),
        tag='loss/dev'
    )

    # 3. Embedding Size 对比
    textcnn_embed_logs = {
        'embedding_size=64': os.path.join(BASE_LOG_DIR, 'TextCNN', 'embed_64'),
        'embedding_size=128': os.path.join(BASE_LOG_DIR, 'TextCNN', 'embed_128'),
        'embedding_size=256': os.path.join(BASE_LOG_DIR, 'TextCNN', 'embed_256'),
        'embedding_size=300': os.path.join(BASE_LOG_DIR, 'TextCNN', 'embed_300')
    }
    plot_comparison(
        textcnn_embed_logs,
        title='TextCNN不同嵌入维度训练集损失对比',
        save_path=os.path.join(SAVE_DIR, 'TextCNN_embed_train_loss.png'),
        tag='loss/train'
    )
    plot_comparison(
        textcnn_embed_logs,
        title='TextCNN不同嵌入维度验证集损失对比',
        save_path=os.path.join(SAVE_DIR, 'TextCNN_embed_dev_loss.png'),
        tag='loss/dev'
    )

    # 4. Dropout 对比
    textcnn_dropout_logs = {
        'dropout=0.1': os.path.join(BASE_LOG_DIR, 'TextCNN', 'dropout_0.1'),
        'dropout=0.2': os.path.join(BASE_LOG_DIR, 'TextCNN', 'dropout_0.2'),
        'dropout=0.3': os.path.join(BASE_LOG_DIR, 'TextCNN', 'dropout_0.3'),
        'dropout=0.4': os.path.join(BASE_LOG_DIR, 'TextCNN', 'dropout_0.4'),
        'dropout=0.5': os.path.join(BASE_LOG_DIR, 'TextCNN', 'dropout_0.5')
    }
    plot_comparison(
        textcnn_dropout_logs,
        title='TextCNN不同Dropout训练集损失对比',
        save_path=os.path.join(SAVE_DIR, 'TextCNN_dropout_train_loss.png'),
        tag='loss/train'
    )
    plot_comparison(
        textcnn_dropout_logs,
        title='TextCNN不同Dropout验证集损失对比',
        save_path=os.path.join(SAVE_DIR, 'TextCNN_dropout_dev_loss.png'),
        tag='loss/dev'
    )

    # ====================== BiLSTM 图表 ======================
    print("\n正在生成BiLSTM的图表...")

    # 1. Batch Size 对比
    bilstm_batchsize_logs = {
        'batch_size=8': os.path.join(BASE_LOG_DIR, 'BiLSTM', 'batchsize_8'),
        'batch_size=16': os.path.join(BASE_LOG_DIR, 'BiLSTM', 'batchsize_16'),
        'batch_size=32': os.path.join(BASE_LOG_DIR, 'BiLSTM', 'batchsize_32'),
        'batch_size=64': os.path.join(BASE_LOG_DIR, 'BiLSTM', 'batchsize_64'),
        'batch_size=128': os.path.join(BASE_LOG_DIR, 'BiLSTM', 'batchsize_128')
    }
    plot_comparison(
        bilstm_batchsize_logs,
        title='BiLSTM不同Batch Size训练集损失对比',
        save_path=os.path.join(SAVE_DIR, 'BiLSTM_batchsize_train_loss.png'),
        tag='loss/train'
    )
    plot_comparison(
        bilstm_batchsize_logs,
        title='BiLSTM不同Batch Size验证集损失对比',
        save_path=os.path.join(SAVE_DIR, 'BiLSTM_batchsize_dev_loss.png'),
        tag='loss/dev'
    )

    # 2. Learning Rate 对比
    bilstm_lr_logs = {
        'lr=1e-2': os.path.join(BASE_LOG_DIR, 'BiLSTM', 'lr_1e-2'),
        'lr=5e-3': os.path.join(BASE_LOG_DIR, 'BiLSTM', 'lr_5e-3'),
        'lr=1e-3': os.path.join(BASE_LOG_DIR, 'BiLSTM', 'lr_1e-3'),
        'lr=5e-4': os.path.join(BASE_LOG_DIR, 'BiLSTM', 'lr_5e-4'),
        'lr=1e-4': os.path.join(BASE_LOG_DIR, 'BiLSTM', 'lr_1e-4')
    }
    plot_comparison(
        bilstm_lr_logs,
        title='BiLSTM不同学习率训练集损失对比',
        save_path=os.path.join(SAVE_DIR, 'BiLSTM_lr_train_loss.png'),
        tag='loss/train'
    )
    plot_comparison(
        bilstm_lr_logs,
        title='BiLSTM不同学习率验证集损失对比',
        save_path=os.path.join(SAVE_DIR, 'BiLSTM_lr_dev_loss.png'),
        tag='loss/dev'
    )

    # 3. Embedding Size 对比
    bilstm_embed_logs = {
        'embedding_size=64': os.path.join(BASE_LOG_DIR, 'BiLSTM', 'embed_64'),
        'embedding_size=128': os.path.join(BASE_LOG_DIR, 'BiLSTM', 'embed_128'),
        'embedding_size=256': os.path.join(BASE_LOG_DIR, 'BiLSTM', 'embed_256'),
        'embedding_size=400': os.path.join(BASE_LOG_DIR, 'BiLSTM', 'embed_400')
    }
    plot_comparison(
        bilstm_embed_logs,
        title='BiLSTM不同嵌入维度训练集损失对比',
        save_path=os.path.join(SAVE_DIR, 'BiLSTM_embed_train_loss.png'),
        tag='loss/train'
    )
    plot_comparison(
        bilstm_embed_logs,
        title='BiLSTM不同嵌入维度验证集损失对比',
        save_path=os.path.join(SAVE_DIR, 'BiLSTM_embed_dev_loss.png'),
        tag='loss/dev'
    )

    # 4. Hidden Size 对比（仅BiLSTM有）
    bilstm_hidden_logs = {
        'hidden_size=64': os.path.join(BASE_LOG_DIR, 'BiLSTM', 'hidden_64'),
        'hidden_size=128': os.path.join(BASE_LOG_DIR, 'BiLSTM', 'hidden_128'),
        'hidden_size=256': os.path.join(BASE_LOG_DIR, 'BiLSTM', 'hidden_256')
    }
    plot_comparison(
        bilstm_hidden_logs,
        title='BiLSTM不同隐藏层大小训练集损失对比',
        save_path=os.path.join(SAVE_DIR, 'BiLSTM_hidden_train_loss.png'),
        tag='loss/train'
    )
    plot_comparison(
        bilstm_hidden_logs,
        title='BiLSTM不同隐藏层大小验证集损失对比',
        save_path=os.path.join(SAVE_DIR, 'BiLSTM_hidden_dev_loss.png'),
        tag='loss/dev'
    )

    # 5. Dropout 对比
    bilstm_dropout_logs = {
        'dropout=0.1': os.path.join(BASE_LOG_DIR, 'BiLSTM', 'dropout_0.1'),
        'dropout=0.2': os.path.join(BASE_LOG_DIR, 'BiLSTM', 'dropout_0.2'),
        'dropout=0.3': os.path.join(BASE_LOG_DIR, 'BiLSTM', 'dropout_0.3'),
        'dropout=0.4': os.path.join(BASE_LOG_DIR, 'BiLSTM', 'dropout_0.4'),
        'dropout=0.5': os.path.join(BASE_LOG_DIR, 'BiLSTM', 'dropout_0.5')
    }
    plot_comparison(
        bilstm_dropout_logs,
        title='BiLSTM不同Dropout训练集损失对比',
        save_path=os.path.join(SAVE_DIR, 'BiLSTM_dropout_train_loss.png'),
        tag='loss/train'
    )
    plot_comparison(
        bilstm_dropout_logs,
        title='BiLSTM不同Dropout验证集损失对比',
        save_path=os.path.join(SAVE_DIR, 'BiLSTM_dropout_dev_loss.png'),
        tag='loss/dev'
    )

    print("\n所有图表生成完成！")
    print(f"图片保存在：{os.path.abspath(SAVE_DIR)} 文件夹中")