from eval.known_employer import lookup

CONFIG = {"ats_boards": [{"company": "ONENERGY"}, {"company": "Constellation Energy"}], "target_employers": ["QTS"]}
STATE = {"1": {"company": "Scale Microgrid Solutions", "band": "top"}, "2": {"company": "Hanwha Energy USA"}}


def test_spellings_match_and_lookalikes_do_not():
    assert lookup("ON.energy", CONFIG, {}) == "watched: ONENERGY"
    assert "best top" in lookup("Scale Microgrids, Inc.", CONFIG, STATE)
    assert lookup("Hanwha Data Centers", CONFIG, STATE) == "unknown"
    assert lookup("QT", CONFIG, STATE) == "unknown"
