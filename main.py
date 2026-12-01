#!/usr/bin/env python3
"""One-line entry for make.fun: The Funniest Excuse for Skipping a Meeting."""

LINE = "I skipped the meeting to prepare for the meeting about why the meeting was skipped."
MAX = 140


def gate():
    if not LINE or not LINE.strip():
        raise SystemExit(1)
    if not 1 <= len(LINE) <= MAX:
        raise SystemExit(1)


def emit():
    gate()
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


def confirm():
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        content = f.read()
    if content != LINE + "\n":
        raise SystemExit(1)


def report():
    print(f"chars: {len(LINE)}")


def main():
    emit()
    confirm()
    report()


if __name__ == "__main__":
    main()
