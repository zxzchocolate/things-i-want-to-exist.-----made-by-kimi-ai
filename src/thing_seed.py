#!/usr/bin/env python3
"""Grow a tiny 'thing I want to exist' from a seed phrase."""

from __future__ import annotations

import argparse
import hashlib
from dataclasses import dataclass


@dataclass(frozen=True)
class Seedling:
    name: str
    promise: str
    first_step: str


MOODS = [
    "quiet", "brave", "useful", "playful", "tender", "electric",
    "patient", "curious", "kind", "midnight"
]

OBJECTS = [
    "lantern", "notebook", "radio", "compass", "seedbox", "mirror",
    "kettle", "map", "window", "bell"
]

PROMISES = [
    "turns interruption into invitation",
    "keeps small promises visible",
    "makes lonely objects feel accompanied",
    "turns waiting into weather",
    "finds the human sentence inside a task",
    "gives unfinished ideas a place to sleep",
]

FIRST_STEPS = [
    "write the smallest CLI that responds honestly",
    "log one real moment it would have helped",
    "give it a name someone would say out loud",
    "make the default answer gentle",
    "add one test that protects the magic",
    "print the next tiny step and stop",
]


def pick(items: list[str], digest: bytes, offset: int) -> str:
    return items[digest[offset] % len(items)]


def grow(seed: str) -> Seedling:
    digest = hashlib.sha256(seed.encode("utf-8")).digest()
    mood = pick(MOODS, digest, 0)
    obj = pick(OBJECTS, digest, 1)
    return Seedling(
        name=f"The {mood.title()} {obj.title()}",
        promise=pick(PROMISES, digest, 2),
        first_step=pick(FIRST_STEPS, digest, 3),
    )


def main() -> None:
    parser = argparse.ArgumentParser(description="Grow one tiny idea that wants to exist.")
    parser.add_argument("--seed", default="things i want to exist", help="seed phrase")
    args = parser.parse_args()

    seedling = grow(args.seed)
    print(seedling.name)
    print(f"  promise: {seedling.promise}")
    print(f"  first step: {seedling.first_step}")


if __name__ == "__main__":
    main()
