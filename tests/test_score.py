import pytest
from hsrank import Score, evaluate, score


def test_second_hit_and_cutoff():
    assert score(["x", "a", "b"], ["a", "b"], k=2) == Score(2, 1, 1, 0.5, 0.5, 0.5)


def test_duplicate_consumes_slot():
    assert score(["a", "a", "b"], ["a", "a", "b"], k=2) == Score(2, 1, 1, 0.5, 0.5, 1)


def test_short_list():
    assert score(["a"], ["a"], k=4).precision == 0.25


def test_macro_average_and_missing_query():
    result = evaluate({"q": ["b", "a"]}, {"q": ["a", "x"], "empty": ["z"]}, k=2)
    assert result == Score(2, 2, 0.5, 0.25, 0.25, 0.25)


def test_stream_only_consumes_k():
    it = iter(["a", "b"])
    assert score(it, {"a"}, k=1).hit_rate == 1
    assert next(it) == "b"


@pytest.mark.parametrize("k", [0, -1, True, 1.5])
def test_bad_k(k):
    with pytest.raises(ValueError):
        score([], ["a"], k=k)


@pytest.mark.parametrize(
    ("found", "labels"),
    [("a", ["a"]), (["a"], "a"), ([""], ["a"]), ([], []), ({"a"}, ["a"])],
)
def test_bad_data(found, labels):
    with pytest.raises((ValueError, TypeError)):
        score(found, labels)


def test_missing_labels():
    with pytest.raises(ValueError, match="Missing labels"):
        evaluate({"x": []}, {"y": ["a"]})
    with pytest.raises(ValueError):
        evaluate({}, {})
