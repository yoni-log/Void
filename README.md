# Void

**Members:** Ioanni Giannopoulos
**Repo:** [https://github.com/yoni-log/Void](https://github.com/yoni-log/Void)
**Build target:** Python 3.12.6 | macOS, Windows
**Tested on:** macOS (Sequoia), Windows 10/11

## Description

Void is a minimalist endless runner where you control a small white square fleeing from an ever-advancing darkness — the Void. Collect coins and grab power-ups to outpace the Void as it creeps across the screen. The Void moves faster the faster you move, so there's no true escape — your only goal is to survive as long as possible.

## Setup

```bash
# 1. Make sure you have Python 3.12+
python3 --version

# 2. Create and activate a virtual environment
python3 -m venv venv
source venv/bin/activate        # macOS/Linux
# venv\Scripts\activate         # Windows

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run the game
python main.py
```

## Controls

| Input | Action |
|-------|--------|
| W / Up Arrow | Move up |
| A / Left Arrow | Move left |
| S / Down Arrow | Move down |
| D / Right Arrow | Move right |
| Esc | Quit to title screen |
| Enter (game over) | Retry |

The player square rotates to face the direction of movement. Diagonal input (e.g. W+D) moves at ~45 degrees.

## Known Issues

- Coins can occasionally overlap with or clip through obstacle circles
- Circle collision push-out can feel imprecise in tight obstacle clusters — more refined custom physics would improve this
- Player rotation could be enhanced with proper spin mechanics on obstacle contact (not yet implemented)
- High score is saved to `~/.void_score` — if permissions prevent writing, score won't persist

## Credits

All visuals are drawn with `pygame.draw` primitives — no external art assets, sprites, or fonts.
All sound effects are synthesized square-wave tones generated at runtime — no external audio files.
Built with [pygame-ce](https://pyga.me/) (pygame Community Edition).

No external assets were used. All code is original.

## Contributions

| Member | Work |
|--------|------|
| Ioanni Giannopoulos | Sole developer — game design, all code (player, world, darkness, scenes, HUD, audio, particles), chunk design, playtesting, tuning, documentation |
