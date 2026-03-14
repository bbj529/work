import pandas as pd
import matplotlib.pyplot as plt
import numpy as np


file_path = 'data401.txt'
df = pd.read_csv(file_path, sep='\t')
df = df.iloc[:, 1:]  # 删除index列


scale_factor = 2**32
df['innerAngles_deg'] = (df['innerAngles'] / scale_factor) * 360
df['outerAngles_deg'] = (df['outerAngles'] / scale_factor) * 360

#============ 计算内外角转速比 ============
#计算相邻点的角度变化（考虑跨零点情况）
def angle_difference(angle1, angle2):
    """计算两个角度之间的最小差值（处理跨零点）"""
    diff = angle2 - angle1
    if diff > 180:
        diff =360-diff
    elif diff < -180:
        diff += 360
    return diff



speed_ratios = []
for i in range(1,len(df)):
    inner_diff = angle_difference(df['innerAngles_deg'].iloc[i-1], df['innerAngles_deg'].iloc[i])
    outer_diff = angle_difference(df['outerAngles_deg'].iloc[i-1], df['outerAngles_deg'].iloc[i])

    if  outer_diff!=0 and outer_diff!=0: 

        speed_ratio =outer_diff /inner_diff
        
        speed_ratios.append(speed_ratio)
    else:
        speed_ratios.append(np.nan)




avg_speed_ratio = sum(speed_ratios)/len(speed_ratios)

print(avg_speed_ratio)

plt.plot(speed_ratios)
plt.show()




