# Feature 7: History Analyser: Requirements

## Behaviour
- Reads saved conversation transcript files (`.txt`) from `history/` using `ChatSession.load`.
- Keeps `user` turns (lines starting with `user: `) for user word analysis while also counting total `user` and `bot` turns across saved transcripts.
- Reuses `tokenize` and `count_words` to compute word frequencies across saved user messages.
- Computes summary statistics:
  - Number of saved transcript files (`sessions`)
  - Number of `user` turns and `bot` turns
  - Total user words and distinct user words
  - Top N most frequent user words (ordered by highest count first, then alphabetically for ties)
- Lets the user view the summary in the terminal either by typing `history` or `stats` (with optional `show `) during chat, or by running `python3 src/chat.py --history`.
- Preserves all Feature 1–6 behaviour (rules, Markov/trigram fallback, `ChatSession` save/load, spell checker, and mood-based reply selection).

## Errors
- If `history/` does not exist or contains no `.txt` files, prints a clear message (for example, `No saved conversation history found.`) and never crashes.
- Unreadable or empty transcript files are handled safely without crashing.

## Student-written parts
- None marked.
