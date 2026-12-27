"""Non-blocking threaded webcam capture wrapper using OpenCV.

Reads frames on a background daemon thread so game simulation and UI rendering
never stall waiting for camera I/O.
"""

from __future__ import annotations

import threading
from typing import Any, Optional, Tuple


class CameraStream:
    """Threaded webcam reader producing the latest available BGR frame."""

    def __init__(
        self,
        camera_index: int = 0,
        width: int = 1280,
        height: int = 720,
    ) -> None:
        self.camera_index = camera_index
        self.width = width
        self.height = height
        self._capture: Any = None
        self._thread: Optional[threading.Thread] = None
        self._lock = threading.Lock()
        self._running: bool = False
        self._frame: Any = None

    @property
    def is_running(self) -> bool:
        """Return True when the background capture thread is active."""
        return self._running

    def start(self) -> None:
        """Open the webcam and launch the background capture thread.

        Note:
            Placeholder implementation lazily imports `cv2` so this module can
            be imported without OpenCV installed.
        """
        import cv2  # type: ignore[import-not-found]

        if self._running:
            return
        self._capture = cv2.VideoCapture(self.camera_index)
        self._capture.set(cv2.CAP_PROP_FRAME_WIDTH, self.width)
        self._capture.set(cv2.CAP_PROP_FRAME_HEIGHT, self.height)
        self._running = True
        self._thread = threading.Thread(target=self._update_loop, daemon=True)
        self._thread.start()

    def _update_loop(self) -> None:
        """Continuously grab the newest camera frame until stopped."""
        while self._running and self._capture is not None:
            ok, frame = self._capture.read()
            if ok:
                with self._lock:
                    self._frame = frame

    def read(self) -> Tuple[bool, Any]:
        """Return `(has_frame, frame)` for the most recently captured image."""
        with self._lock:
            if self._frame is None:
                return False, None
            return True, self._frame

    def stop(self) -> None:
        """Stop the background thread and release the webcam handle."""
        self._running = False
        if self._thread is not None:
            self._thread.join(timeout=1.0)
            self._thread = None
        if self._capture is not None:
            self._capture.release()
            self._capture = None

    def __enter__(self) -> CameraStream:
        self.start()
        return self

    def __exit__(self, exc_type: Any, exc: Any, tb: Any) -> None:
        self.stop()
