def utility(outcomes):
    return sum(o["benefit"] - o["harm"] for o in outcomes)