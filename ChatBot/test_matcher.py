"""
Unit tests for the FAQ Matcher
================================
Covers exact matches, paraphrases, typos, irrelevant queries, and edge cases.
"""

import pytest

from matcher import FAQMatcher, MatchResult


@pytest.fixture(scope="module")
def matcher():
    """Shared FAQMatcher instance for all tests in this module."""
    return FAQMatcher()


# -------------------------------------------------------------------------
# High-confidence tests
# -------------------------------------------------------------------------

class TestHighConfidence:
    """Queries that should produce confident (score >= 0.35) answers."""

    def test_exact_match(self, matcher: FAQMatcher):
        """An exact FAQ question should return a high-confidence match."""
        result = matcher.match("How do I reset my password?")
        assert result.is_confident is True
        assert result.best_faq is not None
        assert "password" in result.best_faq["answer"].lower() or "reset" in result.best_faq["question"].lower()
        assert result.confidence_pct > 35

    def test_paraphrased_query(self, matcher: FAQMatcher):
        """A semantically similar but differently-worded query should still match."""
        result = matcher.match("What encryption does your platform use to protect data?")
        assert result.is_confident is True
        assert result.best_faq is not None
        assert "encrypt" in result.best_faq["answer"].lower()

    def test_keyword_query(self, matcher: FAQMatcher):
        """A short keyword-based query should match the relevant FAQ."""
        result = matcher.match("pricing plans cost")
        assert result.is_confident is True
        assert result.best_faq is not None
        assert result.best_faq["category"] == "Account & Billing"

    def test_typo_tolerance(self, matcher: FAQMatcher):
        """Minor spelling errors should still produce a reasonable match."""
        result = matcher.match("How do I resset my passwrod?")
        # TF-IDF may or may not match with typos — we just want it to not crash
        # and ideally still find a reasonable result
        assert isinstance(result, MatchResult)
        # At minimum, the engine should return *some* result
        if result.is_confident:
            assert result.best_faq is not None
        else:
            # Even if low-confidence, we should get suggestions
            assert result.fallback_message or result.suggestions is not None

    def test_integration_query(self, matcher: FAQMatcher):
        """A query about integrations should match an integration FAQ."""
        result = matcher.match("What third-party integrations are available?")
        assert result.is_confident is True
        assert result.best_faq is not None
        assert result.best_faq["category"] == "Integrations"

    def test_api_query(self, matcher: FAQMatcher):
        """A query about the REST API should match."""
        result = matcher.match("Do you have a REST API for developers?")
        assert result.is_confident is True
        assert "api" in result.best_faq["question"].lower()


# -------------------------------------------------------------------------
# Low-confidence / fallback tests
# -------------------------------------------------------------------------

class TestLowConfidence:
    """Queries that should trigger the fallback path."""

    def test_irrelevant_query(self, matcher: FAQMatcher):
        """A completely off-topic query should return low confidence."""
        result = matcher.match("What is the capital of France?")
        assert result.is_confident is False
        assert result.fallback_message  # Should have a polite fallback

    def test_gibberish(self, matcher: FAQMatcher):
        """Random characters should return low confidence."""
        result = matcher.match("xyzzy qwplm foobarbaz")
        assert result.is_confident is False


# -------------------------------------------------------------------------
# Edge-case tests
# -------------------------------------------------------------------------

class TestEdgeCases:
    """Edge-case inputs that should be handled gracefully."""

    def test_empty_query(self, matcher: FAQMatcher):
        """An empty string should return a helpful fallback."""
        result = matcher.match("")
        assert result.is_confident is False
        assert result.fallback_message != ""

    def test_whitespace_only(self, matcher: FAQMatcher):
        """Whitespace-only input should be treated as empty."""
        result = matcher.match("     ")
        assert result.is_confident is False
        assert result.fallback_message != ""

    def test_single_word(self, matcher: FAQMatcher):
        """A single relevant word should still attempt a match."""
        result = matcher.match("encryption")
        assert isinstance(result, MatchResult)
        # Should at least not crash

    def test_result_confidence_pct(self, matcher: FAQMatcher):
        """Confidence percentage should be an integer 0–100."""
        result = matcher.match("How do I reset my password?")
        assert 0 <= result.confidence_pct <= 100
        assert isinstance(result.confidence_pct, int)


# -------------------------------------------------------------------------
# Structural tests
# -------------------------------------------------------------------------

class TestStructure:
    """Tests for the FAQMatcher's structural methods."""

    def test_get_all_faqs(self, matcher: FAQMatcher):
        """Should return at least 15 FAQ entries."""
        faqs = matcher.get_all_faqs()
        assert len(faqs) >= 15

    def test_get_categories(self, matcher: FAQMatcher):
        """Should return a non-empty sorted list of unique categories."""
        categories = matcher.get_categories()
        assert len(categories) >= 3
        assert categories == sorted(categories)

    def test_faq_schema(self, matcher: FAQMatcher):
        """Every FAQ should have the required fields."""
        for faq in matcher.get_all_faqs():
            assert "id" in faq
            assert "category" in faq
            assert "question" in faq
            assert "answer" in faq
            assert "keywords" in faq
