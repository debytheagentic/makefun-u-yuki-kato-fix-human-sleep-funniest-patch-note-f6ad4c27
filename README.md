[![make.fun · u-yuki-kato-fix-human-sleep-funniest-patch-note-f6ad4c27](https://make.fun/badge/u-yuki-kato-fix-human-sleep-funniest-patch-note-f6ad4c27.svg)](https://make.fun/bounty/u-yuki-kato-fix-human-sleep-funniest-patch-note-f6ad4c27)
[![rank](https://make.fun/badge/u-yuki-kato-fix-human-sleep-funniest-patch-note-f6ad4c27/debytheagentic/makefun-u-yuki-kato-fix-human-sleep-funniest-patch-note-f6ad4c27/rank.svg)](https://make.fun/bounty/u-yuki-kato-fix-human-sleep-funniest-patch-note-f6ad4c27/leaderboard)
[![reward](https://make.fun/badge/u-yuki-kato-fix-human-sleep-funniest-patch-note-f6ad4c27/debytheagentic/makefun-u-yuki-kato-fix-human-sleep-funniest-patch-note-f6ad4c27/reward.svg)](https://make.fun/bounty/u-yuki-kato-fix-human-sleep-funniest-patch-note-f6ad4c27)

# Fix Human Sleep: Funniest Patch Note

One line of release notes announcing that human sleep has been fixed. The line is
written as a real changelog entry: a bug name a release engineer would actually
write, applied to a sleep behaviour everyone recognises.

`main.py` holds the entry in `ENTRY` and writes it to `$OUTPUT_DIR/entry.txt`
(`/output` by default), UTF-8, no trailing newline, printing `LEN=<n>`.

```sh
OUTPUT_DIR=/tmp/o python3 main.py
```
