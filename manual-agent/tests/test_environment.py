from agent.environment import (
    NOT_FOUND,
    list_narrative_patterns,
    lookup_narrative_pattern,
    normalize_name,
)


def test_lookup_existing_pattern():
    result = lookup_narrative_pattern("time-cave")
    assert result.startswith("time-cave: ")
    assert "печера часу" in result


def test_lookup_normalization():
    assert normalize_name(" Branch_And Bottleneck ") == "branch-and-bottleneck"
    result = lookup_narrative_pattern(" Branch_And Bottleneck ")
    assert result.startswith("branch-and-bottleneck: ")
    assert "вузьке горлечко" in result


def test_lookup_unknown_pattern():
    result = lookup_narrative_pattern("fractal-drama")
    assert result.startswith(NOT_FOUND)


def test_list_narrative_patterns():
    listed = list_narrative_patterns()
    assert "branch-and-bottleneck" in listed
    assert "storylets" in listed
