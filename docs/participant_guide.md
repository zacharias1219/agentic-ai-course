# Participant Guide

## How to Get the Most Out of This Course

### Before Each Session

1. Make sure your environment is set up (`setup/verify_environment.py`)
2. Read the `concept_notes.md` in the session folder
3. Skim `exercises.md` so you know what you’re building toward

### During Each Session

1. Open the `starter/` files — do not open `solution/` yet
2. Try to complete the exercises before the instructor reveals anything
3. When stuck for more than 5 minutes, re-read `concept_notes.md` first
4. Run `pytest` often — treat failing tests as feedback, not punishment

### After Each Session

1. Compare your code with `solution/` — note differences, understand why
2. Keep an **agent changelog** (a plain text log of what you changed and why)
3. Write one honest sentence about what confused you — revisit it the next morning

## The Most Important Rule

**Never open `solution/` before genuinely attempting the exercise.** The point is not to produce working code. The point is to build the debugging instinct.

## Capstone

- Pick one option from `11_capstone/`
- You must have: tests, at least one guardrail, a documented failure mode, and a peer review
- A broken agent with honest failure analysis scores higher than a polished demo with no tests

## If You Get Stuck

1. Check `docs/troubleshooting.md`
2. Read the error message carefully — most errors in this course are missing env vars or schema mismatches
3. Ask a peer before the instructor — explaining the problem out loud often solves it
