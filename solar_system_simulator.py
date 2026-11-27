"""
SOLAR SYSTEM SIMULATOR
--------------------------------
Planets orbit a sun in the middle of the screen, each leaving a trail
behind it. Click anywhere to spawn a brand new planet at that distance
from the sun.

HOW TO RUN
1. Install pygame once:      pip install pygame
2. Run this file:            python solar_system_simulator.py
3. Click anywhere in the window to add planets.

RIGHT NOW this file runs, but nothing will actually orbit yet —
that's on purpose. There are 4 TODOs below. Fill them in one at a time,
re-run after each one, and watch what changes. Don't do all 4 blind —
test as you go.
"""

import pygame
import math
import random

pygame.init()

WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Solar System Simulator")
clock = pygame.time.Clock()

CENTER_X, CENTER_Y = WIDTH // 2, HEIGHT // 2

planets = []  # every planet is just a dictionary living in this list


def create_planet(distance, speed, color, radius):
    planet = {
        "distance": distance,                      # how far from the sun
        "angle": random.uniform(0, 2 * math.pi),    # starting position around the sun
        "speed": speed,                             # how fast it orbits (radians per frame)
        "color": color,
        "radius": radius,                           # size of the planet circle
        "x": CENTER_X,
        "y": CENTER_Y,
        "trail": [],                                # stores past positions to draw a trail
    }
    planets.append(planet)


# TODO 1: create at least 3 starting planets by calling create_planet().
# Give each one a different distance, speed, color, and radius so they
# don't all overlap. Example:
# create_planet(100, 0.02, (200, 150, 255), 8)
# create_planet(180, 0.012, (120, 200, 255), 12)
# create_planet(260, 0.008, (255, 160, 100), 10)

create_planet(150, 0.02, (255, 115, 187), 4)
create_planet(135, 0.015, (200, 234, 221), 7)
create_planet(180, 0.01, (145, 125, 220), 13)
create_planet(220, 0.006, (231, 100, 167), 15)

def update_planets():
    for p in planets:
        p["angle"] = p["angle"] + p["speed"]
        ...
        # TODO 2: increase the planet's angle by its speed each frame,
        # otherwise it just sits frozen in one spot.
        # Hint: p["angle"] = p["angle"] + p["speed"]

        # TODO 3: turn the planet's angle + distance into an actual x, y
        # position on screen, orbiting around the center.
        # Hint: x = CENTER_X + math.cos(p["angle"]) * p["distance"]
        #       y = CENTER_Y + math.sin(p["angle"]) * p["distance"]
        x = CENTER_X + math.cos(p["angle"]) * p["distance"]
        y = CENTER_Y + math.sin(p["angle"]) * p["distance"]
        p["x"] = x
        p["y"] = y

        # save this position to the trail, keep only the last 30 points
        p["trail"].append((x, y))
        if len(p["trail"]) > 30:
            p["trail"].pop(0)


def draw_planets():
    # draw the sun in the middle
    pygame.draw.circle(screen, (255, 220, 80), (CENTER_X, CENTER_Y), 20)

    for p in planets:
        for point in p["trail"]:
            pygame.draw.circle(screen, p["color"], (int(point[0]), int(point[1])), 1)
        pygame.draw.circle(screen, p["color"], (int(p["x"]), int(p["y"])), p["radius"])


running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.MOUSEBUTTONDOWN:
            mouse_x, mouse_y = event.pos

            # TODO 4: calculate how far the click was from the center,
            # so the new planet spawns at that orbit distance.
            # Hint: math.hypot(mouse_x - CENTER_X, mouse_y - CENTER_Y)
            distance = math.hypot(mouse_x - CENTER_X, mouse_y - CENTER_Y)

            create_planet(
                distance,
                random.uniform(0.005, 0.03),
                (random.randint(100, 255), random.randint(100, 255), random.randint(100, 255)),
                random.randint(4, 12),
            )

    screen.fill((5, 5, 15))

    update_planets()
    draw_planets()
    pygame.display.flip()
    clock.tick(60)

pygame.quit()

"""
STRETCH GOALS (only after all 4 TODOs work):
- Make outer planets move slower and inner planets move faster (more realistic)
- Add a moon that orbits one of the planets (an orbit around an orbit!)
- Make trails fade out instead of cutting off sharply
- Show the planet count on screen using pygame's font/text rendering
"""
