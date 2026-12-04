# Feature 3: Conversation Memory: Validation

| # | Check | Steps | Expected |
| --- | --- | --- | --- |
| 1 | Turns recorded | say `hello`, the bot replies | 2 turns in order: `user`, then `bot` |
| 2 | File format | save after that chat | the file has `user: hello`, then `bot:` followed by the reply |
| 3 | Round trip | save, then load into a new session | the same turns come back |
| 4 | Colon in message | say `note: buy milk`, save, load | the text comes back as `note: buy milk` |
| 5 | Name unknown | say `thanks` | `Happy to help, friend!` |
| 6 | Name remembered | say `my name is Ada`, then `thanks` | `Happy to help, Ada!` |
| 7 | Bye saves | say `bye` | a new file `history/session-YYYY-MM-DD-HHMM.txt` exists, its path is printed, the app stops |
| 8 | Folder missing | delete `history/`, then say `bye` | the folder is created, no crash |
| 9 | Bad line | add a line with no colon to a saved file, then load | that line is skipped, no crash |
