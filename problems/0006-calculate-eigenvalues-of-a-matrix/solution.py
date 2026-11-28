import numpy as np

def calculate_eigenvalues(matrix: list[list[float|int]]) -> list[float]:
    
    matrix_copy = np.array(matrix)

    delta = matrix_copy.trace()**2-4*np.linalg.det(matrix_copy)

    if delta > 0:
        x2 = (np.trace(matrix_copy)-np.sqrt(delta))/2
        x1 = (np.trace(matrix_copy)+np.sqrt(delta))/2
        return [x1, x2]
    elif delta == 0:
        x = np.trace(matrix_copy)/2
        return [x, x]
    else:
        return []