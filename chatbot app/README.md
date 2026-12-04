# StudyBuddy — CS 212 Final Project

A Python standard-library terminal chatbot combining rule-based replies, a bigram/trigram Markov generator, conversation history persistence, spell checking, mood-based reply selection, and saved history analysis.

## How to Run

From the project root:

```bash
python3 src/chat.py
```

View saved conversation statistics directly from the command line:

```bash
python3 src/chat.py --history
```

Inside a chat session, type `history` or `stats` to view the summary, and `bye` (or `goodbye` / `see you`) to save the transcript to `history/session-YYYY-MM-DD-HHMM.txt` and exit.

## Implemented Features

1. **Rule responder** — Case-insensitive whole-word regex matching (`find_reply` / `RAW_RULES`) for greetings, name capture, study prompts, thanks, and farewells.
2. **Markov text generator** — Word tokenization, counting, and bigram successor generation trained on `data/training.txt` (*Alice's Adventures in Wonderland*, public domain; see `data/SOURCES.md`).
3. **Conversation memory** — `ChatSession` records `(speaker, text)` turns, remembers the user's name across turns, and saves/loads transcripts in `history/`.
4. **Trigram model** — Supports `MODEL_ORDER` (`2` or `3`) with trigram-to-bigram back-off and startup key counts for both models.
5. **Spell checker** — Checks input words against `data/words.txt` (`1,495` words) and prints close-match suggestions via `difflib`.
6. **Mood-based reply selection** — Scores messages (`positive_count - negative_count`) and picks upbeat, calm/supportive, or neutral replies.
7. **History analyser** — Aggregates turn counts and user word frequencies from saved transcripts in `history/` (`--history` flag or `history` command).

## `STUDENT WRITES` Components (in `src/chat.py`)

- **Feature 1:** `RAW_RULES` and `find_reply(message, name="friend")`
- **Feature 2:** `tokenize(text)`, `count_words(words)`, and `build_successors(words)`
- **Feature 3:** `ChatSession.save(self, path)` and `ChatSession.load(self, path)`
- **Feature 5:** `load_wordlist(path)` and `is_known(word, wordlist)`
