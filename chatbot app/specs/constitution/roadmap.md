# Project Roadmap

Each feature gets its own Git branch and is merged to `main` when it passes its `validation.md`. Parts marked **STUDENT WRITES** must be written by the student — the agent must never write them.

## Required Features

1. **Rule responder**
   - **What the user sees:** The bot recognises common greetings, questions, and keywords and gives matching scripted replies.
   - **Concepts practised:** Regular expressions, dictionaries.
   - **STUDENT WRITES:** The rule table's data structure and the function that finds a reply.

2. **Markov text generator**
   - **What the user sees:** When no rule matches, the bot generates a new reply learned from a training text.
   - **Concepts practised:** Lists, dictionaries, tuples.
   - **STUDENT WRITES:** The word counting and the building of the successor map.

3. **Conversation memory and saved history**
   - **What the user sees:** The bot remembers earlier turns in the chat and saves or reloads the conversation transcript from a file.
   - **Concepts practised:** Classes, file input and output.
   - **STUDENT WRITES:** The `save()` and `load()` file methods.

4. **Trigram model**
   - **What the user sees:** Generated replies read more naturally by looking at two previous words instead of one.
   - **Concepts practised:** Markov chains with longer keys.
   - **STUDENT WRITES:** None marked.

5. **Spell checker**
   - **What the user sees:** The bot spots misspelled words in user input and suggests or uses close matches from a word list.
   - **Concepts practised:** Sets, string distance.
   - **STUDENT WRITES:** The loading of the word list and the membership check.

6. **Mood-based reply selection**
   - **What the user sees:** The bot tracks the mood of the user's messages and picks replies that fit that mood.
   - **Concepts practised:** Dictionaries, scoring.
   - **STUDENT WRITES:** None marked.

7. **History analyser**
   - **What the user sees:** The user can view word counts and summary statistics from saved conversation transcripts.
   - **Concepts practised:** Reading files, counting words.
   - **STUDENT WRITES:** None marked.

## Extension

After Feature 7 is complete and merged to `main`, I will choose one extension of my own design. The choice is still to be decided.
