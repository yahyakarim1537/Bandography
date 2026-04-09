"""Playfair cipher implementation."""

from __future__ import annotations


def _normalize_text(text: str) -> str:
	return "".join(char for char in text.upper().replace("J", "I") if char.isalpha())


def _build_matrix(key: str) -> list[list[str]]:
	seen = set()
	sequence = []

	for char in _normalize_text(key) + "ABCDEFGHIKLMNOPQRSTUVWXYZ":
		if char not in seen:
			seen.add(char)
			sequence.append(char)

	return [sequence[row : row + 5] for row in range(0, 25, 5)]


def _position_map(matrix: list[list[str]]) -> dict[str, tuple[int, int]]:
	lookup: dict[str, tuple[int, int]] = {}
	for row_index, row in enumerate(matrix):
		for col_index, char in enumerate(row):
			lookup[char] = (row_index, col_index)
	return lookup


def _prepare_pairs(text: str) -> list[tuple[str, str]]:
	cleaned = _normalize_text(text)
	pairs: list[tuple[str, str]] = []

	index = 0
	while index < len(cleaned):
		first = cleaned[index]
		if index + 1 >= len(cleaned):
			second = "X"
			index += 1
		else:
			second = cleaned[index + 1]
			if first == second:
				second = "X"
				index += 1
			else:
				index += 2
		pairs.append((first, second))

	return pairs


def _transform_pair(
	pair: tuple[str, str],
	matrix: list[list[str]],
	positions: dict[str, tuple[int, int]],
	step: int,
) -> str:
	a, b = pair
	row_a, col_a = positions[a]
	row_b, col_b = positions[b]

	if row_a == row_b:
		return matrix[row_a][(col_a + step) % 5] + matrix[row_b][(col_b + step) % 5]

	if col_a == col_b:
		return matrix[(row_a + step) % 5][col_a] + matrix[(row_b + step) % 5][col_b]

	return matrix[row_a][col_b] + matrix[row_b][col_a]


def encrypt(plaintext: str, key: str) -> str:
	"""Encrypt plaintext using Playfair cipher."""
	matrix = _build_matrix(key)
	positions = _position_map(matrix)
	pairs = _prepare_pairs(plaintext)
	return "".join(_transform_pair(pair, matrix, positions, step=1) for pair in pairs)


def decrypt(ciphertext: str, key: str) -> str:
	"""Decrypt Playfair ciphertext."""
	cleaned = _normalize_text(ciphertext)
	if len(cleaned) % 2 != 0:
		raise ValueError("Ciphertext length must be even for Playfair decryption")

	matrix = _build_matrix(key)
	positions = _position_map(matrix)
	pairs = [(cleaned[index], cleaned[index + 1]) for index in range(0, len(cleaned), 2)]
	return "".join(_transform_pair(pair, matrix, positions, step=-1) for pair in pairs)
