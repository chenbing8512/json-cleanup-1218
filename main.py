import os

ENTRY = """// JSON cleanup: keep the first record per id, sort by numeric id.
// Node.js 22, standard library only.
const fs = require("node:fs");

// Read all of stdin and parse the (always valid) JSON array.
const records = JSON.parse(fs.readFileSync(0, "utf8"));

// One pass: keep the first record per id; later duplicates (even with
// different data) are dropped. Records are kept whole, preserving
// every field exactly as parsed.
const firstById = new Map();
for (const record of records) {
  if (!firstById.has(record.id)) {
    firstById.set(record.id, record);
  }
}

// Sort ascending by numeric id. Comparing with < and > (not
// subtracting) stays exact for large safe integers and negatives.
const cleaned = [...firstById.values()].sort((a, b) =>
  a.id < b.id ? -1 : a.id > b.id ? 1 : 0
);

// Exactly the JSON array on stdout; empty input yields "[]".
process.stdout.write(JSON.stringify(cleaned) + "\\n");
"""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
