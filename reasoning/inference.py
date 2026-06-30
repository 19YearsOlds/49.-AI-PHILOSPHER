def infer_strength(premises):
    return sum(p.truth for p in premises) / len(premises)