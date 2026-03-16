
import pandas as pd
def find_peaks_in_segments(data, segment_size):
    peaks = []
    n = len(data)
    for start in range(0, n, segment_size):
        end = min(start + segment_size, n)
        for i in range(start + 1, end - 1):
            if data[i] > data[i-1] and data[i] > data[i+1]:
                peaks.append(i)
    return peaks
file_path = 'data401.txt'
df = pd.read_csv(file_path, sep='\t')
df = df.iloc[:, 1:]  # 删除index列

peaks = find_peaks_in_segments(df['outerAngles'], 10)
print ("kk")




