# CSV Inspector

A lightweight, dependency-free Python command-line tool for basic CSV quality checks.

## Usage

Requires Python 3.9 or later.

```sh
git clone https://github.com/rojofratm/csv-inspector.git
cd csv-inspector
python csv_inspector.py examples/sample.csv
python -m unittest discover -s tests
```

Use `--delimiter ';'` for semicolon-separated files.

The JSON report includes row and column counts, duplicate rows and headers, malformed row widths and blank cells. Malformed rows are excluded from duplicate and missing-cell counts. Duplicate detection compares exact field values and stores distinct valid rows in memory.

This initial version does not infer data types, detect statistical outliers or validate dates. The example dataset is synthetic.

## License

MIT.
