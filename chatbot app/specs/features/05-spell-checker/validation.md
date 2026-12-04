# Feature 5: Spell Checker: Validation

| # | Check | Input | Expected |
| --- | --- | --- | --- |
| 1 | Load word list | `load_wordlist("data/words.txt")` | returns a `set` of `1495` lowercase strings containing `"study"`, `"hello"`, `"alice"` |
| 2 | Known word check | `is_known("study", wordlist)` and `is_known("STUDY", wordlist)` | `True` for both |
| 3 | Unknown word check | `is_known("studdy", wordlist)` | `False` |
| 4 | Close match | `suggest_word("studdy", wordlist)` and `suggest_word("helo", wordlist)` | `"study"` and `"hello"` |
| 5 | No close match | `suggest_word("xyzqwert", wordlist)` | `None`, no crash |
| 6 | Check message | `check_spelling("helo exm", wordlist)` | `[("helo", "hello"), ("exm", "exam")]` |
| 7 | All known words | `check_spelling("hello study", wordlist)` | `[]` |
| 8 | Missing file | `load_wordlist("data/missing.txt")` | prints clear message, returns `None`, app still runs rules and Markov without crashing |
| 9 | CLI suggestion | run `python3 src/chat.py`, enter `studdy`, then `bye` | prints loaded word count at startup, prints a suggestion pairing `studdy` with `study`, replies, and exits cleanly |
