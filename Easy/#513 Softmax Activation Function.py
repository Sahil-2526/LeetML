import math

def softmax(scores: list[float]) -> list[float]:
    mx = max(scores)
    den = sum(math.exp(i-mx) for i in scores)
    return [math.exp(i-mx)/den for i in scores]