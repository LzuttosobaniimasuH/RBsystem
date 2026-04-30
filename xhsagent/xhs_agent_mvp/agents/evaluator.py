import random

class EvaluatorAgent:
    def score(self, text):
        return {
            "hook": random.random(),
            "emotion": random.random(),
            "conversion": random.random()
        }

    def select(self, variants):
        best = None
        best_score = 0

        for v in variants:
            s = self.score(v)
            total = sum(s.values())

            if total > best_score:
                best = v
                best_score = total

        return best