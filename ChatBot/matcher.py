"""
Intent & Similarity Engine
============================
Uses TF-IDF + cosine similarity to match user queries against the FAQ
knowledge base.  Returns high-confidence answers or polite fallback
suggestions based on a configurable threshold.
"""

from __future__ import annotations

import json
import os
from dataclasses import dataclass, field
from pathlib import Path

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from nlp_pipeline import preprocess

# ---------------------------------------------------------------------------
# Data classes
# ---------------------------------------------------------------------------

@dataclass
class MatchResult:
    """Encapsulates the outcome of a FAQ matching attempt."""
    is_confident: bool
    best_score: float = 0.0
    best_faq: dict | None = None          # The matched FAQ item
    suggestions: list[dict] = field(default_factory=list)  # Top-N fallback suggestions
    fallback_message: str = ""

    @property
    def confidence_pct(self) -> int:
        """Return the best score as an integer percentage (0–100)."""
        return int(round(self.best_score * 100))


# ---------------------------------------------------------------------------
# FAQMatcher
# ---------------------------------------------------------------------------

_DEFAULT_FAQ_PATH = os.path.join(os.path.dirname(__file__), "data", "faqs.json")
_CONFIDENCE_THRESHOLD = 0.35


class FAQMatcher:
    """Loads the FAQ corpus, builds a TF-IDF matrix, and exposes a
    ``match(query)`` method for real-time similarity lookup."""

    def __init__(self, faq_path: str = _DEFAULT_FAQ_PATH, threshold: float = _CONFIDENCE_THRESHOLD):
        self.threshold = threshold
        self.faqs: list[dict] = self._load_faqs(faq_path)
        self._corpus: list[str] = []      # Preprocessed FAQ texts
        self._vectorizer = TfidfVectorizer()
        self._tfidf_matrix = None
        self._build_index()

    # ------------------------------------------------------------------
    # Internal helpers
    # ------------------------------------------------------------------

    @staticmethod
    def _load_faqs(path: str) -> list[dict]:
        """Load FAQ entries from a JSON file."""
        with open(path, "r", encoding="utf-8") as fh:
            return json.load(fh)

    def _build_index(self) -> None:
        """Preprocess every FAQ and fit the TF-IDF vectorizer."""
        for faq in self.faqs:
            # Combine question + keywords for richer representation
            combined = faq["question"] + " " + " ".join(faq.get("keywords", []))
            self._corpus.append(preprocess(combined))
        self._tfidf_matrix = self._vectorizer.fit_transform(self._corpus)

    # ------------------------------------------------------------------
    # Public API
    # ------------------------------------------------------------------

    def match(self, query: str) -> MatchResult:
        """Match *query* against the FAQ corpus.

        Returns a ``MatchResult`` with either the best matching FAQ
        (high confidence) or the top 3 suggestions (low confidence).
        """
        if not query or not query.strip():
            return MatchResult(
                is_confident=False,
                fallback_message="It looks like you didn't type anything. Please enter a question and I'll do my best to help!",
            )

        cleaned = preprocess(query)
        if not cleaned:
            return MatchResult(
                is_confident=False,
                fallback_message="I couldn't understand your query. Could you rephrase it?",
            )

        query_vec = self._vectorizer.transform([cleaned])
        scores = cosine_similarity(query_vec, self._tfidf_matrix).flatten()

        # Rank FAQ indices by descending score
        ranked_indices = scores.argsort()[::-1]
        best_idx = ranked_indices[0]
        best_score = float(scores[best_idx])

        if best_score >= self.threshold:
            return MatchResult(
                is_confident=True,
                best_score=best_score,
                best_faq=self.faqs[best_idx],
            )

        # Low-confidence fallback — suggest top 3
        top_n = 3
        suggestions = []
        for idx in ranked_indices[:top_n]:
            if scores[idx] > 0:
                suggestions.append(self.faqs[idx])

        return MatchResult(
            is_confident=False,
            best_score=best_score,
            suggestions=suggestions,
            fallback_message="I'm not completely sure about that. Here are some related topics that might help:",
        )

    def get_all_faqs(self) -> list[dict]:
        """Return the raw FAQ list (useful for the sidebar)."""
        return self.faqs

    def get_categories(self) -> list[str]:
        """Return a sorted list of unique FAQ categories."""
        return sorted({faq["category"] for faq in self.faqs})
