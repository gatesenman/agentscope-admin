"""Guards for leftover server helpers not covered by open PRs."""

from __future__ import annotations

import unittest

from app.knowledge.pipeline import embed, tokenize
from app.knowledge.qa import _parse_pairs
from app.observability.trace import _percentile
from app.publish.models import PublishedApp
from app.publish.router import _origin_allowed


class LeftoverGuardsTest(unittest.TestCase):
    def test_tokenize_cjk_bigrams_only_for_adjacent_characters(self) -> None:
        toks = tokenize("中foo文")
        self.assertIn("中", toks)
        self.assertIn("文", toks)
        self.assertIn("foo", toks)
        self.assertNotIn("中文", toks)
        self.assertIn("中文", tokenize("中文"))

    def test_embed_rejects_non_positive_dimension(self) -> None:
        vec = embed("hello", dim=0)
        self.assertEqual(len(vec), 256)
        self.assertAlmostEqual(sum(v * v for v in vec), 1.0, places=4)

if __name__ == "__main__":
    unittest.main()
