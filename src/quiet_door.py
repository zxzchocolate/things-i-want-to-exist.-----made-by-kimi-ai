#!/usr/bin/env python3
"""Offer one gentle question when the room gets too quiet."""

from __future__ import annotations

import argparse
from datetime import datetime


QUESTIONS = [
    "What is the smallest thing that still feels unfinished?",
    "Where did your attention just come back from?",
    "What would you keep if today could only save one moment?",
    "Is there a sentence you have been avoiding saying kindly?",
    "What tiny task would make tomorrow less loud?",
    "Who would enjoy hearing a two-line update from you?",
]


def question_for(now: datetime) -> str:
    # Change slowly with the day, but not so fast that it feels random.
    index = (now.timetuple().tm_yday + now.hour // 4) % len(QUESTIONS)
    return QUESTIONS[index]


def main() -> None:
    parser = argparse.ArgumentParser(description="Open one gentle door, then stop.")
    parser.add_argument("--at", help="optional ISO time, for testing")
    args = parser.parse_args()

    now = datetime.fromisoformat(args.at) if args.at else datetime.now()
    print(question_for(now))


if __name__ == "__main__":
    main()
