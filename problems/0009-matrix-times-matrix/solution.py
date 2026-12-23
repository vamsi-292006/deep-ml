import numpy as np
def matrixmul(a:list[list[int|float]],
              b:list[list[int|float]])-> list[list[int|float]]:
    if np.shape(a)[1]==np.shape(b)[0]: 
        c=np.zeros((np.shape(a)[0],np.shape(b)[1]))
        for i in range(np.shape(a)[0]):
            for j in range(np.shape(b)[0]):
                c[i][j]=np.dot(a[i],np.transpose(b)[j])
        return c
    else:
        return -1