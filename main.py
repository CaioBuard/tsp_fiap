import random
import math
import numpy as np
import pygame
import sys
from typing import List


pygame.init()
WIDTH, HEIGHT = 1000, 700
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("TSP - Genetic Algorithm")

clock = pygame.time.Clock()
FONT = pygame.font.SysFont("Arial", 18)


cities_locations = [(random.randint(0, 100), random.randint(0, 100)) for _ in range(10)]
# print(cities_locations)


def draw_cities(cities):
    for i, (x, y) in enumerate(cities):
        pygame.draw.circle(screen, (255, 255, 255), (int(x), int(y)), 6)
        label = FONT.render(str(i), True, (0, 255, 0))
        screen.blit(label, (x + 8, y + 8))

def draw_path(individual, cities, color=(0, 255, 255)):
    for i in range(len(individual)):
        city_from = cities[individual[i]]
        city_to = cities[individual[(i + 1) % len(individual)]]

        pygame.draw.line(
            screen,
            color,
            city_from,
            city_to,
            2
        )

def draw_text(text, x, y):
    label = FONT.render(text, True, (255, 255, 255))
    screen.blit(label, (x, y))

def generate_random_population(cities_location: List[tuple[float, float]], population_size: int) -> List[List[tuple[float, float]]]:
    """
    Generate a random population of routes for a given set of cities.

    Parameters:
    - cities_location (List[Tuple[float, float]]): A list of tuples representing the locations of cities,
      where each tuple contains the latitude and longitude.
    - population_size (int): The size of the population, i.e., the number of routes to generate.

    Returns:
    List[List[Tuple[float, float]]]: A list of routes, where each route is represented as a list of city locations.
    """
    return [random.sample(cities_location, len(cities_location)) for _ in range(population_size)]


def calculate_distance(point1: tuple[float, float], point2: tuple[float, float]) -> float:
    """
    Calculate the Euclidean distance between two points.

    Parameters:
    - point1 (Tuple[float, float]): The coordinates of the first point.
    - point2 (Tuple[float, float]): The coordinates of the second point.

    Returns:
    float: The Euclidean distance between the two points.
    """
    return math.sqrt((point1[0] - point2[0]) ** 2 + (point1[1] - point2[1]) ** 2)


# def calculate_fitness(path: List[tuple[float, float]]) -> float:
#     """
#     Calculate the fitness of a given path based on the total Euclidean distance.

#     Parameters:
#     - path (List[Tuple[float, float]]): A list of tuples representing the path,
#     where each tuple contains the coordinates of a point.

#     Returns:
#     float: The total Euclidean distance of the path.
#     """
#     distance = 0
#     consumption = 0
#     n = len(path)
#     for i in range(n):
#         distance += calculate_distance(path[i], path[(i + 1) % n])

#     return distance


def calculate_fitness_fuel(path: List[tuple[float, float]]) -> float:
    """
    Calculate the fitness of a given path based on the total Euclidean distance.

    Parameters:
    - path (List[Tuple[float, float]]): A list of tuples representing the path,
    where each tuple contains the coordinates of a point.

    Returns:
    float: The total Euclidean distance of the path.
    """
    distance = 0
    consumption = 0
    n = len(path)
    for i in range(n):
        distance += calculate_distance(path[i], path[(i + 1) % n])

    consumption = distance/calculate_fuel(distance, 2)

    return consumption


def calculate_fuel(distance, fuel_by_distance):
    consume = distance/fuel_by_distance
    return consume


population = generate_random_population(cities_location=cities_locations, population_size=10)

population_fitness = [calculate_fitness_fuel(individual) for individual in population]
# print(population_fitness)

probability = 1 / np.array(population_fitness)
# print(f"Probabilidade de cada indivíduo da população: {probability}")

parent1, parent2 = random.choices(population, weights=probability, k=2)
print(str(parent1) + " - " + str(parent2))

# TODO
# simular seleção natual
# Criar uma restrição básica
# Alterar função de cálculo de distância para utilizar uma matriz adjacente


generation = 0
running = True

while running:
    clock.tick(60)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Evolução do algoritmo
    population = generate_random_population(cities_locations, 10)
    population_fitness = [calculate_fitness_fuel(ind) for ind in population]

    best_index = np.argmin(population_fitness)
    best_individual = population[best_index]
    best_fitness = population_fitness[best_index]

    # Render
    screen.fill((0, 0, 0))

    draw_path(best_individual, cities_locations)
    draw_cities(cities_locations)

    draw_text(f"Generation: {generation}", 20, 20)
    draw_text(f"Best Fitness: {round(best_fitness, 2)}", 20, 50)

    pygame.display.flip()

    generation += 1

pygame.quit()
sys.exit()
