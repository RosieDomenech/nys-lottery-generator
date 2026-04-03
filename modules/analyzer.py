"""
Author: Rosie Domenech
Module: analyzer.py
Description: Analyzes historical lottery draw data to compute number frequencies.
"""

from collections import Counter


def _extract_numbers(record: dict, config: dict):
    """Extract main numbers and bonus number from a draw record."""
    main_numbers = []
    bonus = None

    # Try common field name patterns across NYS lottery datasets
    for key in ["winning_numbers", "winning numbers", "numbers"]:
        if key in record:
            raw = record[key]
            try:
                main_numbers = [int(n) for n in str(raw).split() if n.strip().isdigit()]
            except ValueError:
                pass
            break

    # Bonus ball field names
    for key in ["mega_ball", "powerball", "bonus", "extra", "bonus_multiplier"]:
        if key in record and record[key]:
            try:
                bonus = int(record[key])
            except (ValueError, TypeError):
                pass
            break

    return main_numbers[:config["main_count"]], bonus


def analyze_frequencies(history: list, config: dict) -> tuple:
    """
    Analyze draw history and return frequency counters for main and bonus numbers.
    Returns: (freq_main, freq_bonus) as Counter objects sorted by frequency.
    """
    main_counter = Counter()
    bonus_counter = Counter()

    for record in history:
        main_nums, bonus = _extract_numbers(record, config)
        main_counter.update(main_nums)
        if bonus is not None and config["bonus"] is not None:
            bonus_counter[bonus] += 1

    return main_counter, bonus_counter
