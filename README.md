# Asteroids

A classic Asteroids arcade game clone built with Python and Pygame.

## Features

### Core Gameplay
- **Scoring System**: Earn points by destroying asteroids
  - Small asteroids: 100 points
  - Medium asteroids: 50 points
  - Large asteroids: 20 points

- **Multiple Lives & Respawning**: Start with 3 lives. When hit, you respawn at the center of the screen with a brief invincibility period.

- **Screen Wrapping**: All objects (player, asteroids, shots) wrap around the screen edges instead of disappearing.

### Player Movement
- **Acceleration-based Movement**: The ship has momentum and gradually accelerates/decelerates with friction.
- **Triangular Hitbox**: The player ship uses accurate triangle collision detection instead of a circular hitbox.

### Visual Effects
- **Explosion Effects**: Asteroids explode into particles when destroyed.
- **Lumpy Asteroids**: Asteroids have irregular, rocky shapes instead of perfect circles.
- **Starfield Background**: Procedurally generated nebula background with twinkling stars.
- **Thruster Flames**: Visual engine flames when accelerating.

### Weapons
Switch between 4 different weapon types:
1. **Standard** (Key: 1) - Basic single shot
2. **Spread** (Key: 2) - Fires 3 shots in a spread pattern
3. **Laser** (Key: 3) - Fast, thin laser beams
4. **Plasma** (Key: 4) - Slow, powerful plasma balls

### Power-ups
Power-ups randomly spawn when asteroids are destroyed:
- **Shield** (Blue): Protects from one hit
- **Speed Boost** (Yellow): Increases movement speed

### Bombs
- Press **B** to drop a bomb
- Bombs explode after a short fuse, destroying all asteroids in the blast radius
- Start with 3 bombs

## Controls

| Key | Action |
|-----|--------|
| W | Accelerate forward |
| S | Accelerate backward (slower) |
| A | Rotate left |
| D | Rotate right |
| SPACE | Shoot |
| 1-4 | Switch weapon type |
| B | Drop bomb |
| R | Restart (game over screen) |
| ESC | Quit (game over screen) |

## Installation

1. Make sure you have Python 3.12+ installed
2. Install dependencies:
   ```bash
   uv sync
   ```

3. Run the game:
   ```bash
   uv run python main.py
   ```

## Requirements

- Python 3.12+
- Pygame 2.6+

## Project Structure

```
asteroids/
├── main.py          # Main game loop and initialization
├── player.py        # Player ship with movement, weapons, and power-ups
├── asteroid.py      # Lumpy asteroid with splitting behavior
├── asteroidfield.py # Spawns asteroids from screen edges
├── shot.py          # Different projectile types
├── weapons.py       # Weapon type definitions and shot creation
├── bomb.py          # Droppable bomb with explosion
├── explosion.py     # Particle-based explosion effects
├── powerup.py       # Shield and speed power-ups
├── background.py    # Starfield and nebula background
├── ui.py            # Score, lives, and HUD display
├── circleshape.py   # Base class for game objects
├── constants.py     # Game configuration values
└── logger.py        # Event logging utilities
```
