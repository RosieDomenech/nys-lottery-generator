#!/usr/bin/env python3
"""
NYS Lottery Ticket Generator
Author: Rosie Domenech
Date: April 2026
Description: Generates lottery tickets based on historical NYS winning number
             frequency analysis using the NY Open Data API.
"""

import argparse
from modules.fetcher import fetch_history
from modules.analyzer import analyze_frequencies
from modules.generator import generate_tickets
from modules.display import print_tickets, print_frequency_report

GAMES = {
    "powerball":     {"dataset": "d6yy-54nr", "main": 69, "main_count": 5, "bonus": 26, "bonus_label": "Powerball"},
    "megamillions":  {"dataset": "5xaw-6ayf", "main": 70, "main_count": 5, "bonus": 25, "bonus_label": "Mega Ball"},
    "take5":         {"dataset": "dg63-4siq", "main": 39, "main_count": 5, "bonus": None, "bonus_label": None},
    "numbers":       {"dataset": "hsys-3def", "main": 9,  "main_count": 3, "bonus": None, "bonus_label": None},
}


def main():
    parser = argparse.ArgumentParser(
        description="🎰 NYS Lottery Ticket Generator — based on real historical data",
        formatter_class=argparse.RawTextHelpFormatter
    )
    parser.add_argument(
        "game",
        choices=list(GAMES.keys()),
        help="Lottery game to play:\n  powerball, megamillions, take5, numbers"
    )
    parser.add_argument(
        "--tickets", "-t",
        type=int, default=5,
        help="Number of tickets to generate (default: 5)"
    )
    parser.add_argument(
        "--strategy", "-s",
        choices=["hot", "cold", "random", "mixed"],
        default="mixed",
        help="Pick strategy:\n  hot    = most frequently drawn numbers\n  cold   = least recently drawn numbers\n  random = purely random\n  mixed  = combination of all three (default)"
    )
    parser.add_argument(
        "--stats",
        action="store_true",
        help="Show frequency stats before generating tickets"
    )
    parser.add_argument(
        "--limit",
        type=int, default=500,
        help="Number of past draws to analyze (default: 500)"
    )

    args = parser.parse_args()
    game_config = GAMES[args.game]

    print(f"\n🎰 NYS Lottery Generator — {args.game.upper()}")
    print(f"📡 Fetching last {args.limit} draws from NY Open Data...\n")

    history = fetch_history(game_config["dataset"], args.limit)

    if not history:
        print("❌ Could not fetch lottery history. Check your internet connection.")
        return

    print(f"✅ Loaded {len(history)} historical draws\n")

    freq_main, freq_bonus = analyze_frequencies(history, game_config)

    if args.stats:
        print_frequency_report(freq_main, freq_bonus, game_config)

    tickets = generate_tickets(
        count=args.tickets,
        strategy=args.strategy,
        freq_main=freq_main,
        freq_bonus=freq_bonus,
        config=game_config
    )

    print_tickets(tickets, args.game, args.strategy, game_config)


if __name__ == "__main__":
    main()
