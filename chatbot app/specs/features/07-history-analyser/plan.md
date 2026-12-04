# Feature 7: Plan

## Data structures
- `HISTORY_DIR = "history"`.
- `stats`: a `dict` with keys `sessions`, `user_turns`, `bot_turns`, `total_words`, `unique_words`, `word_counts`, and `top_words` (list of `(word, count)` tuples).

## Functions
- `list_history_files(history_dir=HISTORY_DIR)`: returns sorted paths to `.txt` files inside `history_dir`, or `[]` if `history_dir` does not exist.
- `analyze_history(history_dir=HISTORY_DIR, top_n=5)`:
  1. Calls `list_history_files(history_dir)`.
  2. For each file path, uses `ChatSession().load(path)` to read turns (skipping unreadable files safely).
  3. Increments `user_turns` and `bot_turns`, and collects tokens from every `user` turn using `tokenize(turn["text"])`.
  4. Calls `count_words(user_tokens)` to build `word_counts`.
  5. Sorts `word_counts.items()` by `(-count, word)` to take `top_words[:top_n]` and returns the `stats` dictionary.
- `format_history_summary(stats)`:
  - If `stats["sessions"] == 0`, returns `"No saved conversation history found."`.
  - Otherwise formats a clear multi-line report with session count, user/bot turn counts, total/unique user words, and the top words with counts.

## Integration in `main()`
- If `--history` is passed in `sys.argv`, print `format_history_summary(analyze_history())` and return cleanly.
- Inside the chat loop, if the user's message matches `r"^\s*(?:show\s+)?(?:history|stats)\s*$"` (case-insensitive):
  - Print `format_history_summary(analyze_history())`.
  - Record a single-line bot confirmation in `session` so `ChatSession.save()` continues writing one turn per line.

## Student-written parts
- None marked. Reuses student-written `count_words` and `ChatSession.load`.
