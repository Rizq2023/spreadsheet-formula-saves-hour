"""Write the spreadsheet-formula entry text to /output/entry.txt."""

import os

ENTRY = """THE ONE-CELL MONTH-END REPORT (Google Sheets)

Paste in D1, beside raw rows in A:B (A=category, B=amount):
=QUERY(A2:B1000,"select A,count(B),sum(B),avg(B) where A is not null group by A order by sum(B) desc label A 'Category',count(B) 'Rows',sum(B) 'Total',avg(B) 'Average'",0)

Example A:B -> result starting D1:
Rent 900 | Category Rows Total Average
Food 120 | Rent 1 900 900
Food 80  | Food 2 200 100
Bus 25   | Bus 1 25 25

When to use: month-end, when hundreds of raw rows need a sorted per-category report instead of a pivot table or SUMIF/COUNTIF/AVERAGEIF dragged by hand; new rows in A2:B1000 update it alone.

Error checklist:
- Total short: amounts stored as text are skipped; retype as numbers.
- Header shows as a category: start at A2 and keep the trailing ,0.
- 'Food' and 'Food ' split into two rows: trim the labels.
- #VALUE! on paste: your locale wants semicolons outside the quotes.
- Rows past 1000 vanish: widen the range first.
"""


def main() -> None:
    text = ENTRY.strip() + "\n"
    if not 1 <= len(text) <= 1000:
        raise ValueError(f"entry is {len(text)} chars, gate allows 1..1000")
    for part in ("=QUERY(", "When to use:", "Error checklist:"):
        if part not in text:
            raise ValueError(f"entry is missing its {part!r} part")
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    with open(path, encoding="utf-8") as fh:
        written = fh.read()
    if written != text:
        raise IOError("read-back does not match the entry text")
    print(f"wrote {len(written)} chars to {path}")


if __name__ == "__main__":
    main()
