import pytest
from log_analyzer.core import analyze_lines

def test_counts_levels_and_search():
    report = analyze_lines(["INFO started\n", "WARNING slow\n", "ERROR failed\n"], "slow")
    assert report["total_lines"] == 3
    assert report["levels"] == {"ERROR": 1, "INFO": 1, "WARN": 1}
    assert report["matches"][0]["line"] == 2

def test_match_limit():
    report = analyze_lines(["ERROR a", "ERROR b"], "ERROR", max_matches=1)
    assert len(report["matches"]) == 1
    assert report["total_lines"] == 2

def test_reject_negative_match_limit():
    with pytest.raises(ValueError):
        analyze_lines([], max_matches=-1)
