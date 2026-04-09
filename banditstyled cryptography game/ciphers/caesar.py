"""Caesar cipher implementation."""


def _shift_char(char: str, shift: int) -> str:
	if not char.isalpha():
		return char

	base = ord("A") if char.isupper() else ord("a")
	normalized = ord(char) - base
	shifted = (normalized + shift) % 26
	return chr(base + shifted)


def encrypt(plaintext: str, shift: int) -> str:
	"""Encrypt plaintext using Caesar shift."""
	return "".join(_shift_char(char, shift) for char in plaintext)


def decrypt(ciphertext: str, shift: int) -> str:
	"""Decrypt Caesar-shifted text."""
	return "".join(_shift_char(char, -shift) for char in ciphertext)
