# Advent of Code

This repository documents my journey through [Advent of Code](https://adventofcode.com/). My goal is not to produce beautiful, optimized, or otherwise employable code. It is to solve each challenge quickly at the start of the workday, before my coworkers become fully caffeinated and embarrassingly fast.

## Rules of Engagement

- Speed beats elegance.
- The first solution that works is the correct solution until it is no longer correct.
- Refactoring is what you do after the leaderboard stops looking like a personal attack.
- If it runs, it is production-ready. If it crashes, it is an aggressively experimental prototype.

## Repository Map

Solutions are organized by year and day:

```text
<year>/
  day<n>/
    ...
```

Puzzle inputs and puzzle text are deliberately absent: the [Advent of Code About page](https://adventofcode.com/about) asks that they not be redistributed. This repository holds solutions only.

## A Note on the Git History

The 2025 solutions were imported from an older repository that was started for 2025 only. The import landed as a side branch that merged back into this one, which is why the history graph has an odd detour through 2025. All Advent of Code work, past and future, now lives in this repository; the old 2025-only repository is being retired.

## Running a Solution

Unless a folder says otherwise, enter a solution's directory and run it with your usual language tooling. Solutions read their puzzle input from a local file, so place the day's input (from adventofcode.com) where the script expects it first. Some solutions may contain challenge-specific setup or absolute paths; this is part of the journey.
