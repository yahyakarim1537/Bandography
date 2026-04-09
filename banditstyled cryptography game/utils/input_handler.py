"""Safe CLI input handling."""


def get_user_input(prompt: str) -> str:
	"""Get user input and return empty string on EOF."""
	try:
		return input(prompt)
	except EOFError:
		return ""
