import numpy as np
def calculate_eigenvalues(matrix: list[list[float|int]]) -> list[float]:
    array = np.asarray(matrix, dtype=float)
    eigenvalues = np.linalg.eigvals(array)
    return sorted(eigenvalues.tolist(), key=lambda x: (x.real ,x.imag), reverse=True)

