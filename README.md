# NYS Lottery Ticket Generator 🎰

**Author:** Rosie Domenech  
**Date:** April 2026  
**Description:** Generates NYS lottery tickets based on real historical winning number frequency analysis using the NY Open Data API.

> ⚠️ For entertainment purposes only. Please play responsibly.

---

## Features

- 📡 **Live historical data** from NY Open Data (no API key needed)
- 🔥 **Hot number strategy** — most frequently drawn numbers
- 🧊 **Cold number strategy** — least recently drawn (overdue) numbers
- 🎲 **Random strategy** — purely random picks
- 🌀 **Mixed strategy** — blend of all three (default)
- 📊 **Frequency stats** — see which numbers are hot or cold before picking
- 🎮 Supports **Powerball, Mega Millions, Take 5, Numbers**

---

## Installation

```bash
git clone https://github.com/RosieDomenech/nys-lottery-generator.git
cd nys-lottery-generator
pip install -r requirements.txt
```

---

## Usage

### Generate 5 mixed tickets for Powerball (default)
```bash
python main.py powerball
```

### Generate 10 hot number tickets for Mega Millions
```bash
python main.py megamillions --tickets 10 --strategy hot
```

### Show frequency stats + cold tickets for Take 5
```bash
python main.py take5 --strategy cold --stats
```

### Play Numbers with random picks
```bash
python main.py numbers --strategy random --tickets 3
```

---

## Supported Games

| Game | Main Numbers | Bonus Ball | Pool |
|---|---|---|---|
| `powerball` | 5 numbers | Powerball | 1–69 / 1–26 |
| `megamillions` | 5 numbers | Mega Ball | 1–70 / 1–25 |
| `take5` | 5 numbers | None | 1–39 |
| `numbers` | 3 digits | None | 0–9 |

---

## Options

| Flag | Description |
|---|---|
| `--tickets N` | Number of tickets to generate (default: 5) |
| `--strategy` | `hot`, `cold`, `random`, or `mixed` (default) |
| `--stats` | Show frequency analysis before tickets |
| `--limit N` | Number of past draws to analyze (default: 500) |

---

## Data Source

Historical winning numbers are pulled from the [NY Open Data portal](https://data.ny.gov) in real time. No API key required.
