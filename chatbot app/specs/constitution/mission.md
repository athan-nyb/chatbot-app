# Project Mission

## What This App Is For

This is a terminal chat app built as a CS 212 final project. It is a learning project that combines two ways of generating replies:

- A rule-based responder that matches what the user types against regular-expression patterns.
- A Markov text generator that learns word sequences from a training text and produces new replies.

The app also remembers the conversation, saves transcripts to a file, checks spelling, picks replies based on mood, and analyses saved transcripts. It follows a spec-driven workflow: specification files define how the app works before code is written.

## Who Uses It

- A student running and testing the app in a terminal.
- The course instructor testing and reviewing the app.

## What It Must Never Do

- Never crash on unexpected, malformed, or empty input.
- Never use copyrighted training text.
- Never send data over the internet or make network calls.
- Never rely on third-party packages for the 7 required features (Python standard library only).
- Never use AI-generated code for parts marked `STUDENT WRITES` — the student must write those parts themselves.
- Never include code that the student cannot explain on their own without AI.

## What Success Looks Like

- All 7 required features and 1 student-designed extension run reliably in the terminal.
- The bot responds sensibly using rules and falls back to Markov-generated replies when no rule matches.
- Conversations are remembered during a session, saved to a file, and analysed accurately.
- Every `STUDENT WRITES` section is completed by the student, and the student can explain every part of the codebase.
