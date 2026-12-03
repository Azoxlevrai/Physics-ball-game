# Ball Game

A ball physics simulation built with **pygame**. Balls bounce under gravity inside rotating, shrinking circles that each have a gap — when a ball escapes through a gap, new balls spawn and the chaos grows. Every aspect of the simulation (colors, physics, sound, visuals) is configurable from constants at the top of `main.py`.

## Demo

*(add a screenshot or GIF of the simulation here)*

## Features

- **Gravity physics** — balls accelerate downward, bounce off circle walls with a speed multiplier, and are capped at a maximum speed.
- **Rotating, shrinking circles** — each circle has a rotating gap; circles shrink over time until they vanish.
- **Ball spawning** — when a ball escapes the screen, new balls can spawn in its place (optionally inheriting the parent's color).
- **Ball-to-ball collisions** — optional elastic collision handling between balls.
- **Colors** — random colors, a fixed color palette with per-color live counters, or a gradient effect on each ball.
- **Circle visuals** — gradient along the circle, outline, configurable color and line thickness.
- **Particle explosions** — particle bursts when a circle is deleted.
- **Trail effect** — optional fading trail behind each ball.
- **Sound** — bounce sounds via `bop.wav`, an explosion sound via `BOOM.wav`, or MIDI playback of `bounce.mid` through `pretty_midi`.
- **On-screen stats** — live counters for balls, escaped balls, circles, and deleted circles (all toggleable).

## Requirements

- Python 3.8+ (developed on Python 3.10)
- [pygame](https://pypi.org/project/pygame/)
- [pretty_midi](https://pypi.org/project/pretty-midi/)

> Note: MIDI playback (`bounce.mid`) requires a working MIDI output device on your system. By default the simulation uses `bop.wav` instead, so no MIDI setup is needed.

## Installation

Clone the repository:

```bash
git clone https://github.com/<your-username>/Ball_Game.git
cd Ball_Game
```

Install dependencies — either with the bundled installer:

```bash
python install_dependencies.py
```

or manually:

```bash
pip install pygame pretty_midi
```

## Usage

```bash
python main.py
```

The window opens at 720x1280 (9:16 portrait). Close the window (or press the window's X button) to quit.

## Configuration

All settings live at the top of `main.py` under `==== INITIAL CONFIGURABLE VARIABLES ====`. Key options:

| Setting | Default | Description |
|---|---|---|
| `WIDTH`, `HEIGHT` | `720, 1280` | Window size (9:16) |
| `ball_radius` | `8` | Radius of each ball |
| `gravity` | `0.3` | Downward acceleration per frame |
| `bounce_speed_multiplier` | `1.03` | Speed gained on each bounce |
| `max_speed` | `15` | Speed cap per ball |
| `spawn_ball_when_exit` | `True` | Spawn new balls when one escapes |
| `amount_of_new_ball` | `2` | Balls spawned per escape |
| `ball_collision` | `False` | Enable ball-to-ball collisions |
| `color_list` | Red/Blue/Green | Fixed ball palette with live counters |
| `gradiant_on` | `False` | Gradient shading on balls |
| `drag_effect_on` | `False` | Fading trail behind balls |
| `circle_gradient_on` | `True` | Gradient along circle walls |
| `initial_circle_radius` | `250` | Starting circle radius |
| `initial_gap_size_deg` | `40` | Gap size in degrees |
| `initial_rotation_speed` | `0.8` | Gap rotation speed |
| `initial_circle_closing_multiplier` | `1.00` | How fast circles shrink (>1 = shrink) |
| `spawning_circles` | `False` | Continuously spawn new circles |
| `sound_on` | `True` | Enable sound effects |
| `use_bounce_wav` | `True` | Use `bop.wav` (`False` = MIDI playback) |
| `show_ball_amount` / other `show_*` flags | `False` | Toggle on-screen counters |

## Project Structure

```
Ball_Game/
├── main.py                   # Simulation entry point and all configuration
├── install_dependencies.py   # Installs pygame and pretty_midi
├── BOOM.wav                  # Explosion sound (circle deletion)
├── bop.wav                   # Bounce sound
├── bounce.mid                # Alternative MIDI bounce sound
└── readme.md
```

## Contact

For any questions, bugs, or issues related to this project, contact me at
azoxlevrai@gmail.com.
