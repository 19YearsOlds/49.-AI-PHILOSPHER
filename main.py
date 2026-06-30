from logic.propositional import Proposition
from reasoning.argument import Argument
from reasoning.inference import infer_strength
from meta.self_reflection import critique
from explainability.reasoning_trace import trace

p1 = Proposition("Suffering is bad", 0.9)
p2 = Proposition("Actions reducing suffering are good", 0.8)
c = Proposition("Helping others is morally good", 0.7)

argument = Argument([p1, p2], c)

strength = infer_strength(argument.premises)

print("Argument strength:", strength)
print("Needs critique?", critique(stregth))
print("Reasoning trace:", trace(argument))