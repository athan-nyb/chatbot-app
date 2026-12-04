# CS 212 Final Project: Chat App
# Student: Athan
# Help received: Claude helped draft the code and specs
# Tools used: Antigravity, Claude
# Extension: to be decided

import datetime
import difflib
import os
import random
import re
import string
import sys

BYE_WORDS = r"\b(?:bye|goodbye|see you)\b"
NAME_WORDS = r"\b(?:my name is|call me) (\w+)"

RAW_RULES = [
    (NAME_WORDS, "Nice to meet you, {0}. Ready to study?"),
    (r"\bi(?:'?m| am) not ready\b", "No problem. Let's start with something small."),
    (r"\bi(?:'?m| am) ready\b", "Great, let's get started!"),
    (r"\bthank(?:s| you)\b", "Happy to help, {name}!"),
    (BYE_WORDS, "Good luck with your studies, {name}. Bye!"),
    (r"\b(?:who|what) are you\b|\byour name\b",
     "I'm StudyBuddy, a small chat bot that keeps you company while you study."),
    (r"\bhow are you\b", "Doing well, thanks for asking!"),
    (r"\b(?:exam|test|quiz)\b", "Big tests feel smaller in small chunks. Which topic first?"),
    (r"\bhelp\b", "Tell me what you're studying, or how you feel about it."),
    (r"\b(?:hey|hi|hello)\b", "Hi {name}! What are we studying today?"),
]

RULES = []
for pattern, reply in RAW_RULES:
    RULES.append((re.compile(pattern, re.IGNORECASE), reply))

EMPTY_REPLY = "Say something and I will reply."
FALLBACK = "Hmm, I'm not sure about that yet."


def find_reply(message, name="friend"):
    message = message.strip()
    if not message:
        return EMPTY_REPLY
    for rule, reply in RULES:
        found = rule.search(message)
        if found:
            return reply.format(*found.groups(), name=name)
    return FALLBACK

PUNCT = string.punctuation + "“”—–…"
REPLY_WORDS = 15
MODEL_ORDER = 3
CORPUS_FILE = "data/training.txt"


def tokenize(text):
    text = text.lower().replace("’", "'").replace("‘", "'")
    tokens = [raw.strip(PUNCT) for raw in text.split()]
    return [token for token in tokens if token]


def count_words(words):
    counts = {}
    for word in words:
        counts[word] = counts.get(word, 0) + 1
    return counts


def build_successors(words):
    successors = {}
    for first, second, third in zip(words, words[1:], words[2:]):
        successors.setdefault((first, second), []).append(third)
    return successors


def build_ngram_map(words, size):
    ngrams = {}
    for i in range(len(words) - size):
        key = tuple(words[i:i + size])
        ngrams.setdefault(key, []).append(words[i + size])
    return ngrams


def next_word(history, models, order, rng):
    for size in range(order, 1, -1):
        if len(history) < size:
            continue
        key = tuple(history[-size:])
        choices = models.get(size, {}).get(key)
        if choices:
            return rng.choice(choices)
    return None


def load_training(path):
    try:
        with open(path, encoding="utf-8") as file:
            text = file.read()
    except FileNotFoundError:
        print(f"Training file not found: {path}")
        return None
    except OSError as err:
        print(f"Could not read training file {path}: {err}")
        return None
    if len(tokenize(text)) < 3:
        print(f"Training file has fewer than 3 words: {path}")
        return None
    return text


def make_reply(models, user_message, length=REPLY_WORDS, order=None, seed=None):
    if order is None:
        order = MODEL_ORDER
    bigrams = models.get(2, {}) if isinstance(models, dict) else {}
    if not bigrams or length <= 0:
        return ""
    rng = random.Random(seed)
    tokens = tokenize(user_message)
    start = None
    for first, second in zip(tokens, tokens[1:]):
        if (first, second) in bigrams:
            start = (first, second)
            break
    if start is None:
        start = rng.choice(list(bigrams))
    words = list(start[:length])
    while len(words) < length:
        word = next_word(words, models, order, rng)
        if word is None:
            break
        words.append(word)
    return " ".join(words)


class ChatSession:
    def __init__(self, user_name="friend"):
        self.turns = []
        self.user_name = user_name

    def add(self, speaker, text):
        self.turns.append({"speaker": speaker, "text": text})

    def save(self, path):
        parent = os.path.dirname(path)
        if parent:
            os.makedirs(parent, exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            for turn in self.turns:
                f.write(f"{turn['speaker']}: {turn['text']}\n")

    def load(self, path):
        loaded_turns = []
        with open(path, "r", encoding="utf-8") as f:
            for raw_line in f:
                line = raw_line.rstrip("\r\n")
                if not line:
                    continue
                speaker, sep, text = line.partition(": ")
                if not sep:
                    continue
                loaded_turns.append({"speaker": speaker, "text": text})
        self.turns = loaded_turns
        return self.turns


WORDLIST_FILE = "data/words.txt"


def load_wordlist(path):
    try:
        with open(path, "r", encoding="utf-8") as f:
            return {line.strip().lower() for line in f if line.strip()}
    except OSError:
        return set()


def is_known(word, wordlist):
    return word.lower() in wordlist


def suggest_word(word, wordlist):
    if not wordlist or not word:
        return None
    matches = difflib.get_close_matches(word.lower(), wordlist, n=1, cutoff=0.6)
    return matches[0] if matches else None


def check_spelling(message, wordlist):
    if not wordlist:
        return []
    suggestions = []
    seen = set()
    for token in tokenize(message):
        if token in seen:
            continue
        seen.add(token)
        if not is_known(token, wordlist):
            suggestion = suggest_word(token, wordlist)
            if suggestion is not None:
                suggestions.append((token, suggestion))
    return suggestions


POSITIVE_WORDS = {
    "awesome", "better", "calm", "confident", "excited", "fun", "glad",
    "good", "great", "happy", "love", "nice", "proud", "ready", "well",
}

NEGATIVE_WORDS = {
    "anxious", "awful", "bad", "confused", "frustrated", "hard", "hate",
    "nervous", "overwhelmed", "sad", "stressed", "stuck", "tired", "upset",
    "worried",
}

MOOD_REPLIES = {
    "positive": [
        "Love the energy! Keep that momentum going.",
        "Sounds like you're in a great headspace—let's keep tackling it!",
        "That upbeat focus is going to carry you far today.",
    ],
    "negative": [
        "Take a slow breath—one small step at a time is plenty.",
        "It's okay to feel worn down. Want to pick one tiny piece to focus on?",
        "Be gentle with yourself today; steady progress beats rushing.",
    ],
    "neutral": [
        "Got it. What would you like to work on next?",
        "I'm right here with you—tell me what's on your study list.",
        "Sounds steady. Let's take the next step whenever you're ready.",
    ],
}


def score_mood(message):
    tokens = tokenize(message)
    positive_count = sum(1 for word in tokens if word in POSITIVE_WORDS)
    negative_count = sum(1 for word in tokens if word in NEGATIVE_WORDS)
    return positive_count - negative_count


def classify_mood(score):
    if score > 0:
        return "positive"
    if score < 0:
        return "negative"
    return "neutral"


def pick_mood_reply(mood, seed=None):
    pool = MOOD_REPLIES.get(mood, MOOD_REPLIES["neutral"])
    return random.Random(seed).choice(pool)


HISTORY_DIR = "history"
HISTORY_CMD = re.compile(r"^\s*(?:show\s+)?(?:history|stats)\s*$", re.IGNORECASE)


def list_history_files(history_dir=HISTORY_DIR):
    if not os.path.isdir(history_dir):
        return []
    return [
        os.path.join(history_dir, name)
        for name in sorted(os.listdir(history_dir))
        if name.endswith(".txt") and os.path.isfile(os.path.join(history_dir, name))
    ]


def analyze_history(history_dir=HISTORY_DIR, top_n=5):
    files = list_history_files(history_dir)
    sessions = 0
    user_turns = 0
    bot_turns = 0
    user_tokens = []

    for path in files:
        session = ChatSession()
        try:
            turns = session.load(path)
        except OSError:
            continue
        sessions += 1
        for turn in turns:
            if turn["speaker"] == "user":
                user_turns += 1
                user_tokens.extend(tokenize(turn["text"]))
            elif turn["speaker"] == "bot":
                bot_turns += 1

    word_counts = count_words(user_tokens)
    top_words = sorted(word_counts.items(), key=lambda item: (-item[1], item[0]))[:top_n]
    return {
        "sessions": sessions,
        "user_turns": user_turns,
        "bot_turns": bot_turns,
        "total_words": sum(word_counts.values()),
        "unique_words": len(word_counts),
        "word_counts": word_counts,
        "top_words": top_words,
    }


def format_history_summary(stats):
    if stats["sessions"] == 0:
        return "No saved conversation history found."
    lines = [
        f"History summary ({stats['sessions']} session(s)):",
        f"- Turns: {stats['user_turns']} user, {stats['bot_turns']} bot",
        f"- User words: {stats['total_words']} total, {stats['unique_words']} distinct",
    ]
    if stats["top_words"]:
        top_text = ", ".join(f"{word} ({count})" for word, count in stats["top_words"])
        lines.append(f"- Top user words: {top_text}")
    else:
        lines.append("- Top user words: none")
    return "\n".join(lines)


def main():
    """Run the StudyBuddy terminal chat loop."""
    if "--history" in sys.argv[1:]:
        print(format_history_summary(analyze_history()))
        return
    text = load_training(CORPUS_FILE)
    if text is not None:
        words = tokenize(text)
        counts = count_words(words)
        models = {
            2: build_successors(words),
            3: build_ngram_map(words, 3),
        }
        print(
            f"Loaded {len(counts)} distinct words, "
            f"{len(models[2])} bigram keys, and {len(models[3])} trigram keys."
        )
    else:
        models = None

    wordlist = load_wordlist(WORDLIST_FILE)
    if wordlist:
        print(f"Loaded {len(wordlist)} known words from {WORDLIST_FILE}.")
    else:
        print(f"Word list missing or empty: {WORDLIST_FILE}. Spell checking disabled.")

    session = ChatSession()
    print("Welcome to StudyBuddy! Type 'bye' to exit.")
    while True:
        try:
            line = input("You: ")
        except (EOFError, KeyboardInterrupt):
            print()
            break
        name_match = re.search(NAME_WORDS, line, re.IGNORECASE)
        if name_match:
            session.user_name = name_match.group(1)
        if wordlist:
            suggestions = check_spelling(line, wordlist)
            if suggestions:
                formatted = ", ".join(f"{word} -> {match}" for word, match in suggestions)
                print(f"Did you mean: {formatted}?")
        session.add("user", line)
        mood_score = score_mood(line)
        mood = classify_mood(mood_score)
        score_text = f"+{mood_score}" if mood_score > 0 else str(mood_score)
        print(f"Mood: {mood} (score: {score_text})")
        if HISTORY_CMD.match(line):
            print(format_history_summary(analyze_history()))
            reply = "Here is your saved conversation history summary."
        else:
            reply = find_reply(line, name=session.user_name or "friend")
            if reply == FALLBACK:
                if mood != "neutral":
                    reply = pick_mood_reply(mood)
                elif models is not None:
                    reply = make_reply(models, line)
                else:
                    reply = pick_mood_reply("neutral")
        session.add("bot", reply)
        print(f"Buddy: {reply}")
        if re.search(BYE_WORDS, line, re.IGNORECASE):
            os.makedirs("history", exist_ok=True)
            timestamp = datetime.datetime.now().strftime("%Y-%m-%d-%H%M")
            history_path = os.path.join("history", f"session-{timestamp}.txt")
            session.save(history_path)
            print(f"Saved conversation to {history_path}")
            break


if __name__ == "__main__":
    main()

