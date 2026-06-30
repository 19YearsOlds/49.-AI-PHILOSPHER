def normalize(x, eps=1e-9):
    return x / (abs(x) + eps)