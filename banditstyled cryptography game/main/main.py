"""CLI cryptography wargame entrypoint."""

from __future__ import annotations

import sys
from pathlib import Path


# Make project root importable when running: python main/main.py
ROOT_DIR = Path(__file__).resolve().parents[1]
if str(ROOT_DIR) not in sys.path:
	sys.path.insert(0, str(ROOT_DIR))

from levels.level_manager import LevelManager
from utils.formatter import print_banner, print_level, print_message
from utils.input_handler import get_user_input
from utils.validator import validate_answer


def run_game() -> None:
	"""Run the main game loop."""
	level_dir = ROOT_DIR / "levels"
	progress_file = ROOT_DIR / "data" / "progress.json"
	manager = LevelManager(level_dir=level_dir, progress_file=progress_file)

	print_banner("BanditStyle: Cryptography Wargame")
	print_message("Type 'hint' for a hint, or 'exit' to quit.")

	while True:
		current_level = manager.get_current_level_number()
		level = manager.load_level(current_level)

		if level is None:
			print_message("You cleared all levels. Challenge complete.")
			break

		print_level(level)
		user_input = get_user_input("answer> ").strip()

		if not user_input:
			print_message("Invalid input. Enter a non-empty answer.")
			continue

		command = user_input.lower()
		if command == "exit":
			print_message("Progress saved. Exiting game.")
			break

		if command == "hint":
			hint = level.get("hint")
			if hint:
				print_message(f"Hint: {hint}")
			else:
				print_message("No hint available for this level.")
			continue

		if validate_answer(user_input, level.get("answer", "")):
			print_message("Correct. Unlocking next level.")
			manager.advance_level()
		else:
			print_message("Incorrect. Try again.")


if __name__ == "__main__":
	try:
		run_game()
	except FileNotFoundError as error:
		print_message(f"Setup error: {error}")
	except ValueError as error:
		print_message(f"Data error: {error}")
	except KeyboardInterrupt:
		print_message("Interrupted. Bye.")