import numpy as np

def transform_matrix(A: list[list[int|float]], T: list[list[int|float]], S: list[list[int|float]]) -> list[list[int|float]]:

    A_copy = np.array(A)
    T_copy = np.array(T)
    S_copy = np.array(S)

    det_T = np.linalg.det(T_copy)
    det_S = np.linalg.det(S_copy)

    if det_S == 0 or det_T == 0 :
        return -1
    
    T_inverted = np.linalg.inv(T)

    transformed_matrix = T_inverted@A@S

    return transformed_matrix