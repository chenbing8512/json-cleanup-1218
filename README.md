# JSON Cleanup Sprint

Entry for the make.fun bounty [JSON Cleanup Sprint: One Program, Perfect Output](https://make.fun/competitions/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88).

![make.fun](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88.svg)
![rank](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/chenbing8512/json-cleanup-1218/rank.svg)
![reward](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/chenbing8512/json-cleanup-1218/reward.svg)

`main.py` writes one text to `/output/entry.txt`: a Node.js 22 standard-library
program that reads a JSON array of objects from stdin, keeps the first record
per `id` (one pass with a `Map`, records kept whole so every field is
preserved), sorts survivors by ascending numeric `id` (exact `<`/`>`
comparison, so negatives and large safe integers order numerically), and
writes exactly the resulting JSON array to stdout. Empty input yields `[]`.

## License

MIT

Entered in [u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88) on make.fun.
