# Feature 2: Markov Generator: Requirements

## Behaviour
- Loads a training text from data/training.txt.
- Tokenizes it: lowercase, split on spaces, strip punctuation from both ends of each word, drop empty words.
- Builds a successor map: each key is a tuple of two consecutive words, each value is the list of words that followed that pair (repeats kept).
- Generates a reply of REPLY_WORDS words (one named constant, default 15). It stops early only at a pair with no successors.
- Start: the first pair in the user's message (scanning left to right) that is a key in the map. If there is none, or the message has fewer than 2 words, a random key.
- The reply begins with the starting pair, and the pair counts toward the length.
- Takes an optional seed so output can be repeated in tests.
- Prints at startup how many distinct words and how many keys were found.

## With the rule responder
- Rules run first. Only when no rule matches does the app reply with a Markov sentence.

## Errors
- Training file missing, or fewer than 3 words: print a clear message and continue with rules only. Never crash.

## Student-written parts
- Word cleaning (tokenize), word counting, successor map.
