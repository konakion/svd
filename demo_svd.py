import numpy as np

A = np.array([[4, -1], [5, 4]])
U, s, Vt = np.linalg.svd(A, full_matrices=False)
A_reconstructed = U @ np.diag(s) @ Vt
print(U, s, Vt, A_reconstructed, sep="\n")
