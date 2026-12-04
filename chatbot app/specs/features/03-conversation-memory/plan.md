# Feature 3: Plan

## Data structures
- turns: a list of dictionaries with the keys speaker and text. A list keeps the order, and named keys are easier to read than positions.
- user_name: a string, or None until the user gives a name.

## Why one turn per line
- Simple to write and to read back line by line.
- Feature 7 can keep only the lines that start with user: .
- Weakness: a message with a line break would split in two (input() never produces one). Timestamps are not stored.

## Methods
- add(speaker, text): append a dictionary with the speaker and the text.
- save(path): open for writing, write speaker + ': ' + text + a newline for each turn.
- load(path): open for reading, strip the newline, partition(': '), and add the turn only if the separator was found. partition cuts at the first colon only.

## Name memory
- NAME_WORDS from Feature 1 is reused, so one pattern defines what counts as giving a name.
- main() sets session.user_name from group 1 and passes name=session.user_name or 'friend' to find_reply.

## Filename
- history/session- plus datetime.now().strftime('%Y-%m-%d-%H%M') plus .txt, with the folder made by os.makedirs('history', exist_ok=True).
