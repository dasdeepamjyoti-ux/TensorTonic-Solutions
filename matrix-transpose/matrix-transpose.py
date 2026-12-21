import numpy as np

def matrix_transpose(A: list) -> np.ndarray:
    """
    Returns the transposed matrix as a NumPy array.
    """
    m,n=len(A),len(A[0])
    A_T=np.zeros((n,m))
    for i in range(n):
        for j in range(m):
            A_T[i,j]=A[j][i]
    return A_T
    pass
