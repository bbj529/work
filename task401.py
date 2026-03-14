import numpy as np
from matplotlib import pyplot as plt
import pandas as pd
import os
from scipy.signal import find_peaks 
from scipy.sparse import csr_matrix

def load_structured_data(filename, sep="\t", dtype=np.int64):
    df = pd.read_csv(filename, sep=sep, dtype=dtype)
    columns = df.columns

    # 按前缀分组
    groups = {}
    for col in columns:
        if "_" in col and col.rsplit("_", 1)[-1].isdigit():
            prefix = col.rsplit("_", 1)[0]
        else:
            prefix = col
        groups.setdefault(prefix, []).append(col)

    return {
        name: (
            df[cols].to_numpy(dtype=dtype)
            if len(cols) > 1
            else df[cols[0]].to_numpy(dtype=dtype)
        )
        for name, cols in groups.items()
    }



if __name__ == "__main__":
    baseDir = os.path.dirname(os.path.abspath(__file__))
    fileName = baseDir + "/data401.txt"

    dataLoaded = load_structured_data(fileName)
    dataKeys = dataLoaded.keys()
    print(f"{dataKeys=}")

    withMiddles = False
    if "outerHalls" in dataKeys:
        outerHalls = dataLoaded["outerHalls"]
        print(f"{outerHalls.shape=}")
    if "outerAngles" in dataKeys:
    
        outerAngles = dataLoaded["outerAngles"]
        print(f"{outerAngles.shape=}")



       
        
    if outerAngles[-1] == -1 and np.all(outerHalls[-1] > 20000):
        print(f"Middles founded.")
        withMiddles = True
        outerHalls -= outerHalls[-1]
        outerHalls = outerHalls[:-1]
        outerAngles = outerAngles[:-1]
    if "innerHalls" in dataKeys:
        innerHalls = dataLoaded["innerHalls"]
        if withMiddles:
            innerHalls -= innerHalls[-1]
            innerHalls = innerHalls[:-1]
        print(f"{innerHalls.shape=}")
    if "innerAngles" in dataKeys:
        innerAngles = dataLoaded["innerAngles"]
        if withMiddles:
            innerAngles = innerAngles[:-1]
        print(f"{innerAngles.shape=}")
    if "referenceAngles" in dataKeys:
        referenceAngles = dataLoaded["referenceAngles"]
        if withMiddles:
            referenceAngles -= referenceAngles[:-1]
        print(f"{referenceAngles.shape=}")



    if "innerAngles" and "outerAngles" in dataKeys:
       
        speed_ratios= []
       
        
        inner =innerAngles/2**32 *360
        outer=outerAngles/2**32 *360
      
        inner_add= np.unwrap(inner,period=360)
        outer_add=np.unwrap(outer,period=360)
        
        for i in range(100,len(inner_add)):
            if inner_add[i] !=0:
               speed_ratio=outer_add[i]/inner_add[i]
               speed_ratios .append(speed_ratio)
        if speed_ratios:
            avg_speed_ratio=np.mean(speed_ratios)
            print(avg_speed_ratio)
    
     


    plt.plot(speed_ratios)
    plt.show()
    
"""
def find_peaks_in_segments(data, segment_size):
    peaks = []
    
    n = len(data)
    for start in range(0, n, segment_size):
        end = min(start + segment_size, n)
        for i in range(start + 1, end - 1):
            if data[i] > data[i-1] and data[i] > data[i+1]:
                peaks.append(i)
    return peaks
"""
    

       
"""
file_path = 'data401.txt'
df = pd.read_csv(file_path, sep='\t')
df = df.iloc[:, 1:]  # 删除index列
peaks = find_peaks_in_segments(df['outerAngles'], 10)
poles=outer_add/360
poles_num=len(peaks)/poles
print( len(poles_num))
    """
  
  


  
  








