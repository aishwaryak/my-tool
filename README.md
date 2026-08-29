# Dinner Picker 🍽️

A tiny command-line tool that decides what's for dinner, so you don't have to.

It picks from a list of your go-to meals, weighted so ones you've made
recently are less likely to come up again.

## Usage

```bash
# Pick tonight's dinner
python main.py pick

# Mark a meal as made today (updates its "last made" date)
python main.py made "Tacos"

# See all meals and when they were last made
python main.py list
```

## Setup

No dependencies beyond the Python standard library. Requires Python 3.7+.

```bash
git clone https://github.com/aishwaryak/dinner-picker.git
cd dinner-picker
python main.py pick
```

## Customizing your meal list

Edit `meals.json` and add/remove entries in this shape:

```json
{
  "name": "Your Meal Name",
  "tags": ["optional", "tags"],
  "last_made": null
}
```

## Ideas for v2

- Filter by tag (e.g. `python main.py pick --tag vegetarian`)
- A `--min-days` flag to exclude anything made in the last N days
- Track ingredients and auto-generate a shopping list
