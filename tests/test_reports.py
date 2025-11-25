from pathlib import Path

import pytest

from main import parse_arguments, read_rows, run
from reports.factory import create_report


@pytest.fixture
def sample_files(tmp_path: Path) -> list[str]:
    source = Path(__file__).parent.parent / "data"
    copied = []
    for filename in ("employees1.csv", "employees2.csv"):
        target = tmp_path / filename
        target.write_bytes((source / filename).read_bytes())
        copied.append(str(target))
    return copied


def test_parse_arguments_accepts_known_report(sample_files):
    args = parse_arguments(["--files", *sample_files, "--report", "performance"])
    assert args.report == "performance"
    assert args.files == sample_files


def test_read_rows_combines_multiple_files(sample_files):
    rows = read_rows(sample_files)
    assert len(rows) == 15  # 9 + 6

    # Ensure DictReader kept headers
    assert set(rows[0].keys()) == {
        "name",
        "position",
        "completed_tasks",
        "performance",
        "skills",
        "team",
        "experience_years",
    }


def test_performance_report_generates_expected_order(sample_files):
    rows = read_rows(sample_files)
    report = create_report("performance")
    result = report.generate(rows)

    # The top result should be Backend Developer with average rounded to 4.83
    assert result[0] == ["Backend Developer", "4.83"]

    positions = [row[0] for row in result]
    assert positions == [
        "Backend Developer",
        "DevOps Engineer",
        "Data Engineer",
        "Fullstack Developer",
        "Data Scientist",
        "Frontend Developer",
        "Mobile Developer",
        "QA Engineer",
    ]


def test_run_renders_tabulated_output(sample_files):
    output = run("performance", sample_files)
    lines = output.splitlines()
    assert lines[0].strip().startswith("position")
    assert "Backend Developer" in output
    assert lines[2].lstrip().startswith("1")
