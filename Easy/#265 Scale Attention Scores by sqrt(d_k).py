import numpy as np

def scaled_attention_weights(Q: np.ndarray, K: np.ndarray) -> list:
    dk = len(Q[0])
    res = []

    for i in range(len(Q)):
        row = []
        for j in range(len(K)):
            val = 0
            for k in range(dk):
                val += Q[i][k] * K[j][k]
            row.append(val)
        res.append(row)

    res = np.array(res) / np.sqrt(dk)

    for i in range(len(res)):
        mx = max(res[i])
        den = 0

        for j in range(len(res[0])):
            res[i][j] = np.exp(res[i][j] - mx)
            den += res[i][j]

        for j in range(len(res[0])):
            res[i][j] = round(res[i][j] / den, 4)

    return res.tolist()