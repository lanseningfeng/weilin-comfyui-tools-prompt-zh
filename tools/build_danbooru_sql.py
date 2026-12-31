import argparse
import csv
from pathlib import Path

FIELDS = ("tag", "category", "aliases", "zh", "count", "notes")
COLUMNS = ("id_index", "tag", "color_id", "translate", "hot", "aliases")


def sql_text(value: str) -> str:
    return value.replace("'", "''")


def load_rows(csv_dir: Path) -> list[dict[str, str]]:
    rows = []
    for path in sorted(csv_dir.glob("*.csv")):
        with path.open(encoding="utf-8-sig", newline="") as f:
            reader = csv.DictReader(f)
            if tuple(reader.fieldnames or ()) != FIELDS:
                raise ValueError(f"unexpected header in {path}: {reader.fieldnames}")
            rows.extend(reader)
    rows.sort(key=lambda r: (-int(r["count"] or 0), r["tag"]))
    return rows


def write_sql(rows: list[dict[str, str]], out_path: Path) -> None:
    out_path.parent.mkdir(parents=True, exist_ok=True)
    template = (
        'INSERT OR REPLACE INTO "danbooru_tag" ("id_index", "tag", "color_id", '
        '"translate", "hot", "aliases") VALUES ({}, \'{}\', {}, \'{}\', {}, \'{}\');\n'
    )
    with out_path.open("w", encoding="utf-8", newline="\n") as f:
        f.write("BEGIN TRANSACTION;\n")
        for index, row in enumerate(rows, start=1):
            f.write(
                template.format(
                    index,
                    sql_text(row["tag"]),
                    int(row["category"]),
                    sql_text(row["zh"]),
                    int(row["count"] or 0),
                    sql_text(row["aliases"]),
                )
            )
        f.write("COMMIT;\n")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--csv-dir", required=True, type=Path)
    parser.add_argument("--date", required=True, help="cloud package date, e.g. 2026_12_26")
    parser.add_argument(
        "--out", default=Path(__file__).resolve().parents[1], type=Path
    )
    args = parser.parse_args()

    rows = load_rows(args.csv_dir)
    out_path = args.out / "danbooru" / args.date / f"danbooru_{args.date}_001.sql"
    write_sql(rows, out_path)
    print(f"wrote {len(rows)} rows -> {out_path}")


if __name__ == "__main__":
    main()
