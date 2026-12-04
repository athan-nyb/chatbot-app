# Feature 4: Plan

## Data structures
- models: a dict {2: bigram map, 3: trigram map}. models[2] is the result of my build_successors, and models[3] comes from build_ngram_map(words, 3).
- Keys are tuples of 2 or 3 words, and values are lists of next words with repeats kept.

## Functions
- build_ngram_map(words, size): for each position i, the key is tuple(words[i:i+size]) and the successor is words[i+size].
- next_word(history, models, order, rng): for size from order down to 2, look up tuple(history[-size:]). If it is found, return rng.choice of its successors. If no size works, return None (dead end).
- make_reply takes the models dict instead of one map and uses next_word for every step after the starting pair.

## Trade-off to explain
- A longer key means more distinct keys, so more memory, but each choice sees more context, so the text is more coherent and copies the original more.
- The back-off loop keeps long keys from causing too many dead ends.
- Key counts for my training text: not measured until I run the app and write them down.
