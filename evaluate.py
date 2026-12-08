"""Compare synthetic alert rankings at fixed investigation budgets."""
import math
import random

def simulate(count, seed):
    rng = random.Random(seed)
    rows = []
    for _ in range(count):
        velocity, novelty = rng.random(), rng.random()
        probability = 1 / (1 + math.exp(6 - 4 * velocity - 3 * novelty))
        rows.append((velocity, novelty, int(rng.random() < probability)))
    return rows

def report(rows, score, fraction):
    ranked = sorted(rows, key=score, reverse=True)
    reviewed = ranked[:int(len(rows) * fraction)]
    hits = sum(row[2] for row in reviewed)
    positives = sum(row[2] for row in rows)
    return len(reviewed), hits, len(reviewed) - hits, positives - hits

if __name__ == "__main__":
    cases = simulate(2000, 42)
    print("score,budget,reviewed,detected,false_alerts,missed")
    for name, score in [("velocity", lambda r: r[0]),
                        ("combined", lambda r: r[0] + r[1])]:
        for budget in (.05, .10, .20):
            print(name, budget, *report(cases, score, budget), sep=",")
