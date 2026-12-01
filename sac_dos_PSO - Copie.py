import random

weights = [2, 1, 3, 2, 4]
values = [12, 10, 20, 15, 25]
capacity = 7

def fitness(solution):
    w = sum(solution[i] * weights[i] for i in range(len(solution)))
    v = sum(solution[i] * values[i] for i in range(len(solution)))

    if w > capacity:
        return 0
    return v

particles = []

for _ in range(10):
    particle = [random.randint(0, 1) for _ in range(len(weights))]
    particles.append(particle)

best_solution = max(particles, key=fitness)

for _ in range(50):
    for p in particles:

        for i in range(len(p)):
            if random.random() < 0.2:
                p[i] = 1 - p[i]

        if fitness(p) > fitness(best_solution):
            best_solution = p[:]

print("Best Solution:", best_solution)
print("Best Value:", fitness(best_solution))
