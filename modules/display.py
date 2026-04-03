"""
Author: Rosie Domenech
Module: display.py
Description: Pretty terminal display for lottery tickets and frequency stats.
"""

BOLD  = "\033[1m"
RESET = "\033[0m"
CYAN  = "\033[96m"
GOLD  = "\033[93m"
GREEN = "\033[92m"
RED   = "\033[91m"
MAGENTA = "\033[95m"

STRATEGY_LABELS = {
    "hot":    f"{RED}🔥 HOT{RESET}",
    "cold":   f"{CYAN}🧊 COLD{RESET}",
    "random": f"{GREEN}🎲 RANDOM{RESET}",
    "mixed":  f"{MAGENTA}🌀 MIXED{RESET}",
}


def _bubble(num: int, color: str = GOLD) -> str:
    return f"{BOLD}{color}[{num:02d}]{RESET}"


def print_tickets(tickets: list, game: str, strategy: str, config: dict):
    label = STRATEGY_LABELS.get(strategy, strategy.upper())
    bonus_label = config.get("bonus_label")

    print(f"{BOLD}{CYAN}{'='*52}{RESET}")
    print(f"{BOLD}{CYAN}  🎰 {game.upper()} TICKETS  —  Strategy: {label}{RESET}")
    print(f"{BOLD}{CYAN}{'='*52}{RESET}\n")

    for i, ticket in enumerate(tickets, 1):
        main_str = "  ".join(_bubble(n) for n in ticket["main"])
        if ticket["bonus"] is not None:
            bonus_str = f"  +  {_bubble(ticket['bonus'], RED)}  ← {bonus_label}"
        else:
            bonus_str = ""
        print(f"  {BOLD}Ticket {i}:{RESET}  {main_str}{bonus_str}")

    print(f"\n{BOLD}{CYAN}{'='*52}{RESET}")
    print(f"  ⚠️  For entertainment only. Please play responsibly.")
    print(f"{BOLD}{CYAN}{'='*52}{RESET}\n")


def print_frequency_report(freq_main, freq_bonus, config: dict):
    print(f"{BOLD}{CYAN}{'='*52}{RESET}")
    print(f"{BOLD}{CYAN}  📊 FREQUENCY ANALYSIS{RESET}")
    print(f"{BOLD}{CYAN}{'='*52}{RESET}\n")

    top10 = freq_main.most_common(10)
    bottom10 = list(reversed(freq_main.most_common()))[:10]

    print(f"  {BOLD}{RED}🔥 Top 10 HOT numbers:{RESET}")
    print("  " + "  ".join(_bubble(n, RED) + f"×{c}" for n, c in top10))

    print(f"\n  {BOLD}{CYAN}🧊 Top 10 COLD numbers:{RESET}")
    print("  " + "  ".join(_bubble(n, CYAN) + f"×{c}" for n, c in bottom10))

    if freq_bonus and config["bonus_label"]:
        top5_bonus = freq_bonus.most_common(5)
        print(f"\n  {BOLD}{GOLD}⭐ Top 5 {config['bonus_label']} numbers:{RESET}")
        print("  " + "  ".join(_bubble(n, GOLD) + f"×{c}" for n, c in top5_bonus))

    print()
