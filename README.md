🧠 Crypto Wargame CLI

A command-line based cryptography wargame inspired by Bandit-style challenges.
This project is designed to help users learn and practice classical encryption techniques through interactive levels.

🎮 Features
CLI-based gameplay
8 progressive levels
4 cryptographic algorithms:
Caesar Cipher
Vigenère Cipher
Playfair Cipher
Vernam Cipher
Hint system
Progress saving
Modular and clean code structure

📁 Project Structure
project/
│
├── ciphers/            # Encryption algorithms
│   ├── caesar.py
│   ├── vigenere.py
│   ├── playfair.py
│   └── vernam.py
│
├── data/               # Game progress
│   └── progress.json
│
├── levels/             # Game levels (JSON)
│   ├── level1.json
│   ├── level2.json
│   ├── ...
│   └── level_manager.py
│
├── utils/              # Helper functions
│   ├── validator.py
│   ├── input_handler.py
│   └── formatter.py
│
├── main/               # Game engine
│   └── main.py
│
└── README.md

🚀 How to Run
Navigate to the project root folder:
cd project
Run the game:
python main/main.py

🕹️ Gameplay
Each level presents an encrypted message.
Your task is to decrypt it and enter the correct answer.
If correct → you move to the next level.
If incorrect → you can retry.
⌨️ Commands
hint → shows a hint for the current level
exit → exits the game

🧩 Levels Overview
Level	Cipher	Description
1-2	Caesar	Basic shift cipher
3-4	Vigenère	Key-based encryption
5-6	Playfair	Digraph substitution
7-8	Vernam	XOR-based encryption

💾 Progress Saving

Your progress is stored in:

data/progress.json
You can continue from where you left off.

🧠 Learning Goals

This project helps you understand:

Classical cryptography techniques
CLI application development
Modular Python design
Problem-solving through puzzles

⚠️ Notes
Do not hardcode answers in the game engine.
All levels should be managed through JSON files.
Keep cipher logic separate from game logic.
🔮 Future Improvements
Add scoring system
Add timer for each level
Add frequency analysis tools
Add multiplayer or leaderboard
Convert to web version (FastAPI / frontend)
👨‍💻 Author

Developed as a learning project for cryptography and software design.
