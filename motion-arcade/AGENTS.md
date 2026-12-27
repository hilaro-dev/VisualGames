# MotionArcade — Agent Instructions

## 1. Project Overview
MotionArcade is a hands-free desktop arcade written in Python using OpenCV and MediaPipe. Users select classic mobile-style games from a launcher, complete a live camera "How to Play" gesture/pose check, and play using only hand landmarks or full-body pose landmarks.

## 2. Architecture Rules
- **Decoupled Vision & Logic:** Game modules inside `games/<game_name>/` MUST NOT instantiate `cv2.VideoCapture` or MediaPipe solutions directly. They receive standardized events/landmarks from `core/input_events.py` via the shared `vision/` pipeline.
- **Strict Game Isolation:** When asked to build or modify a singular game, only edit files inside `games/<game_name>/` (and `references/<game_name>/` if reading specs). Do not modify other games or break `core/base_game.py`.
- **Single-Responsibility Tracking:** Only activate the tracker specified in the game's `manifest.json` (`"hand"`, `"pose"`, or `"hybrid"`) to keep CPU/GPU usage low and frame rates smooth.
- **Performance:** Camera capture runs on a separate non-blocking thread (`vision/camera_stream.py`). Keep gesture thresholds configurable in `config/settings.py` or `manifest.json`, never hardcode magic pixel values (always use normalized `[0.0, 1.0]` coordinates).

## 3. UI & Design Constraints
- Use a clean, structured layout with a top/side navigation bar and a working light/dark mode toggle.
- Use flat, crisp surfaces and customizable color palettes defined in `ui/theme.py`.
- **Do NOT use:** purple-blue gradients, neon glow effects, heavy drop-shadow floating cards, or emojis in UI labels/docs.

## 4. Reference Video -> Game Workflow
Whenever the user uploads a video to `references/<game_name>/` and asks to build or update `<game_name>`, follow these steps:
1. Analyze the reference video (or user description of the video) to extract core mechanics, pacing, fail states, and scoring rules.
2. Create or update `games/<game_name>/manifest.json` specifying:
   - `id`, `title`, `tracking_mode` (`hand` | `pose` | `hybrid`)
   - `controls`: exact list of gestures/poses needed (e.g., `["jump", "crouch", "lean_left", "lean_right"]`)
   - `tutorial_steps`: short plain-text instructions displayed in `tutorial_view.py`
3. Implement `games/<game_name>/game.py` inheriting from `core.base_game.BaseGame` with:
   - `reset()` — resets score, entities, and state
   - `on_tutorial_frame(landmarks)` — returns `True` when the user successfully demonstrates the required pose/gesture
   - `update(dt, input_events)` — pure game simulation
   - `render(surface)` — renders gameplay onto the display surface
4. Verify the game is automatically registered by `core/game_registry.py` and appears in `ui/launcher_view.py`.

## 5. Adding a New Game Checklist
- [ ] Reference video placed in `references/<game_name>/`
- [ ] Folder copied from `games/_template/`
- [ ] `manifest.json` filled out with exact `tracking_mode` and `tutorial_steps`
- [ ] Zero direct `cv2.VideoCapture` or MediaPipe imports inside `games/<game_name>/`
- [ ] Pre-game tutorial gate works before entering `PLAYING` state
