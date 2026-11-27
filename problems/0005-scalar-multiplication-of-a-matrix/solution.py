import numpy as np

def scalar_multiply(matrix: list[list[int|float]], scalar: int|float) -> list[list[int|float]]:
    
    matrix_copy = np.array(matrix)

    return matrix_copy*scalar