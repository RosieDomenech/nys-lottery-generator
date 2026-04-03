"""
Author: Rosie Domenech
Module: generator.py
Description: Generates lottery tickets using hot, cold, random, or mixed strategies.
"""

import random
from collections import Counter


def _hot_picks(freq: Counter, pool: int, count: int) -> list:
    """Pick the most frequently drawn numbers."""
    hot = [num for num, _ in freq.most_common() if 1 <= num <= pool]
    # Add any missing numbers not in history
    all_nums = set(range(1, pool + 1))
    missing = sorted(all_nums - set(hot))
    hot += missing
    return sorted(random.sample(hot[:max(count * 3, 15)], count))


def _cold_picks(freq: Counter, pool: int, count: int) -> list:
    """Pick the least frequently drawn (overdue) numbers."""
    all_nums = set(range(1, pool + 1))
    # Numbers never drawn get priority
    never_drawn = sorted(all_nums - set(freq.keys()))
    cold = never_drawn + [num for num, _ in reversed(freq.most_common()) if 1 <= num <= pool]
    return sorted(random.sample(cold[:max(count * 3, 15)], count))


def _random_picks(pool: int, count: int) -> list:
    """Purely random selection."""
    return sorted(random.sample(range(1, pool + 1), count))


def _mixed_picks(freq: Counter, pool: int, count: int) -> list:
    """Blend of hot, cold, and random numbers."""
    hot_count = count // 3
    cold_count = count // 3
    rand_count = count - hot_count - cold_count

    hot = _hot_picks(freq, pool, hot_count)
    cold = _cold_picks(freq, pool, cold_count)

    used = set(hot + cold)
    remaining = [n for n in range(1, pool + 1) if n not in used]
    rand = sorted(random.sample(remaining, rand_count))

    return sorted(hot + cold + rand)


def generate_tickets(count: int, strategy: str, freq_main: Counter,
                     freq_bonus: Counter, config: dict) -> list:
    """
    Generate `count` lottery tickets using the specified strategy.
    Returns a list of dicts with 'main' and optionally 'bonus' keys.
    """
    tickets = []
    pool = config["main"]
    main_count = config["main_count"]
    bonus_pool = config["bonus"]

    for _ in range(count):
        if strategy == "hot":
            main = _hot_picks(freq_main, pool, main_count)
        elif strategy == "cold":
            main = _cold_picks(freq_main, pool, main_count)
        elif strategy == "random":
            main = _random_picks(pool, main_count)
        else:  # mixed
            main = _mixed_picks(freq_main, pool, main_count)

        bonus = None
        if bonus_pool:
            if strategy == "hot" and freq_bonus:
                bonus = _hot_picks(freq_bonus, bonus_pool, 1)[0]
            elif strategy == "cold" and freq_bonus:
                bonus = _cold_picks(freq_bonus, bonus_pool, 1)[0]
            else:
                bonus = random.randint(1, bonus_pool)

        tickets.append({"main": main, "bonus": bonus})

    return tickets
