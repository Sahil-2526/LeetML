import numpy as np
import math

def cosine_similarity(A, B):
    res = []
    z = [0 for _ in range(len(A[0]))]
    for i in range(len(A)):
        row = []
        for j in range(len(B)):
            norm_a = math.dist(A[i], z)
            norm_b = math.dist(B[j], z)
            if norm_a == 0 or norm_b == 0:
                val = 0
            else:
                val = np.dot(A[i], B[j]) / (norm_a * norm_b)
            row.append(val)
        res.append(row)
    return res