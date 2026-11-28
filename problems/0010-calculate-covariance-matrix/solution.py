import numpy as np

def calculate_covariance_matrix(vectors: list[list[float]]) -> list[list[float]]:
    
    vectors_copy = np.array(vectors)

    return np.cov(vectors_copy)