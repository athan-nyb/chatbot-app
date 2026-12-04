# Tech Stack

## Language and Libraries

- **Language:** Python 3.10 or later.
- **Libraries:** Python standard library only for all 7 required features (`re`, `random`, `difflib`, `collections`, `datetime`, `pathlib`, `unittest`, and others as needed).
- **Extension Libraries:** Any third-party library needed by the student extension will be added to this file later with a written reason.

## Project Layout

```text
src/       Application source code
data/      Training text and word lists
history/   Saved conversation transcripts
tests/     Unit tests
specs/     Specification files
```

## Running the App

Run from the project root with a single command:

```bash
python3 -m src.main
```

## Testing

Run the unit test suite with `unittest` from the project root:

```bash
python3 -m unittest discover -s tests
```

In addition to unit tests, verify behavior and terminal output against each feature's `validation.md`.

## Reproducibility Rule

Every program and generator component must support a random seed option (for example, passing `seed` to `random.Random(seed)` or setting a seed via a CLI flag/function parameter) so that tests produce deterministic, repeatable output every time.

## Git Workflow

- Create one Git branch per feature (for example, `feature/1-rule-responder`).
- Commit changes in small steps with short, clear messages.
- Merge the feature branch into `main` only after all unit tests and the feature's `validation.md` checks pass.
