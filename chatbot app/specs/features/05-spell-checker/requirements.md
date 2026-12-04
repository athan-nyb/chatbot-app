# Feature 5: Spell Checker: Requirements

## Behaviour
- Loads known words from `data/words.txt` into a `set` of lowercase words (`WORDLIST_FILE = "data/words.txt"`).
- Prints at startup how many known words were loaded from the word list.
- For each user message, tokenizes the input (using `tokenize`) and checks each word against the known-word set (`is_known`).
- For any unknown word that has a close match in the word list (using `difflib` or a string-distance helper), prints a clear suggestion (for example, `Did you mean: helo -> hello?`) before printing the bot's reply.
- If an unknown word has no close match (such as `xyzqwert`), skips suggesting for that word without crashing.
- Existing Feature 1–4 behaviour (rules, Markov fallback, trigram back-off, `ChatSession` history and `bye` saving) continues to work normally.

## Errors
- Word list file missing or unreadable: print a clear message and continue with spell checking disabled. Never crash.

## Student-written parts
- `load_wordlist(path)` and `is_known(word, wordlist)`.
