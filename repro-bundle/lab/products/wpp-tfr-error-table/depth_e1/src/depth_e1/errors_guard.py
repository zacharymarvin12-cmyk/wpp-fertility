"""Blindness guard. The official future-window loader lives in wpp_io."""

from depth_e1.wpp_io import BlindnessError, future_window_frame

__all__ = ["BlindnessError", "future_window_frame"]
