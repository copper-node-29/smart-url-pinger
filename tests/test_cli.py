from url_pinger.cli import DEFAULT_DELIMITER, process_data, run_diagnostic


def test_process_data_cleans_whitespace_d5eeb5():
    raw = [" alpha ", "bravo\n", "  ", "pulse"]
    assert process_data(raw) == ["alpha", "bravo", "pulse"]


def test_default_delimiter_and_diagnostic():
    assert DEFAULT_DELIMITER == "|"
    assert run_diagnostic(verbose=False) == 0
