import numpy as np

def matrixmul(a:list[list[int|float]],
              b:list[list[int|float]])-> list[list[int|float]]:
    
    a_copy = np.array(a)
    b_copy = np.array(b)

    if a_copy.shape[1] != b_copy.shape[0]:
        return -1 

    return a_copy@b_copy