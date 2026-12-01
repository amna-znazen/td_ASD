import random

weights = [2, 1, 3, 2, 4]
values = [12, 10, 20, 15, 25]
capacity = 7

pheromone = [1] * len(weights)

best_solution = None
best_value = 0

for _ in range(50):

    for ant in range(10):

        solution = [0] * len(weights)
        total_weight = 0

        for i in range(len(weights)):

            probability = pheromone[i] * (values[i] / weights[i])

            if random.random() < probability / 10:

                if total_weight + weights[i] <= capacity:

                    solution[i] = 1
                    total_weight += weights[i]

        value = sum(solution[i] * values[i]
                    for i in range(len(weights)))

        if value > best_value:

            best_value = value
            best_solution = solution[:]

        for i in range(len(weights)):
            if solution[i] == 1:
                pheromone[i] += value * 0.01

    pheromone = [p * 0.9 for p in pheromone]

print("Best Solution:", best_solution)
print("Best Value:", best_value)