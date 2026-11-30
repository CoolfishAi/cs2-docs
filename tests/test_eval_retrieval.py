from scripts.eval_retrieval import jointly_coverable, score_top


def test_ranked_keyword_union_does_not_replace_historical_single_hits():
    facts = frozenset(["AK", "M4"])
    matches = [facts, frozenset(["AK"]), frozenset(["M4"])]
    result = score_top([2, 1, 0], matches, facts, eligible={0})
    assert result == {"first_hit_rank": 3, "multi_hit_rank": 2, "evidence_hit_rank": 3}


def test_boundary_credit_requires_full_answer_in_one_eligible_chunk():
    facts = frozenset(["风险", "未成年人"])
    matches = [facts, frozenset(["风险"]), frozenset(["未成年人"])]
    result = score_top([0, 1, 2], matches, facts, eligible={1, 2})
    assert result["first_hit_rank"] == 1
    assert result["evidence_hit_rank"] is None


def test_multi_coverability_respects_k_and_missing_terms():
    matches = [frozenset([word]) for word in "abc"]
    assert not jointly_coverable(matches, frozenset("abc"), 2)
    assert jointly_coverable(matches, frozenset("abc"), 3)
    assert not jointly_coverable(matches, frozenset("abcd"), 5)
