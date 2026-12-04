# Feature 4: Trigram Model: Requirements

## Behaviour
- The generator can use keys of three consecutive words (a trigram) as well as keys of two (a bigram).
- A setting MODEL_ORDER chooses the model: 2 for bigram only, 3 for trigram with back-off. Both produce replies.
- With order 3, if the trigram key has no successors, the generator falls back to the bigram key for that step. If that has none either, the reply stops early.
- The starting pair still comes from the user's message or a random bigram, as in Feature 2.
- At startup the app prints the number of keys in the bigram model and in the trigram model.
- A seed still makes the output repeatable.
