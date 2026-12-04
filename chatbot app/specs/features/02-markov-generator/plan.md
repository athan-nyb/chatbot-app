# Feature 2: Plan

## Data structures
- words: list of cleaned words (order matters, repeats kept).
- counts: dict of word to count, used for the startup summary.
- successors: dict, tuple (w1, w2) to a list of next words. A tuple, because dictionary keys must be unchangeable. Repeats stay in the list so common followers are picked more often.

## Functions
- tokenize(text), count_words(words), build_successors(words) (zip over words, words[1:], words[2:]).
- load_training(path): returns the text, or None with a message if the file is missing or too short.
- make_reply(successors, user_message, length=REPLY_WORDS, seed=None): uses rng = random.Random(seed), a private generator, so seeding never affects other code.

## make_reply steps
1. Tokenize the user's message and scan left to right for the first pair that is a key.
2. If none, rng.choice(list(successors)).
3. Start the reply with that pair. Repeat: choose a successor at random, append it, slide the pair forward.
4. Stop at length words, or when the pair has no successors. Return the words joined by spaces.

## Known limits
- Words joined by -- stay together as one token. Output may not make sense.
