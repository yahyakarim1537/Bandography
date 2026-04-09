"""Vernam XOR cipher implementation."""


def _xor_bytes(data: bytes, key: bytes) -> bytes:
	if not key:
		raise ValueError("Key must not be empty")
	return bytes(data[index] ^ key[index % len(key)] for index in range(len(data)))


def encrypt(plaintext: str, key: str) -> str:
	"""Encrypt plaintext with repeating-key XOR and return hex string."""
	plain_bytes = plaintext.encode("utf-8")
	key_bytes = key.encode("utf-8")
	return _xor_bytes(plain_bytes, key_bytes).hex().upper()


def decrypt(ciphertext_hex: str, key: str) -> str:
	"""Decrypt hex ciphertext produced by Vernam XOR."""
	cipher_bytes = bytes.fromhex(ciphertext_hex)
	key_bytes = key.encode("utf-8")
	return _xor_bytes(cipher_bytes, key_bytes).decode("utf-8", errors="replace")
