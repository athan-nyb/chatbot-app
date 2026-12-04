# Feature 6: Plan

## Data structures
- `POSITIVE_WORDS`: a `set` of lowercase positive words (for example `good`, `great`, `happy`, `excited`, `confident`, `calm`, `better`, `proud`, `awesome`, `glad`, `love`, `fun`, `ready`).
- `NEGATIVE_WORDS`: a `set` of lowercase negative words (for example `bad`, `sad`, `tired`, `stressed`, `worried`, `hard`, `hate`, `anxious`, `confused`, `stuck`, `overwhelmed`, `upset`, `frustrated`, `awful`, `nervous`).
- `MOOD_REPLIES`: a `dict` mapping `"positive"`, `"negative"`, and `"neutral"` to non-empty lists of reply strings:
  - `"positive"`: upbeat, encouraging study replies.
  - `"negative"`: calm, supportive replies.
  - `"neutral"`: steady, neutral replies.

## Functions
- `score_mood(message)`: tokenizes `message` using `tokenize(message)`, counts tokens in `POSITIVE_WORDS` and `NEGATIVE_WORDS`, and returns `positive_count - negative_count`.
- `classify_mood(score)`: returns `"positive"` if `score > 0`, `"negative"` if `score < 0`, and `"neutral"` if `score == 0`.
- `pick_mood_reply(mood, seed=None)`: looks up `MOOD_REPLIES.get(mood, MOOD_REPLIES["neutral"])` and picks one reply using `random.Random(seed).choice(pool)`.

## Integration in `main()`
- On each user turn (after spell checking and recording `"user"` in `session`):
  1. Compute `mood_score = score_mood(line)` and `mood = classify_mood(mood_score)`.
  2. Print the detected mood and score (for example, `Mood: positive (score: +2)` or `Mood: neutral (score: 0)`).
  3. Run `reply = find_reply(line, name=session.user_name or "friend")`.
  4. If `reply == FALLBACK`:
     - If `mood != "neutral"`, set `reply = pick_mood_reply(mood)`.
     - Else if `models is not None`, set `reply = make_reply(models, line)`.
     - Else set `reply = pick_mood_reply("neutral")`.
  5. Record `"bot"` in `session` and print `Buddy: {reply}`.

## Trade-offs / Known limits
- Word-level scoring does not understand negation such as `"not happy"` (which scores `+1` unless `"not"` is handled separately).
- Positive and negative words that also match a Feature 1 rule (such as `"ready"`) still receive the Feature 1 rule reply, while still showing the detected mood line.
