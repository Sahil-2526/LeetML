import numpy as np

def compute_cross_entropy_loss(predicted_probs: np.ndarray, true_labels: np.ndarray, epsilon=1e-15) -> float:
    pred_prob = [[max(epsilon, min(p, 1-epsilon)) for p in prob] for prob in predicted_probs]

    N = len(true_labels)
    C = len(true_labels[0])

    return (-1/N) * sum(
        sum(true_labels[n][c] * np.log(pred_prob[n][c]) for c in range(C))
        for n in range(N)
    )