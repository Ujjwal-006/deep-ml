import numpy as np

def svd_2x2_singular_values(A: np.ndarray) -> tuple:
    """
    Compute SVD of a 2x2 matrix using one Jacobi rotation.
    
    Args:
        A: A 2x2 numpy array
    
    Returns:
        Tuple (U, S, Vt) where A ≈ U @ diag(S) @ Vt
        - U: 2x2 orthogonal matrix
        - S: length-2 array of singular values
        - Vt: 2x2 orthogonal matrix (transpose of V)
    """
    # Your code here

    A = np.asarray(A, dtype=float)
    
    B = A.T @ A
    a, b, d = B[0, 0], B[0, 1], B[1, 1]
    
    if np.isclose(b, 0.0):
        c, s = 1.0, 0.0
    else:
        theta = 0.5 * np.arctan2(2 * b, a - d)
        c, s = np.cos(theta), np.sin(theta)
    
    V = np.array([[c, -s],
                  [s,  c]])
    
    AV = A @ V
    
    S = np.linalg.norm(AV, axis=0)
    
    U = AV / S
    
    if S[1] > S[0]:
        S = S[[1, 0]]
        U = U[:, [1, 0]]
        V = V[:, [1, 0]]
    
    return U, S, V.T
    
    pass