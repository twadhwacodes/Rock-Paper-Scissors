<div align="center">

<img width="1493" height="640" alt="d5151f3a-9fff-4abf-9725-79727de01e62" src="https://github.com/user-attachments/assets/dc2ed031-5568-4f0f-9f06-34dd87db31fe" />


# Rock-Paper-Scissors

[![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python&logoColor=white)](https://www.python.org/)
[![Status](https://img.shields.io/badge/Status-Active-success)](#features)
[![License](https://img.shields.io/badge/License-MIT-yellow)](#license)

CLI Rock-Paper-Scissors game in Python with optional betting, input validation, and score tracking.

</div>

## Features

- **Input validation & aliases** — Accepts `rock`/`paper`/`scissors`, `r`/`p`/`s`, and `scissor` (case-insensitive)
- **Guarded prompts** — Rejects non-integer round counts and non-positive bets
- **Optional betting mode** — Computer matches with a random stake (`$100`–`$10,000`) and pays out on match wins or refunds ties
- **Persistent match score** — Tracks `p_count` and `c_count` across all rounds

## Quick Start

```bash
git clone [https://github.com/twadhwacodes/Rock-Paper-Scissors.git](https://github.com/twadhwacodes/Rock-Paper-Scissors.git)
cd Rock-Paper-Scissors
python rps.py
```

## Rules

- **Rock** beats **Scissors** (and `r` / `rock` aliases are accepted)
- **Scissors** beats **Paper** (and `s` / `scissor` / `scissors` aliases are accepted)
- **Paper** beats **Rock** (and `p` / `paper` aliases are accepted)
- **Matching moves** result in a tie (and refund your bet if betting is enabled)
- **Betting payout:** If you win the match, you collect your stake plus the computer's random stake (`$100`–`$10,000`)
