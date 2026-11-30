import numpy as np

def feature_scaling(data: np.ndarray) -> (np.ndarray, np.ndarray):
    # Your code here

    mu = np.mean(data, axis=0)
    sigma = np.std(data, axis=0)

    standardized_data = (data-mu)/sigma
    normalized_data = (data-np.min(data, axis=0))/(np.max(data, axis=0)-np.min(data, axis=0))

    return standardized_data, normalized_data