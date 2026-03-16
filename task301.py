import numpy as np
from matplotlib import pyplot as plt
import os
import math





if __name__ == "__main__":

    baseDir = os.path.dirname(os.path.abspath(__file__))
    fileName = baseDir + "/data301.txt"

    data = np.loadtxt(fileName)
    print(f"{data.shape=}")

    y1 = data[0:, 0]
    y2 = data[0:, 1]
    realAngles = data[:, 2]
    angles=np.arctan2(y1,y2)


    
    angle=np.degrees(angles)
    


    print(angle)

    print("jj")

    plt.plot(angle)
    plt.show()
    
    plt.plot(realAngles)
    plt.show()
   
   


