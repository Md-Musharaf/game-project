# Space Invader Game

A simple Space Invader game built using Python and Pygame.

## Features

- Player movement
- Multiple enemies
- Bullet shooting
- Collision detection
- Score tracking
- Game over screen
- Background image

---

## Project Structure

```text
project/
│
├── img/
│   ├── Background.jpg
│   ├── player.png
│   ├── enemy.png
│   ├── bullet.png
│   └── ufo.png
│
├── src/
│   └── game.py
│
├── requirements.txt
│
└── README.md
```

---

## Install Dependencies

Install all required packages using:

```bash
pip install -r requirements.txt
```

---

## Run the Game

Go to 'src' folder and run the file

```bash
python main.py
```

---

## Controls

| Key | Action |
|-----|--------|
| Left Arrow | Move Left |
| Right Arrow | Move Right |
| Spacebar | Shoot Bullet |

---

## Game Rules

- Shoot enemies to increase score.
- Enemies move downward after touching screen edges.
- Game ends when enemies reach the player level.

---

## Concepts Practiced

- Pygame basics
- Game loop
- Event handling
- Collision detection
- Rendering images
- Keyboard controls
- FPS control
- Functions and lists
