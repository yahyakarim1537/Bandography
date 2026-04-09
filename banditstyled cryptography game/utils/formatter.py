"""Formatting helpers for clean CLI output."""

from __future__ import annotations


def print_banner(title: str) -> None:
	line = "=" * len(title)
	print(line)
	print(title)
	print(line)


def print_level(level: dict) -> None:
	print("\n" + "-" * 40)
	print(f"Level {level['level_number']} | {level['cipher_type']}")
	print("-" * 40)
	print(f"Mission: {level['description']}")
	print(f"Ciphertext: {level['ciphertext']}")


def print_message(message: str) -> None:
	print(f"[+] {message}")
