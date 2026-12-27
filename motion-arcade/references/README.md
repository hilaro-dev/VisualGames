# Reference Videos & Visual Guides

Drop gameplay reference videos, gesture demonstrations, and screenshots inside the matching game folder (`references/<game_name>/`). These files guide building or refining one game at a time without affecting any other game.

## Naming Rules

Use lowercase `snake_case` filenames with a clear category prefix and zero-padded index:

| File Type | Pattern | Example |
| --- | --- | --- |
| Full gameplay reference | `gameplay_<nn>.<ext>` | `gameplay_01.mp4` |
| Isolated gesture / pose demo | `gesture_<name>_<nn>.<ext>` | `gesture_swipe_01.mp4` |
| HUD / menu / layout capture | `hud_<screen>.<ext>` | `hud_playing.png` |
| Tutorial / calibration sketch | `tutorial_<name>.<ext>` | `tutorial_neutral_stance.png` |
| Optional written notes | `notes.md` | `notes.md` |

### Supported Formats

- **Video**: `.mp4`, `.mov`, `.webm` (prefer short 10–60s clips focused on a single mechanic).
- **Images**: `.png`, `.jpg`, `.jpeg`, `.webp`.
- **Notes**: `.md` (describe target timing, difficulty curve, hit feel, or edge cases).

## Folder Map

Place files directly inside the corresponding subdirectory:

- `fruit_ninja/` — velocity-based swipe slicing
- `cut_the_rope/` — pinch/swipe cutting & trajectory
- `angry_birds/` — pinch-drag slingshot & release
- `paper_toss/` — upward flick/throw velocity vector
- `ant_smasher/` — fast index-finger tap/collision
- `doodle_jump/` — lateral lean or palm tilt + optional jump
- `jetpack_joyride/` — hand raise or jump hold to thrust
- `subway_surfers/` — lane shift (left/right), jump, crouch
- `temple_run/` — turn swipe/lean, jump, slide
- `pvz/` — hover cursor + pinch to place plants/collect sun
- `just_dance/` — cosine-similarity pose matching vs beat timeline
