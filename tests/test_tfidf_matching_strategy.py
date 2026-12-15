
from strategies.tfidf_matching_strategy import TfidfMatchingStrategy


# TEST 1: Strategy returns one score for one job.
def test_calculate_similarity_one_job():
    strategy = TfidfMatchingStrategy()

    scores = strategy.calculate_similarity(
        "Python developer",
        ["Python software engineer"]
    )

    assert len(scores) == 1
    assert scores[0] > 0


# TEST 2: Strategy returns scores for multiple jobs.
def test_calculate_similarity_multiple_jobs():
    strategy = TfidfMatchingStrategy()

    scores = strategy.calculate_similarity(
        "Python developer",
        [
            "Python software engineer",
            "Database administrator SQL"
        ]
    )

    assert len(scores) == 2


# TEST 3: Identical text produces a perfect similarity score.
def test_calculate_similarity_identical_text():
    strategy = TfidfMatchingStrategy()

    scores = strategy.calculate_similarity(
        "Python developer",
        ["Python developer"]
    )

    assert abs(scores[0] - 1.0) < 0.000001


# TEST 4: Unrelated text produces a zero similarity score.
def test_calculate_similarity_unrelated_text():
    strategy = TfidfMatchingStrategy()

    scores = strategy.calculate_similarity(
        "Python developer",
        ["Cooking recipes and baking bread"]
    )

    assert scores[0] == 0.0


# TEST 5: Strategy returns scores between zero and one.
def test_calculate_similarity_score_range():
    strategy = TfidfMatchingStrategy()

    scores = strategy.calculate_similarity(
        "Python SQL developer",
        [
            "Python software engineer",
            "SQL database administrator",
            "Cooking and baking"
        ]
    )

    assert all(0.0 <= score <= 1.0 for score in scores)
