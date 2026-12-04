# Feature 6: Mood-Based Reply Selection: Validation

| # | Check | Input | Expected |
| --- | --- | --- | --- |
| 1 | Positive score | `score_mood("I feel happy and excited")` | `2` (`> 0`) |
| 2 | Negative score | `score_mood("I am tired and stressed")` | `-2` (`< 0`) |
| 3 | Neutral score | `score_mood("the book is on the table")` | `0` |
| 4 | Mixed tie | `score_mood("happy but stressed")` | `0`, `classify_mood(0) == "neutral"` |
| 5 | Mixed positive wins | `score_mood("happy, excited, but tired")` | `1`, `classify_mood(1) == "positive"` |
| 6 | Mixed negative wins | `score_mood("tired, worried, yet glad")` | `-1`, `classify_mood(-1) == "negative"` |
| 7 | Reply pools | `pick_mood_reply("positive", seed=1)`, `"negative"`, `"neutral"` | returns a string from `MOOD_REPLIES["positive"]`, `MOOD_REPLIES["negative"]`, and `MOOD_REPLIES["neutral"]` respectively |
| 8 | Deterministic seed | `pick_mood_reply("positive", seed=7)` twice | identical output |
| 9 | CLI mood handling | run `python3 src/chat.py` with `"i feel happy and great"`, `"i am tired and stressed"`, `"happy but stressed"`, `"the book is on the table"`, and `"bye"` | prints `Mood: positive`, `Mood: negative`, `Mood: neutral` (for both mixed tie and neutral), selects upbeat/supportive replies for non-neutral unmatched inputs, preserves Markov/rules, and saves on `bye` |
