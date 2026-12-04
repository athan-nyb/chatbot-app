# Feature 1: Rule Responder — Requirements

**StudyBuddy** is a rule-based chat bot that runs in the terminal.

## Behaviour

- The app reads one line of user input at a time and prints a reply.
- It stops after replying to any message containing the whole word or phrase `bye`, `goodbye`, or `see you` (in any case).
- Pattern matching ignores letter case and matches whole words only, so `"this"` never triggers `"hi"`.
- Rules are checked from top to bottom; the first matching rule wins.
- Replies may include `<name>`, the user's stored name. Until the user shares a name, `<name>` defaults to `"friend"`.

## Rules

| # | Pattern (case-insensitive, whole words) | Reply |
| --- | --- | --- |
| 1 | `my name is X` / `call me X` | `Nice to meet you, X. Ready to study?` *(also saves `X` as `<name>`)* |
| 2 | `I'm not ready` / `im not ready` / `I am not ready` | `No problem. Let's start with something small.` |
| 3 | `I'm ready` / `im ready` / `I am ready` | `Great, let's get started!` |
| 4 | `thanks` / `thank you` | `Happy to help, <name>!` |
| 5 | `bye` / `goodbye` / `see you` | `Good luck with your studies, <name>. Bye!` |
| 6 | `who are you` / `what are you` / `your name` | `I'm StudyBuddy, a small chat bot that keeps you company while you study.` |
| 7 | `how are you` | `Doing well, thanks for asking!` |
| 8 | `exam` / `test` / `quiz` | `Big tests feel smaller in small chunks. Which topic first?` |
| 9 | `help` | `Tell me what you're studying, or how you feel about it.` |
| 10 | `hey` / `hi` / `hello` | `Hi <name>! What are we studying today?` |

## Special Cases

- **No rule matches:** Print `Hmm, I'm not sure about that yet.`
- **Empty input or only spaces:** Print `Say something and I will reply.`
- **Unexpected input:** Symbols, numbers, extra punctuation, or end-of-input (EOF) must never crash the app.

## Student-Written Parts

The student must write the following parts themselves (`STUDENT WRITES`):

- The rule table data structure.
- The function that searches the rules and finds the matching reply.
