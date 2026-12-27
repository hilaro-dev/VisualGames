"""Application configuration and default settings for MotionArcade.

Centralizes webcam configuration, window resolution, frame-rate cap, filesystem
paths, and initial UI theme token preferences.
"""

from __future__ import annotations

import json
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

PROJECT_ROOT: Path = Path(__file__).resolve().parent.parent


@dataclass(slots=True)
class ThemeConfig:
    """Default theme configuration values loaded before UI initialization."""

    mode: str = "light"
    font_family: str = "Inter"
    base_font_size: int = 16
    accent_name: str = "terracotta"


@dataclass(slots=True)
class AppSettings:
    """Runtime settings shared across the launcher, vision pipeline, and games."""

    app_name: str = "MotionArcade"
    camera_index: int = 0
    camera_width: int = 1280
    camera_height: int = 720
    window_width: int = 1280
    window_height: int = 720
    fps_cap: int = 60
    mirror_camera: bool = True
    default_theme: str = "light"
    theme: ThemeConfig = field(default_factory=ThemeConfig)
    project_root: Path = PROJECT_ROOT
    config_dir: Path = PROJECT_ROOT / "config"
    calibration_path: Path = PROJECT_ROOT / "config" / "calibration.json"
    games_dir: Path = PROJECT_ROOT / "games"
    references_dir: Path = PROJECT_ROOT / "references"


def load_settings() -> AppSettings:
    """Return default application settings for MotionArcade."""
    return AppSettings()


def load_calibration(path: Path | None = None) -> dict[str, Any]:
    """Load saved user calibration thresholds from `config/calibration.json`."""
    target = path or (PROJECT_ROOT / "config" / "calibration.json")
    with target.open("r", encoding="utf-8") as handle:
        return json.load(handle)


def save_calibration(data: dict[str, Any], path: Path | None = None) -> None:
    """Persist updated user calibration thresholds to `config/calibration.json`."""
    target = path or (PROJECT_ROOT / "config" / "calibration.json")
    target.parent.mkdir(parents=True, exist_ok=True)
    with target.open("w", encoding="utf-8") as handle:
        json.dump(data, handle, indent=2)
        handle.write("\n")
