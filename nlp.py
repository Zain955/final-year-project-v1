"""Turns free text into facts: tokens, stemming, typo correction, negation, numbers."""
import re
from difflib import get_close_matches
from knowledge_base import RULES



def stem(word):
    """Small suffix stemmer: farming, farmers, farms -> farm."""
    for end in ("ing", "ers", "er", "ies", "es", "ed", "s"):
        if word.endswith(end) and len(word) - len(end) >= 3:
            return word[:-len(end)] + ("y" if end == "ies" else "")
    return word


VOCAB = {c[5:] for conds, _ in RULES for c in conds if c.startswith("word:")}
STEMS = {stem(w): w for w in VOCAB}
PHRASES = {"machine learning": "tensorflow", "artificial intelligence": "tensorflow",
           "deep learning": "keras", "web development": "html", "mobile app": "android",
           "data base": "sql", "raspberry pi": "raspberry"}
NEGATORS = {"no", "not", "never", "without", "dont", "cannot", "cant", "hate", "dislike"}
NUMBERS = dict(zip("two three four five six seven eight".split(), range(2, 9)))

def analyse(text):
    text = text.lower().replace("’", "").replace("'", "")
    for phrase, word in PHRASES.items():
        text = text.replace(phrase, word)
    words, ignored = set(), set()
    for clause in re.split(r"[.,;!?]|\bbut\b|\bhowever\b", text):
        negated = False
        for token in re.findall(r"[a-z0-9]+", clause):
            if token in NEGATORS:
                negated = True
                continue
            word = token if token in VOCAB else STEMS.get(stem(token))
            if not word and len(token) > 4:
                word = next(iter(get_close_matches(token, VOCAB, 1, 0.83)), None)
            if word:
                (ignored if negated else words).add(word)
    m = re.search(r"\b([2-8]|" + "|".join(NUMBERS) + r")[ -]*months?", text)
    months = (NUMBERS.get(m[1]) or int(m[1])) if m else None
    level = next((n for n, pat in [(1, r"\b(easy|simple|beginner)\b"), (3, r"\b(hard|advanced|challenging)\b"),
                                   (2, r"\b(medium|moderate|intermediate)\b")] if re.search(pat, text)), None)
    return {"words": words - ignored, "ignored": ignored, "months": months, "level": level}
