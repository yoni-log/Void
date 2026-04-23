# Void — Demo Plan

## Roles

Solo presentation — I play and narrate.

## Demo Flow

1. **Title screen** — briefly explain the premise: you're a white square, the void is coming from the left, run right to survive
2. **First run** — show basic WASD movement, how the square rotates to face the direction you're moving
3. **Coin collection and obstacles** — grab some coins, dodge obstacle circles, point out the HUD updating with distance/coins/score
4. **Darkness closing in** — let the void get close, show the submersion bar filling up and the vignette effect when you're near death
5. **Power-up grab** — pick up a shield or speed boost, show how it changes gameplay
6. **Death** — get consumed, show game over screen with score breakdown and high score tracking
7. **Iteration story** — walk through how movement evolved from platformer gravity to free WASD to directional rotation, and how that opened up the whole screen as the playfield

## Best Moments

1. **Near-death escape** — submersion bar almost full, screen vignetting, barely pulling away from the darkness edge
2. **Speed power-up through a dense chunk** — grabbing speed and weaving through tightly packed circles at high velocity
3. **The darkness itself** — the organic sine-wave edge creeping across the screen looks alive and sets Void apart from a basic runner

## Backup Plan

- If the game crashes: restart with `python main.py` — takes under 2 seconds to get back to gameplay
- If it crashes again: have a second machine with the game pre-loaded ready to go
- If audio doesn't work: game is fully playable without sound, all feedback is also visual (particles, HUD, vignette)
- Last resort: have a screen recording of a good run saved as backup

## Time Target

- Gameplay demo: ~4 minutes (1-2 runs)
- Iteration story and postmortem highlights: ~3 minutes
- Q&A: ~2 minutes
