import numpy as np

def matrix_dot_vector(a: list[list[int | float]], b: list[int | float]) -> list[int | float] | int:
    try:
        a_arr = np.asarray(a)
        b_arr = np.asarray(b)
    except ValueError:
        # Catches jagged rows in `a` (e.g., [[1, 2], [3]])
        return -1

    if a_arr.ndim != 2 or b_arr.ndim != 1 or a_arr.shape[1] != b_arr.shape[0]:
        return -1

    return (a_arr @ b_arr).tolist()