import unittest

from scripts.retrieval import FUSION, Tfidf, grams, hybrid_ranking


class HybridRetrievalTests(unittest.TestCase):
    def test_character_bigrams_fold_case_and_whitespace_and_preserve_codepoints(self):
        self.assertEqual(grams("A \t B\n中🎮"), {"ab": 1, "b中": 1, "中🎮": 1})
        self.assertEqual(grams("烟"), {})

    def test_lexical_cosine_matches_original_tie_order(self):
        index = Tfidf([{"title": "", "text": text} for text in ("A B", "AB", "中文")])
        self.assertEqual(index.rank("aB"), [(1, 1.0), (0, 1.0), (2, 0.0)])

    def test_fusion_uses_both_ranks_and_retains_dense_only_candidates(self):
        dense = [(0, 0.9), (1, 0.85), (2, 0.75)]
        lexical = [(2, 1.0), (1, 0.9), (0, 0.0)]
        c = FUSION["rank_constant"]
        result = hybrid_ranking(dense, lexical)
        self.assertEqual([i for i, _ in result], [2, 1, 0])
        self.assertAlmostEqual(result[0][1], 1 / (c + 3) + 1 / (c + 1))
        self.assertAlmostEqual(result[2][1], 1 / (c + 1))

    def test_exact_fusion_ties_and_zero_lexical_overlap_follow_dense_order(self):
        dense = [(1, 0.8), (0, 0.7)]
        for lexical in ([(0, 1), (1, 0.9)], [(0, 0), (1, 0)]):
            self.assertEqual([i for i, _ in hybrid_ranking(dense, lexical)], [1, 0])
