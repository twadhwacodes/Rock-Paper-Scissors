<div align="center">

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
