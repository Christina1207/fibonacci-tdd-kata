import pytest

from fibonacci_tdd_kata.cli import build_parser, main


def test_parser_accepts_single_number():
    args = build_parser().parse_args(["10"])

    assert args.n == 10


def test_parser_accepts_range():
    args = build_parser().parse_args(["--start", "1", "--end", "5"])

    assert args.start == 1
    assert args.end == 5


def test_main_prints_single_value(monkeypatch, capsys):
    monkeypatch.setattr("sys.argv", ["fibonacci-kata", "10"])

    main()

    assert capsys.readouterr().out.strip() == "55"


def test_main_prints_range(monkeypatch, capsys):
    monkeypatch.setattr(
        "sys.argv",
        ["fibonacci-kata", "--start", "0", "--end", "5"],
    )

    main()

    lines = capsys.readouterr().out.strip().splitlines()
    assert lines == ["0", "1", "1", "2", "3", "5"]


def test_main_range_takes_precedence(monkeypatch, capsys):
    monkeypatch.setattr(
        "sys.argv",
        ["fibonacci-kata", "10", "--start", "0", "--end", "3"],
    )

    main()

    lines = capsys.readouterr().out.strip().splitlines()
    assert lines == ["0", "1", "1", "2"]


def test_main_requires_an_argument(monkeypatch):
    monkeypatch.setattr("sys.argv", ["fibonacci-kata"])

    with pytest.raises(SystemExit):
        main()


@pytest.mark.parametrize(
    "argv",
    [
        ["fibonacci-kata", "--start", "0"],
        ["fibonacci-kata", "--end", "5"],
        ["fibonacci-kata", "-1"],
        ["fibonacci-kata", "--start", "-1", "--end", "5"],
        ["fibonacci-kata", "--start", "5", "--end", "2"],
    ],
)
def test_main_rejects_invalid_arguments(monkeypatch, argv):
    monkeypatch.setattr("sys.argv", argv)

    with pytest.raises(SystemExit):
        main()
