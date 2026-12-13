# -*- coding: utf-8 -*-
"""Recompute weights from mention counts and refresh the weight table in ThoughtChain.md."""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
LEDGER = ROOT / "weights.json"
CHAIN = ROOT / "ThoughtChain.md"
START = "<!-- weights-start -->"
END = "<!-- weights-end -->"


def load():
    return json.loads(LEDGER.read_text(encoding="utf-8"))


def save(data):
    LEDGER.write_text(
        json.dumps(data, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )


def ranked(items):
    total = sum(item["mentions"] for item in items)
    rows = []
    for item in items:
        if item["mentions"] < 0:
            raise SystemExit(f"{item['id']} mentions cannot be negative")
        weight = 0 if total == 0 else item["mentions"] / total
        rows.append((item, weight, total))
    rows.sort(key=lambda row: (-row[0]["mentions"], row[0]["id"]))
    return rows


def render(items):
    rows = ranked(items)
    total = rows[0][2] if rows else 0
    lines = [
        f"Total mentions: {total}. Weight = this row's mentions / total mentions.",
        "",
        "| Order | id | Mentions | Weight | Requirement |",
        "| --- | --- | --- | --- | --- |",
    ]
    for index, (item, weight, total) in enumerate(rows, start=1):
        text = item["text"].replace("|", "\\|")
        lines.append(
            f"| {index} | {item['id']} | {item['mentions']} | {item['mentions']}/{total} = {weight:.4f} | {text} |"
        )
    lines.extend(
        [
            "",
            "| id | Mentions | Basis in the user's words |",
            "| --- | --- | --- |",
        ]
    )
    for item, _weight, _total in rows:
        basis = item.get("basis", "").replace("|", "\\|")
        lines.append(f"| {item['id']} | {item['mentions']} | {basis} |")
    return "\n".join(lines)


def refresh(data):
    text = CHAIN.read_text(encoding="utf-8")
    if START not in text or END not in text:
        raise SystemExit("ThoughtChain.md is missing the weights start or end marker")
    before, _, rest = text.partition(START)
    _, _, after = rest.partition(END)
    block = START + "\n" + render(data["items"]) + "\n" + END
    CHAIN.write_text(before + block + after, encoding="utf-8")


def main(argv):
    data = load()
    if len(argv) == 0:
        refresh(data)
        return
    command = argv[0]
    if command == "add":
        ident = argv[1]
        times = int(argv[2]) if len(argv) > 2 else 1
        found = None
        for item in data["items"]:
            if item["id"] == ident:
                found = item
        if found is None:
            raise SystemExit(f"No such id: {ident}")
        found["mentions"] += times
    elif command == "new":
        text = argv[1]
        times = int(argv[2]) if len(argv) > 2 else 1
        number = 1 + max(int(item["id"][1:]) for item in data["items"])
        data["items"].append(
            {
                "id": f"R{number:02d}",
                "text": text,
                "mentions": times,
                "basis": "Basis not filled in yet",
            }
        )
    else:
        raise SystemExit(
            "Usage: python update_weights.py [add ID count | new requirement count]"
        )
    save(data)
    refresh(data)


if __name__ == "__main__":
    main(sys.argv[1:])
