"""Vigenere cipher implementation."""


def _key_stream(key: str):
	cleaned = [char.upper() for char in key if char.isalpha()]
	if not cleaned:
		raise ValueError("Key must contain at least one alphabetic character")

	while True:
		for char in cleaned:
			yield ord(char) - ord("A")


def encrypt(plaintext: str, key: str) -> str:
	"""Encrypt plaintext using Vigenere cipher."""
	stream = _key_stream(key)
	result = []

	for char in plaintext:
		if char.isalpha():
			shift = next(stream)
			base = ord("A") if char.isupper() else ord("a")
			result.append(chr((ord(char) - base + shift) % 26 + base))
		else:
			result.append(char)

	return "".join(result)


def decrypt(ciphertext: str, key: str) -> str:
	"""Decrypt Vigenere ciphertext."""
	stream = _key_stream(key)
	result = []

	for char in ciphertext:
		if char.isalpha():
			shift = next(stream)
			base = ord("A") if char.isupper() else ord("a")
			result.append(chr((ord(char) - base - shift) % 26 + base))
		else:
			result.append(char)

	return "".join(result)
