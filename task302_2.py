import numpy as np
from matplotlib import pyplot as plt
import os
import math
#误差波峰和活儿有什么关系以及规律
if __name__ == "__main__":

    baseDir = os.path.dirname(os.path.abspath(__file__))
    #fileName = baseDir + "/data302_1.txt"
    fileName = baseDir + "/data302_2.txt"

    data = np.loadtxt(fileName)
    print(f"{data.shape=}")
    
    y1 = data[:, 0]
    y2 = data[:, 1]
    realAngles = data[:, 2]
    

   
    y3=(y2-y1*math.cos(2 * math.pi/ 360 * 226))/math.sin(2 * math.pi/ 360 * 226)
    angles=np.arctan2(y1,y3)
    angle=np.degrees(angles)
    
    
    for i in range(len(angle)):
        
    
    
        angle[i]-=65.5235274
        angle[i]=angle[i] % 360

    
    y5= realAngles-angle
    for i in range(len(y5)):
        if y5[i]< -359:
            y5[i]+=360
        if y5[i]>359:
            y5[i]-=360   
          
    print("hh")


    print(angle)

    plt.plot(y5)
   
    plt.plot(np.abs(y1/30))
    
    plt.plot(np.abs(y2/30))
    plt.show()
    

