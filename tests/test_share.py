import csv
import json

import pytest

from stardustlab.core.exceptions import ValidationError
from stardustlab.share import Report, markdown_table, to_csv, to_json

ROWS = [{"name": "Vega", "note": "a|b"}]


def test_csv_round_trip(tmp_path):
    path = to_csv(ROWS, tmp_path / "stars.csv")
    with path.open(encoding="utf-8", newline="") as handle:
        assert list(csv.DictReader(handle)) == ROWS


def test_json_round_trip(tmp_path):
    path = to_json(ROWS, tmp_path / "stars.json")
    assert json.loads(path.read_text(encoding="utf-8")) == ROWS


def test_markdown_table_escapes_pipes():
    table = markdown_table(ROWS)
    assert table.splitlines()[0] == "| name | note |"
    assert "a\\|b" in table


@pytest.mark.parametrize("export", [
    markdown_table,
    lambda rows: to_csv(rows, "unused.csv"),
])
def test_empty_rows_raise(export):
    with pytest.raises(ValidationError):
        export([])


def test_report_cites_its_data(tmp_path):
    report = Report("Stars").add_text("Hello")
    report.add_table(ROWS, dataset="bright_stars")
    text = report.save(tmp_path / "report.md").read_text(encoding="utf-8")
    assert text.startswith("# Stars")
    assert "## Data sources" in text
