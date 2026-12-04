# Feature 2: Markov Generator: Validation

| # | Check | Input | Expected |
| --- | --- | --- | --- |
| 1 | Cleaning | `tokenize('The Cat sat.')` | `['the', 'cat', 'sat']` |
| 2 | Odd punctuation | `tokenize('-- “Hello,” she said')` | `['hello', 'she', 'said']` |
| 3 | Apostrophes | `tokenize('Alice’s tea')` | `["alice's", 'tea']` |
| 4 | Counting | `count_words(['a', 'b', 'a'])` | `{'a': 2, 'b': 1}` |
| 5 | Map | `build_successors(['a', 'b', 'a', 'b', 'c'])` | `{('a', 'b'): ['a', 'c'], ('b', 'a'): ['b']}` |
| 6 | Tuple keys | any map | every key is a tuple of 2 strings |
| 7 | Length | seed 1, any message | exactly 15 words unless it hits a dead end |
| 8 | Repeatable | same message and seed, twice | identical output |
| 9 | Start pair | message containing a known pair | reply begins with that pair |
| 10 | First pair wins | message with two known pairs | reply begins with the leftmost one |
| 11 | One word | `hello` | random start, no crash |
| 12 | Dead end | map where the pair has no successors | stops early, no crash |
| 13 | Missing file | rename `training.txt` | clear message, rules still work |
| 14 | Tiny file | a file with 2 words | clear message, rules still work |
| 15 | Startup summary | real training text | distinct words and key counts printed |
| 16 | Rules win | `hello` | the rule reply, not Markov |
| 17 | Unmatched | `purple elephants` | a Markov sentence |
