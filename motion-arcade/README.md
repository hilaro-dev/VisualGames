# MotionArcade

A modular Python game arcade where classic mobile-style games are played completely hands-free using webcam tracking powered by MediaPipe Hand and Pose Landmarks.

## Key Features

- **Central Launcher UI**: Browse and select games from an auto-discovered grid with light/dark theme toggle.
- **Mandatory "How to Play" Calibration/Tutorial**: Before every game starts, a live camera overlay displays the required gestures or body poses and verifies calibration (`LAUNCHER -> TUTORIAL -> PLAYING -> GAME_OVER`).
- **Strictly Isolated Games**: Every game resides in `games/<game_name>/` with its own `manifest.json`, `game.py`, and `assets/`.
- **Reference Library**: Drop gameplay videos and gesture references inside `references/<game_name>/` to guide building or refining one game at a time.

## Directory Structure

```text
motion-arcade/
├── AGENTS.md
├── README.md
├── requirements.txt
├── main.py                      # Entry point: initializes launcher & game loop
├── config/
│   ├── settings.py              # Camera index, resolution, FPS cap, theme tokens
│   └── calibration.json         # Saved user thresholds (neutral posture, reach)
├── core/
│   ├── __init__.py
│   ├── base_game.py             # Abstract BaseGame class
│   ├── state_manager.py         # Transitions: LAUNCHER -> TUTORIAL -> PLAYING -> GAME_OVER
│   ├── game_registry.py         # Auto-discovers games inside games/
│   └── input_events.py          # Standardized gesture/action dataclasses
├── vision/
│   ├── __init__.py
│   ├── camera_stream.py         # Non-blocking threaded webcam capture (OpenCV)
│   ├── hand_tracker.py          # MediaPipe Hands wrapper
│   ├── pose_tracker.py          # MediaPipe Pose wrapper
│   └── visualizer.py            # Clean skeleton/hand overlay renderer
├── ui/
│   ├── __init__.py
│   ├── theme.py                 # Light/dark palettes and typography tokens
│   ├── components.py            # Buttons, nav bars, game cards, gesture indicators
│   ├── launcher_view.py         # Main hub with navigation, theme toggle, game grid
│   └── tutorial_view.py         # Pre-game gesture/pose overlay & live camera check
├── games/
│   ├── __init__.py
│   ├── _template/               # Copy this folder when creating a new game
│   └── <game_name>/             # 11 isolated placeholder games
└── references/
    ├── README.md                # Naming rules for dropped reference videos
    └── <game_name>/             # Per-game reference video folders
```

## Setup

```bash
cd motion-arcade
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python main.py
```

## Creating a New Game

1. Copy `games/_template/` to `games/<your_game>/`.
2. Fill out `games/<your_game>/manifest.json` (`name`, `tracking_mode`, `required_gestures`, `instructions`).
3. Implement your `BaseGame` subclass in `games/<your_game>/game.py`.
4. Place sprites, sounds, and fonts inside `games/<your_game>/assets/`.
5. `GameRegistry` automatically discovers the new game on launch.

## Adding Reference Videos

See `references/README.md` for naming conventions when adding gameplay or gesture reference clips to `references/<game_name>/`.
