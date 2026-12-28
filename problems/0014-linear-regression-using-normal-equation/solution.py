import numpy as np
def linear_regression_normal_equation(X: list[list[float]], y: list[float]) -> list[float]:
    X_arr = np.asarray(X, dtype=float)
    y_arr = np.asarray(y, dtype=float)

    theta = np.linalg.inv(X_arr.T @ X_arr) @ X_arr.T @ y_arr

    return np.round(theta, 4).tolist()