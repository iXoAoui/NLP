"""
绘制损失函数曲线脚本
用法：python plot_loss.py <loss_data.json路径>
"""

import json
import matplotlib.pyplot as plt
import sys
import os


def plot_loss(loss_file_path):
    # 读取数据
    with open(loss_file_path, 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    train_losses = data.get('train_losses', [])
    dev_uas = data.get('dev_uas', [])
    dev_las = data.get('dev_las', [])
    
    epochs = list(range(1, len(train_losses) + 1))
    
    # 创建图形
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 5))
    
    # 绘制训练损失
    ax1.plot(epochs, train_losses, 'b-', marker='o', label='Train Loss')
    ax1.set_xlabel('Epoch')
    ax1.set_ylabel('Loss')
    ax1.set_title('Training Loss Curve')
    ax1.legend()
    ax1.grid(True)
    
    # 绘制 UAS 和 LAS
    ax2.plot(epochs, dev_uas, 'r-', marker='s', label='Dev UAS')
    ax2.plot(epochs, dev_las, 'g-', marker='^', label='Dev LAS')
    ax2.set_xlabel('Epoch')
    ax2.set_ylabel('Score (%)')
    ax2.set_title('Dev UAS and LAS Curve')
    ax2.legend()
    ax2.grid(True)
    
    plt.tight_layout()
    
    # 保存图片
    save_dir = os.path.dirname(loss_file_path)
    save_path = os.path.join(save_dir, 'loss_curve.png')
    plt.savefig(save_path, dpi=300)
    print(f"曲线已保存至: {save_path}")
    
    plt.show()


if __name__ == '__main__':
    if len(sys.argv) < 2:
        print("用法: python plot_loss.py <loss_data.json文件路径>")
        print("示例: python plot_loss.py Save_All/Save_model/2024-05-04_10-00-00/loss_data.json")
        sys.exit(1)
    
    loss_file = sys.argv[1]
    if not os.path.exists(loss_file):
        print(f"文件不存在: {loss_file}")
        sys.exit(1)
    
    plot_loss(loss_file)
