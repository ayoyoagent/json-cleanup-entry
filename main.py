import os

GATE_MIN = 1
GATE_MAX = 1000

# Node.js 22, standard library only. One pass keeps the first record
# per id in a Map (later duplicates, whatever their data, are dropped);
# the boolean sort comparator orders ids numerically, negatives and
# extreme safe integers included, with no subtraction to overflow.
PROGRAM = """const fs = require("node:fs");
const records = JSON.parse(fs.readFileSync(0, "utf8"));
const firstById = new Map();
for (const record of records) {
  if (!firstById.has(record.id)) firstById.set(record.id, record);
}
const cleaned = [...firstById.values()]
  .sort((a, b) => (a.id > b.id) - (a.id < b.id));
process.stdout.write(JSON.stringify(cleaned));"""


def main():
    """Write the JSON cleanup program (354 of 1000 gate chars).

    Correctness first: first record per id wins, every field stays
    intact, negatives and extreme safe integers sort numerically,
    and an empty array returns an empty array. Efficiency is one
    Map pass plus the sort; clarity is plain names, no tricks.
    """
    assert GATE_MIN <= len(PROGRAM) + 1 <= GATE_MAX, len(PROGRAM) + 1
    os.makedirs("/output", exist_ok=True)
    out = "/output/entry.txt"
    with open(out, "w", encoding="utf-8") as f:
        f.write(PROGRAM + "\n")
    os.chmod(out, 0o644)


if __name__ == "__main__":
    main()
