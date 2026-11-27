import numpy as np

def reshape_matrix(a: list[list[int|float]], new_shape: tuple[int, int]) -> list[list[int|float]]:
    #Write your code here and return a python list after reshaping by using numpy's tolist() method
    
    a_copy = np.array(a)
    #new_shape_copy = np.array(new_shape)

    if a_copy.shape[0]*a_copy.shape[1] != new_shape[0]*new_shape[1]:
        return []
    
    reshaped_matrix = np.resize(a_copy, new_shape)

    return reshaped_matrix.tolist()