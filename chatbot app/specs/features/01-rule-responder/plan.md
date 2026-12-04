# Feature 1: Rule Responder — Plan

## Data Structure (`STUDENT WRITES`)

- `BYE_WORDS` and `NAME_WORDS` are shared pattern constants. `BYE_WORDS` is used by both the farewell rule and the input loop's stop check; `NAME_WORDS` is used by the name rule and later (Feature 3) by name memory.
- `RAW_RULES` is a list of `(pattern, reply)` pairs, stored as a list (rather than a dictionary) because item order decides which rule wins.
- `RULES` holds the same `(rule, reply)` pairs with each pattern compiled once using `re.compile` and `re.IGNORECASE`.
- `EMPTY_REPLY` and `FALLBACK` hold the fixed responses for blank input and unmatched messages.

## Why Order Matters

Rules are checked from first to last. If two patterns match the same input, the first rule in the list replies and the rest are never checked:

- `"I'm not ready for my exam"` matches rule 2 and rule 8; rule 2 comes first, so it wins.
- `"hi, how are you"` matches rules 7 and 10; rule 7 comes first, so it wins.
- `"hello, my name is Ada"` matches rules 1 and 10; rule 1 comes first, so it wins.

## Reply Lookup (`STUDENT WRITES`)

The function `find_reply(message, name="friend")` follows three steps:

1. Strip whitespace from `message`; if empty, return `EMPTY_REPLY`.
2. For each `(rule, reply)` in `RULES`, call `rule.search(message)`. On the first match (`found`), return `reply.format(*found.groups(), name=name)`.
3. If no rule matched, return `FALLBACK`.

## Regex Pieces Used

- `\b` — matches a whole-word boundary so partial words (like `hi` in `this`) do not match.
- `(?:a|b)` — groups alternatives without creating a capture group.
- `'?` — matches an optional apostrophe (for contractions like `I'm` or `im`).
- `(\w+)` — captures the user's name so it can be inserted as `{0}` in the reply.

## Input Loop (Built by the Agent)

Read one line at a time from standard input (handling EOF safely without crashing), print the result of `find_reply(...)`, and stop the loop after replying whenever the message matches `BYE_WORDS`.
