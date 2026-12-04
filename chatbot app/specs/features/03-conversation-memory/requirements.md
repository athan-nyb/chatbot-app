# Feature 3: Conversation Memory: Requirements

## Behaviour
- A ChatSession class keeps the transcript as a list of turns. Each turn has a speaker (user or bot) and the text.
- Every user message and every bot reply is added to the transcript.
- When the user says their name (my name is X, or call me X), the session remembers it and later replies use it. Until then replies use friend.
- save(path) writes one turn per line in the form user: hello.
- load(path) reads such a file back into a session. A line without a colon and space is skipped.
- When the user says bye (the same whole-word check as Feature 1), the session is saved to history/session-YYYY-MM-DD-HHMM.txt, the path is printed, and the app stops.
- The history folder is created if it does not exist.

## Student-written parts
- save and load.
