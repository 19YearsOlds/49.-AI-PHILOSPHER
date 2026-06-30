def virtue_score(action, virtues):
    return sum(virtues.get(v, 0) for v in action.get("traits", []))