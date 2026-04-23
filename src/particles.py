import math
import random
import pygame


def spawn_burst(particles, x, y, count, color, speed_range=(80, 200)):
    for _ in range(count):
        angle = random.uniform(0, 6.283)
        spd = random.uniform(speed_range[0], speed_range[1])
        particles.append({
            "x": x, "y": y,
            "vx": math.cos(angle) * spd,
            "vy": math.sin(angle) * spd,
            "life": 0.0,
            "max_life": random.uniform(0.25, 0.45),
            "color": color,
            "size": random.randint(3, 5),
        })


def update_particles(particles, dt):
    alive = []
    for p in particles:
        p["life"] += dt
        if p["life"] < p["max_life"]:
            p["x"] += p["vx"] * dt
            p["y"] += p["vy"] * dt
            p["vy"] += 400 * dt  # gravity on particles
            alive.append(p)
    particles.clear()
    particles.extend(alive)


def draw_particles(surface, particles, camera_x):
    for p in particles:
        frac = 1.0 - p["life"] / p["max_life"]
        alpha = int(255 * frac)
        sx = p["x"] - camera_x
        sy = p["y"]
        sz = max(1, int(p["size"] * frac))
        if 0 <= sx <= surface.get_width() and 0 <= sy <= surface.get_height():
            ps = pygame.Surface((sz, sz), pygame.SRCALPHA)
            c = p["color"]
            ps.fill((c[0], c[1], c[2], alpha))
            surface.blit(ps, (sx, sy))
