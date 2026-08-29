#!/usr/bin/env python3
"""
Dinner Picker — a tiny CLI that helps you decide what's for dinner.

Commands:
    python main.py pick            Pick a random meal, weighted away from recent ones
    python main.py made "<name>"   Mark a meal as made today
    python main.py list            Show all meals and when they were last made
"""

import argparse
import json
import random
from datetime import date, datetime
from pathlib import Path

DATA_FILE = Path(__file__).parent / "meals.json"


def load_meals():
    with open(DATA_FILE, "r") as f:
        return json.load(f)


def save_meals(meals):
    with open(DATA_FILE, "w") as f:
        json.dump(meals, f, indent=2)


def days_since(last_made):
    if last_made is None:
        return float("inf")  # never made -> treat as "long ago"
    last_date = datetime.strptime(last_made, "%Y-%m-%d").date()
    return (date.today() - last_date).days


def weight_for(meal):
    """More recently made meals get a lower (but never zero) weight."""
    d = days_since(meal["last_made"])
    if d == float("inf"):
        return 10.0
    # Weight grows with days since last made, capped so old meals don't
    # dominate forever, and floored so nothing is fully excluded.
    return max(1.0, min(10.0, d))


def cmd_pick(args):
    meals = load_meals()
    if not meals:
        print("No meals in meals.json yet — add some!")
        return

    weights = [weight_for(m) for m in meals]
    choice = random.choices(meals, weights=weights, k=1)[0]

    print(f"Tonight: {choice['name']}")
    if choice.get("tags"):
        print(f"  tags: {', '.join(choice['tags'])}")
    if choice["last_made"]:
        print(f"  last made: {choice['last_made']}")
    else:
        print("  last made: never (or not tracked yet)")


def cmd_made(args):
    meals = load_meals()
    name = args.name.strip().lower()
    for meal in meals:
        if meal["name"].strip().lower() == name:
            meal["last_made"] = date.today().isoformat()
            save_meals(meals)
            print(f"Marked '{meal['name']}' as made today.")
            return
    print(f"No meal found matching '{args.name}'. Check `python main.py list`.")


def cmd_list(args):
    meals = load_meals()
    if not meals:
        print("No meals in meals.json yet — add some!")
        return
    for meal in sorted(meals, key=lambda m: m["name"]):
        last = meal["last_made"] or "never"
        tags = f" [{', '.join(meal['tags'])}]" if meal.get("tags") else ""
        print(f"- {meal['name']}{tags} (last made: {last})")


def main():
    parser = argparse.ArgumentParser(description="Pick what's for dinner.")
    subparsers = parser.add_subparsers(dest="command", required=True)

    subparsers.add_parser("pick", help="Pick a random meal").set_defaults(func=cmd_pick)

    made_parser = subparsers.add_parser("made", help="Mark a meal as made today")
    made_parser.add_argument("name", help="Name of the meal (as in meals.json)")
    made_parser.set_defaults(func=cmd_made)

    subparsers.add_parser("list", help="List all meals").set_defaults(func=cmd_list)

    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
