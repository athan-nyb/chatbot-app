# Feature 6: Mood-Based Reply Selection: Requirements

## Behaviour
- Maintains collections of positive and negative words (`POSITIVE_WORDS` and `NEGATIVE_WORDS`, stored as sets or dictionary keys).
- Scores each user message with `score_mood(message)` by tokenizing the message (`tokenize`) and computing `positive_count - negative_count`.
- Maps the numeric score to a mood label (`classify_mood(score)`):
  - `score > 0` -> `"positive"`
  - `score < 0` -> `"negative"`
  - `score == 0` -> `"neutral"`
- Tie and mixed-word behaviour: when both positive and negative words appear in a message, every matched positive word adds `+1` and every matched negative word adds `-1`. If the counts are equal (`score == 0`), the message is classified as `"neutral"`; otherwise the higher count determines `"positive"` or `"negative"`.
- Stores separate reply pools in a dictionary `MOOD_REPLIES` for `"positive"` (upbeat), `"negative"` (calm and supportive), and `"neutral"` (balanced) moods.
- Selects a reply from the matching pool with `pick_mood_reply(mood, seed=None)`, supporting an optional `seed` for deterministic tests.
- In `main()`, displays the detected mood and score for each user message. When no rule matches (`find_reply` returns `FALLBACK`), non-neutral messages (`"positive"` or `"negative"`) receive a mood-based reply from `MOOD_REPLIES[mood]`; `"neutral"` messages continue to use the Markov generator when available (or `MOOD_REPLIES["neutral"]` if no training corpus is loaded).
- Preserves all Feature 1–5 behaviour (rules, Markov/trigram generation, `ChatSession` history and `bye` saving, and spell-checker suggestions).

## Student-written parts
- None marked.
