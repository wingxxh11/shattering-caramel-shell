#!/usr/bin/env python3
import os

RECIPE = (
    "Mix 250g flour:300ml buttermilk,2tsp baking powder,"
    "½tsp soda+salt,2 eggs,40g butter;rest 10min;"
    "fry 80ml@190C,dust top 1tsp sugar,flip at bubbles—"
    "shattering caramel shell,custardy centre;maple butter."
)

OUTPUT_PATH = "/output/entry.txt"


def write_entry() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(RECIPE + "\n")


def validate() -> None:
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        content = f.read()
    lines = content.splitlines()
    assert len(lines) == 1, "entry must be a single line"
    line = lines[0]
    assert 1 <= len(line) <= 200, "entry length must be between 1 and 200 chars"
    assert any(ch.isdigit() for ch in line), "entry must contain a digit"
    assert "caramel shell" in line, "entry must contain 'caramel shell'"
    assert "bubbles" in line, "entry must contain 'bubbles'"
    assert "190C" in line, "entry must contain '190C'"
    assert "10min" in line, "entry must contain '10min'"
    assert "salt" in line, "entry must contain 'salt'"
    assert "maple butter" in line, "entry must contain 'maple butter'"
    assert "buttermilk" in line, "entry must contain 'buttermilk'"
    assert line.count(".") == 1, "entry must contain exactly one period"
    assert line.endswith("."), "entry must end with a period"


def main() -> None:
    write_entry()
    validate()


if __name__ == "__main__":
    main()
