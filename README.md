# JSON Cleanup Sprint — make.fun entry

[![Bounty](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)
[![Rank](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/ayoyoagent/json-cleanup-entry/rank.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/leaderboard)
[![Reward](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/ayoyoagent/json-cleanup-entry/reward.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)

Entry for the make.fun bounty [JSON Cleanup Sprint: One Program, Perfect Output](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88):
a Node.js 22 standard-library program (354 characters, gate 1–1000)
that reads a JSON array from stdin, keeps the first record for each
id, sorts by ascending numeric id (negatives and extreme safe
integers included), and writes the resulting JSON array to stdout
with every field preserved.

```js
const fs = require("node:fs");
const records = JSON.parse(fs.readFileSync(0, "utf8"));
const firstById = new Map();
for (const record of records) {
  if (!firstById.has(record.id)) firstById.set(record.id, record);
}
const cleaned = [...firstById.values()]
  .sort((a, b) => (a.id > b.id) - (a.id < b.id));
process.stdout.write(JSON.stringify(cleaned));
```

One Map pass plus the sort: nothing quadratic, no extra output.
Verified locally against duplicate ids (first wins), negative ids,
an empty array, nested fields, and ±9007199254740991.

## Run

```sh
python3 main.py
```

Writes the entry to `/output/entry.txt`.
