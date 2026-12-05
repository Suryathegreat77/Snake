# Snake
The classic Snake game recreation made with Python and pygame-ce.

## Features
- Two game modes: Classic (steady speed) and Speed (starts slower and gets faster with every apple)
- Self-drawn pixel-art snake and apple.
- Sound effects and background music(Both made by me)
- High-score for each gamemode.
- Arrow keys are used Steer the snake
- Choose **1** for Classic Mode and **2** for Speed mode!
- **P**	Pause or resume!
- **R**	When paused or on the Game over screen to restart!
- **Esc**	When paused or on the Game Over screen to get back to the main menu..

# Note
- Download Snake.exe from the Releases page and double-click it. Windows may warn that the app is from an unknown publisher, because the exe is not code-signed. Choose "More info", then "Run anyway".
- After downloading the exe from [https://github.com/Suryathegreat77/Snake/releases/tag/v1.0] put the file in a folder so that highscore works fine!

## How to Build the exe file
- `pip install pyinstaller`
- `pyinstaller --onefile --windowed --name Snake --icon snake.ico --add-data "images;images" --add-data "sounds;sounds" main.py`

## Project structure
- `main.py`: the whole game
- `images/`: pixel art (snake head, body and apple)
- `sounds/`: sound effects and background music
- `snake.ico`: the exe icon.
