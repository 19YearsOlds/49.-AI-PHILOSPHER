def consistency(beliefs):
    return 1 - abs(len(set(b.proposition.text for b in beliefs)) - len(beliefs)) * 0.1