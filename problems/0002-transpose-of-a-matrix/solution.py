import numpy as np

def transpose_matrix(a: list[list[int | float]]) -> list[list[int | float]]:
    arr = np.array(a)          # `a` is already a nested 2D list: [[1, 2, 3], [4, 5, 6]]
    return arr.T.tolist()      # .tolist() converts the NumPy array back to nested Python lists