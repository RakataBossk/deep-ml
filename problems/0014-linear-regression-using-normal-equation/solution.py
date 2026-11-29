import numpy as np

def linear_regression_normal_equation(X: list[list[float]], y: list[float]) -> list[float]:
    # Your code here, make sure to round

    X_copy = np.array(X)
    y_copy = np.array(y)

    theta = np.linalg.inv(np.transpose(X_copy)@X_copy)@np.transpose(X_copy)@y_copy

    return np.round(theta, 4)