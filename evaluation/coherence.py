def coherence(beliefs):
    return sum(b.confidence for b in beliefs) / len(beliefs)