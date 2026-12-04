# Feature 1: Rule Responder — Validation

| # | Input | Expected output |
| --- | --- | --- |
| 1 | `HELLO` | `"Hi friend! What are we studying today?"` |
| 2 | `this is fun` | `"Hmm, I'm not sure about that yet."` (no false greeting) |
| 3 | `my name is Ada` | `"Nice to meet you, Ada. Ready to study?"` |
| 4 | `call me Kojo` | `"Nice to meet you, Kojo. Ready to study?"` |
| 5 | `I'm ready` | `"Great, let's get started!"` |
| 6 | `im not ready` | `"No problem. Let's start with something small."` |
| 7 | `I am ready` | `"Great, let's get started!"` |
| 8 | `I'm not ready for my exam` | `"No problem. Let's start with something small."` (order test) |
| 9 | `I'm ready for the test` | `"Great, let's get started!"` (order test) |
| 10 | `hi, how are you` | `"Doing well, thanks for asking!"` (order test) |
| 11 | `hello, my name is Ada` | `"Nice to meet you, Ada. Ready to study?"` (order test) |
| 12 | `thank you` | `"Happy to help, friend!"` |
| 13 | `ok see you` | `"Good luck with your studies, friend. Bye!"` then the app stops |
| 14 | `what's your name` | `"I'm StudyBuddy, a small chat bot that keeps you company while you study."` |
| 15 | `exam tomorrow` | `"Big tests feel smaller in small chunks. Which topic first?"` |
| 16 | `help` | `"Tell me what you're studying, or how you feel about it."` |
| 17 | `purple elephants` | `"Hmm, I'm not sure about that yet."` |
| 18 | `!!!???` | `"Hmm, I'm not sure about that yet."` |
| 19 | (empty line or only spaces) | `"Say something and I will reply."` |
| 20 | `Ctrl+C` or `Ctrl+D` | exits cleanly, no error trace |
| 21 | `find_reply('bye', name='Ada')` | `"Good luck with your studies, Ada. Bye!"` |
