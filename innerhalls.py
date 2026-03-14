import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# 读取数据
file_path = 'data401.txt'
df = pd.read_csv(file_path, sep='\t')
df = df.iloc[:, 1:]  # 删除index列

# 选择innerHalls列（0到7）
inner_cols = [col for col in df.columns if 'innerHalls' in col]
inner_cols = sorted(inner_cols)  # 确保顺序正确

# 创建图形
plt.figure(figsize=(18, 8))

# 为每个innerHalls列绘制折线图
colors = plt.cm.tab10(np.linspace(0, 1, len(inner_cols)))  # 使用不同颜色

for i, col in enumerate(inner_cols):
    plt.plot(df.index, df[col],
             label=col,
             linewidth=1.2,
             color=colors[i],
             alpha=0.8)

plt.title('Inner Halls 0-7 变化趋势', fontsize=16)
plt.xlabel('数据点索引')
plt.ylabel('测量值')
plt.legend(loc='upper right', ncol=2, fontsize=10)
plt.grid(True, alpha=0.3)

# 添加统计信息
stats_text = "各列统计:\n"
for col in inner_cols:
    stats_text += f"{col}: max={df[col].max():.0f}, min={df[col].min():.0f}\n"

plt.text(0.02, 0.98, stats_text, transform=plt.gca().transAxes,
         fontsize=9, verticalalignment='top',
         bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.5))

plt.tight_layout()
plt.savefig('innerHalls_0-7.png', dpi=300, bbox_inches='tight')
plt.show()

print("innerHalls折线图已生成！")
for col in inner_cols:
    print(f"{col}: 最大值={df[col].max():.0f}, 最小值={df[col].min():.0f}")