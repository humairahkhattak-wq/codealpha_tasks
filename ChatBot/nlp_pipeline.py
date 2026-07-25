"""
NLP Preprocessing Pipeline
===========================
Provides text cleaning utilities for the FAQ Chatbot:
    - Lowercasing & punctuation removal
    - Tokenization
    - Stop-word removal
    - Lemmatization
Automatically downloads required NLTK data on first import.
"""

import re
import string

import nltk
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer
from nltk.tokenize import word_tokenize

# ---------------------------------------------------------------------------
# Auto-download NLTK resources (safe to call multiple times – skips if present)
# ---------------------------------------------------------------------------
_NLTK_RESOURCES = ["punkt_tab", "stopwords", "wordnet"]

for _res in _NLTK_RESOURCES:
    nltk.download(_res, quiet=True)

# ---------------------------------------------------------------------------
# Module-level singletons
# ---------------------------------------------------------------------------
_lemmatizer = WordNetLemmatizer()
_stop_words = set(stopwords.words("english"))


# ---------------------------------------------------------------------------
# Pipeline functions
# ---------------------------------------------------------------------------

def lowercase_and_remove_punctuation(text: str) -> str:
    """Lowercase the input and strip all punctuation characters."""
    text = text.lower()
    # Remove punctuation (keep spaces and alphanumerics)
    text = re.sub(f"[{re.escape(string.punctuation)}]", " ", text)
    # Collapse multiple spaces
    text = re.sub(r"\s+", " ", text).strip()
    return text


def tokenize(text: str) -> list[str]:
    """Tokenize *text* into a list of word tokens."""
    return word_tokenize(text)


def remove_stopwords(tokens: list[str]) -> list[str]:
    """Filter out English stop-words from a token list."""
    return [t for t in tokens if t not in _stop_words]


def lemmatize(tokens: list[str]) -> list[str]:
    """Lemmatize each token using the WordNet lemmatizer."""
    return [_lemmatizer.lemmatize(t) for t in tokens]


def preprocess(text: str) -> str:
    """Run the full preprocessing pipeline and return a cleaned string.

    Steps: lowercase → remove punctuation → tokenize → remove stop-words →
    lemmatize → rejoin.
    """
    if not text or not text.strip():
        return ""
    text = lowercase_and_remove_punctuation(text)
    tokens = tokenize(text)
    tokens = remove_stopwords(tokens)
    tokens = lemmatize(tokens)
    return " ".join(tokens)
