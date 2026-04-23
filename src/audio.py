import array
import math
import pygame

SAMPLE_RATE = 22050


def _square_tone(frequency, duration_ms, volume=0.2):
    n_samples = int(SAMPLE_RATE * duration_ms / 1000)
    buf = array.array("h", [0] * n_samples)
    max_amp = int(32767 * volume)
    for i in range(n_samples):
        t = i / SAMPLE_RATE
        buf[i] = max_amp if math.sin(2 * math.pi * frequency * t) >= 0 else -max_amp
    return pygame.mixer.Sound(buffer=buf)


SFX = {}


def init():
    SFX["coin"] = _square_tone(880, 80, 0.15)
    SFX["powerup"] = _square_tone(587, 120, 0.18)
    SFX["death"] = _square_tone(150, 400, 0.25)


def play(name):
    if name in SFX:
        SFX[name].play()
