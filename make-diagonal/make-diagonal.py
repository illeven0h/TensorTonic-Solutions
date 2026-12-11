import numpy as np

def make_diagonal(v: list) -> np.ndarray:
    """
    Returns a NumPy array with shape (N, N).
    """
    n = len(v)
    matrix = np.zeros((n,n))

    for i in range(n):
        matrix[i,i] = v[i]
    return matrix
    
result = make_diagonal([5,8,9])
print(result)