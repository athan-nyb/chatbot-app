# Feature 5: Plan

## Data structures
- `WORDLIST_FILE = "data/words.txt"`.
- `wordlist`: a `set` of stripped, non-empty lowercase strings loaded from `data/words.txt`. Using a `set` makes word lookup fast on every message, or `None` when the file cannot be loaded.

## Functions
- `load_wordlist(path)` (**STUDENT WRITES**): opens `path` with UTF-8 encoding, strips each line, lowercases it, keeps non-empty words in a `set`, and returns the `set`. If the file is missing or unreadable, prints a clear message and returns `None`.
- `is_known(word, wordlist)` (**STUDENT WRITES**): returns `True` if `word.lower()` is in `wordlist`, otherwise `False`.
- `suggest_word(word, wordlist)`: uses `difflib.get_close_matches(word.lower(), wordlist, n=1, cutoff=0.6)` and returns the top match, or `None` if no match meets the cutoff.
- `check_spelling(message, wordlist)`: tokenizes `message` with `tokenize(message)`, checks each unique token with `is_known(token, wordlist)`, calls `suggest_word` for unknown words, and returns a list of `(word, suggestion)` pairs where `suggestion` is not `None`.

## Integration in `main()`
- At startup, call `wordlist = load_wordlist(WORDLIST_FILE)` and if loaded, print the number of words in `wordlist`.
- Inside the chat loop, if `wordlist` is loaded, call `suggestions = check_spelling(line, wordlist)`. If `suggestions` is non-empty, print the suggestions clearly (for example, `Did you mean: studdy -> study?`) before generating and printing `Buddy: ...`.

## Known limits
- Words missing from `data/words.txt` (including proper names such as `Athan`) may trigger a close-match suggestion if a similar word exists in the dictionary.
- Suggestions do not automatically rewrite the message passed to `find_reply` or `make_reply` unless extended later.
