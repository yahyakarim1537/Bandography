"""Level loading and progress persistence."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any


class LevelManager:
    """Load level data files and track player progress."""

    def __init__(self, level_dir: Path, progress_file: Path) -> None:
        self.level_dir = level_dir
        self.progress_file = progress_file
        self.total_levels = self._count_levels()
        self._ensure_progress_file()

    def _count_levels(self) -> int:
        if not self.level_dir.exists():
            raise FileNotFoundError(f"Levels directory not found: {self.level_dir}")
        return len(list(self.level_dir.glob("level[0-9]*.json")))

    def _ensure_progress_file(self) -> None:
        self.progress_file.parent.mkdir(parents=True, exist_ok=True)
        if not self.progress_file.exists() or self.progress_file.stat().st_size == 0:
            self._write_progress({"current_level": 1})
            return

        try:
            data = self._read_progress()
            current = int(data.get("current_level", 1))
            if current < 1:
                self._write_progress({"current_level": 1})
        except (json.JSONDecodeError, ValueError, TypeError):
            self._write_progress({"current_level": 1})

    def _read_progress(self) -> dict[str, Any]:
        with self.progress_file.open("r", encoding="utf-8") as file:
            return json.load(file)

    def _write_progress(self, data: dict[str, Any]) -> None:
        with self.progress_file.open("w", encoding="utf-8") as file:
            json.dump(data, file, indent=2)

    def get_current_level_number(self) -> int:
        data = self._read_progress()
        try:
            return int(data.get("current_level", 1))
        except (TypeError, ValueError):
            return 1

    def load_level(self, level_number: int) -> dict[str, Any] | None:
        if level_number > self.total_levels:
            return None

        level_file = self.level_dir / f"level{level_number}.json"
        if not level_file.exists():
            raise FileNotFoundError(f"Missing level file: {level_file}")

        with level_file.open("r", encoding="utf-8") as file:
            level_data = json.load(file)

        required_fields = {"level_number", "cipher_type", "description", "ciphertext", "answer"}
        missing_fields = [field for field in required_fields if field not in level_data]
        if missing_fields:
            raise ValueError(f"Level {level_number} missing required fields: {', '.join(missing_fields)}")

        return level_data

    def advance_level(self) -> None:
        current = self.get_current_level_number()
        self._write_progress({"current_level": current + 1})