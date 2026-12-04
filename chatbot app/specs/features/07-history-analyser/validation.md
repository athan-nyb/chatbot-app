# Feature 7: History Analyser: Validation

| # | Check | Input | Expected |
| --- | --- | --- | --- |
| 1 | Empty or missing folder | `analyze_history("missing_dir")` | `sessions == 0`, `user_turns == 0`, `word_counts == {}`, no crash |
| 2 | Empty summary text | `format_history_summary(analyze_history("missing_dir"))` | `"No saved conversation history found."` |
| 3 | Single session stats | folder with 1 file (`user: hello study`, `bot: Hi!`, `user: study`) | `sessions == 1`, `user_turns == 2`, `bot_turns == 1`, `total_words == 3`, `unique_words == 2` |
| 4 | Word counts & top words | same folder as check 3 | `word_counts == {"hello": 1, "study": 2}`, `top_words[0] == ("study", 2)` |
| 5 | Multi-file aggregation | folder with 2 transcript files | `sessions == 2` and combined turn and word counts across both files |
| 6 | User-only word counting | transcript with `bot: elephant elephant` and `user: hello` | `"elephant"` is not in `word_counts`; only `"hello"` is counted |
| 7 | CLI `--history` flag | run `python3 src/chat.py --history` | prints summary statistics from `history/` and exits with code `0` |
| 8 | In-chat `history` command | run `python3 src/chat.py`, enter `history`, then `bye` | prints summary statistics without breaking `ChatSession` or `bye` save |
