import colorsys
import random

import pygame

# --- Setup ---
pygame.init()
info = pygame.display.Info()
w, h = info.current_w, info.current_h

# Resizable window (start large, like innerWidth/innerHeight)
screen = pygame.display.set_mode((w, h), pygame.RESIZABLE)
pygame.display.set_caption("Particles")
clock = pygame.time.Clock()

BG = (13, 13, 23)  # #0d0d17

particles = []

# A translucent surface used to fade the previous frame,
# mimicking the canvas `fillStyle = 'rgba(13,13,23,0.15)'` trick.
fade = pygame.Surface((w, h))
fade.fill(BG)
fade.set_alpha(38)  # 0.15 * 255 ≈ 38


def hsl_to_rgb(hue, sat, light):
    """hue in degrees [0-360), sat/light in [0-1]. Matches CSS hsl()."""
    r, g, b = colorsys.hls_to_rgb(hue / 360.0, light, sat)
    return int(r * 255), int(g * 255), int(b * 255)


running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
            running = False
        elif event.type == pygame.VIDEORESIZE:
            w, h = event.w, event.h
            screen = pygame.display.set_mode((w, h), pygame.RESIZABLE)
            fade = pygame.Surface((w, h))
            fade.fill(BG)
            fade.set_alpha(38)
        elif event.type == pygame.MOUSEMOTION:
            mx, my = event.pos
            for _ in range(8):
                particles.append({
                    "x": mx,
                    "y": my,
                    "vx": (random.random() - 0.5) * 4,
                    "vy": (random.random() - 0.5) * 4,
                    "life": 1.0,
                    "hue": random.random() * 360,
                })

    # Fade previous frame instead of clearing fully -> trailing effect
    screen.blit(fade, (0, 0))

    for p in particles:
        p["x"] += p["vx"]
        p["y"] += p["vy"]
        p["life"] -= 0.02
        radius = 4 * p["life"]
        if radius > 0:
            color = hsl_to_rgb(p["hue"], 1.0, 0.5)
            pygame.draw.circle(
                screen, color, (int(p["x"]), int(p["y"])), max(1, int(radius))
            )

    particles = [p for p in particles if p["life"] > 0]

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
