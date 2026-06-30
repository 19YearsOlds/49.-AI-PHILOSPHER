def necessity(p):
    return min(1.0, p.truth + 0.2)

def possibility(p):
    return max(0.0, p.truth - 0.2)