import numpy as np

def calculate_matrix_mean(matrix: list[list[float]], mode: str) -> list[float]:

    means = None
    matrix_copy = np.array(matrix)

    if mode == "row":
        means = np.mean(matrix_copy, axis=1)
    elif mode == "column":
        means = np.mean(matrix_copy, axis=0)

    return means