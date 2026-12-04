# Feature 4: Trigram Model: Validation

| # | Check | Input | Expected |
| --- | --- | --- | --- |
| 1 | Trigram map | `build_ngram_map(['a', 'b', 'a', 'b', 'c'], 3)` | `{('a', 'b', 'a'): ['b'], ('b', 'a', 'b'): ['c']}` |
| 2 | Size 2 matches Feature 2 | `build_ngram_map(['a', 'b', 'a', 'b', 'c'], 2)` | equals `build_successors` on the same list |
| 3 | Keys are tuples | any trigram map | every key has 3 strings |
| 4 | Setting works | `MODEL_ORDER = 2`, then `3` | both give replies |
| 5 | Back-off | a trigram key that is missing | the next word comes from the bigram map |
| 6 | Dead end | neither key found | the reply stops early, no crash |
| 7 | Startup counts | start the app | one line shows the bigram and trigram key counts |
| 8 | Repeatable | same seed, run twice | identical output |
