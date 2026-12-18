# Seems-Legit-Package-Scanner

A lightweight Python CLI tool that helps spot typosquatting in Python dependencies before you install them. It parses `requirement.txt`, compares package names against a known reference list (`packages.csv`), finds the closest legitimate match with Levenshtein distance, and runs rule-based checks for common lookalike tricks.

## Why This Exists

Typosquatting attacks publish malicious packages with names that closely mimic popular libraries—using small spelling mistakes, extra/missing characters, Unicode homoglyphs (like Cyrillic letters that look Latin), or `-` / `_` / `.` combosquatting. This project gives you a simple, readable pipeline to flag those entries during dependency review.

## How It Works

1. **Parse requirements** — `scanner.py` reads `requirement.txt`, strips `==` version pins, and writes a normalized `requirement.csv`.
2. **Load & search** — `scanner.py` loads package names from `packages.csv`, sorts them, and uses binary search to find anything missing from the known list.
3. **Match & inspect** — For flagged names, `scanner.finder()` picks the closest match by Levenshtein distance, and `main.py` runs the registered rules in `detector.py`.
4. **Report** — Prints each suspicious package, its closest legitimate match, and which detection rules fired.

## Detection Rules

- **Substitution (`check_sub`)** — Same-length names with character differences.
- **Insertion (`check_insert`)** — Names one character longer than a legitimate package.
- **Deletion (`check_delete`)** — Names one character shorter than a legitimate package.
- **Homoglyph (`check_homoglyph`)** — Confusable characters mapped in `homoglyphs` (e.g., Cyrillic/Greek lookalikes).
- **Combosquatting (`check_combo`)** — Hyphen, underscore, or dot-separated names containing a known package segment.

## Project Layout

- `main.py` — CLI entry point that coordinates scanning and prints findings.
- `scanner.py` — File parsing, CSV conversion, binary search, and nearest-match lookup.
- `detector.py` — Decorator-registered detection rules (`RULES`) and homoglyph map.
- `packages.csv` — Reference list of legitimate packages (expects package names in the second column).
- `requirement.txt` — Sample input list containing both normal and lookalike entries.
- `requirement.csv` — Generated intermediate CSV produced when scanning.
- `test_scanner.py` & `test_detector.py` unit tests.
