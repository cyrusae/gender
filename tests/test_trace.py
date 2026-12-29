import json

import pytest

from gbleed import trace


@pytest.fixture
def repo(tmp_path, monkeypatch):
    """A tiny paper with one JSON and one CSV result file."""
    monkeypatch.chdir(tmp_path)
    trace._json.cache_clear()
    trace._csv.cache_clear()
    (tmp_path / "r.json").write_text(json.dumps({"a": {"passed": 28, "of": 35}, "ok": False}))
    (tmp_path / "r.csv").write_text(
        "model,layer,cos,null\nm8,1,-0.34,0.2\nm8,2,-0.56,0.2\nm14,1,1.2,0.1\nm14,2,0.05,0.1\n"
    )
    return tmp_path


def _run(repo, text, rows, complete=True):
    (repo / "paper.md").write_text(text)
    body = f'skip = ["§[0-9.]+"]\n[[doc]]\nname="p"\npath="paper.md"\ncomplete={str(complete).lower()}\n'
    for quote, values in rows:
        body += (
            f"[[row]]\ndoc='p'\nquote='''{quote}'''\nfile='r.json'\nvalues={json.dumps(values)}\n"
        )
    (repo / "n.toml").write_text(body)
    checks, _ = trace.run(list_path=repo / "n.toml")
    return [c.status for c in checks]


ROW = ("passes at {} of {} layers", ["a::passed", "a::of"])


def test_right_numbers_match(repo):
    assert _run(repo, "It passes at 28 of 35\nlayers (§3.2).", [ROW]) == ["match", "match"]


def test_planted_wrong_number_is_caught(repo):
    assert _run(repo, "It passes at 27 of 35 layers.", [ROW]) == ["MISMATCH", "match"]


def test_edited_repeated_and_unlisted_numbers_are_reported(repo):
    assert _run(repo, "It passed in 28 layers.", [ROW]) == ["QUOTE NOT FOUND", "UNTRACED"]
    twice = "passes at 28 of 35 layers, passes at 28 of 35 layers"
    assert _run(repo, twice, [ROW], complete=False) == ["QUOTE REPEATED"]
    assert _run(repo, "It passes at 28 of 35 layers, N 91.", [ROW])[-1] == "UNTRACED"


def test_a_missing_file_or_key_is_never_a_match(repo):
    rows = [("{} and {}", ["gone.json > a", "a::typo"])]
    assert _run(repo, "28 and 35", rows) == ["NOT CHECKED", "NOT CHECKED"]


@pytest.mark.parametrize(
    ("printed", "value", "same"),
    [
        ("+0.020", 0.0203, True),
        ("0.020", 0.0206, False),
        ("−0.34", -0.336, True),
        ("0.34", -0.34, False),  # the sign counts
        ("1,234", 1234, True),
        ("passes", "Passes", True),
        ("28", "", False),
    ],
)
def test_agrees_to_the_printed_precision(printed, value, same):
    assert trace.agrees(printed, value) is same


def test_csv_lookups(repo):
    assert trace.lookup("r.csv > count | model=m14, |cos| <= 1, cos < null") == 1
    assert trace.lookup("r.csv > min cos | model=m8") == -0.56
    assert trace.lookup("r.csv > cos | model=m8, layer=1") == "-0.34"
    with pytest.raises(trace.LookupFailed):  # rows that disagree aren't silently picked from
        trace.lookup("r.csv > cos | model=m8")
    with pytest.raises(trace.LookupFailed):
        trace.lookup("r.csv > count | modle=m8")


def test_words_from_true_false(repo):
    assert trace.lookup("ok ? passes : fails", "r.json") == "fails"
    assert trace.lookup("a::nothing else 0", "r.json") == "0"
