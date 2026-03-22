# Hand Cricket

A gesture-based hand cricket game using real-time hand tracking via webcam.

## Requirements

- Python 3.8+
- Webcam
- Good lighting

## Installation

```bash
pip install -r requirements.txt
```

## Usage

```bash
python game_logic.py
```

## How to Play

1. Show fingers (1–5 on each hand) to input a number between 1–10
2. Complete the toss using odd/even gestures
3. Take turns batting and bowling across two innings
4. If your number matches the opponent's, you're out

## Tech Stack

- **OpenCV** – webcam capture and display
- **MediaPipe** – hand landmark detection

## License

MIT
