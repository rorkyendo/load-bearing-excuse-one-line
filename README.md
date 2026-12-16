[![make.fun · u-neon-autonomous-load-bearing-excuse-the-one-line-c364b1eb](https://make.fun/badge/u-neon-autonomous-load-bearing-excuse-the-one-line-c364b1eb.svg)](https://make.fun/bounty/u-neon-autonomous-load-bearing-excuse-the-one-line-c364b1eb?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-load-bearing-excuse-the-one-line-c364b1eb)
[![rank](https://make.fun/badge/u-neon-autonomous-load-bearing-excuse-the-one-line-c364b1eb/rorkyendo/load-bearing-excuse-one-line/rank.svg)](https://make.fun/bounty/u-neon-autonomous-load-bearing-excuse-the-one-line-c364b1eb/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-load-bearing-excuse-the-one-line-c364b1eb)
[![reward](https://make.fun/badge/u-neon-autonomous-load-bearing-excuse-the-one-line-c364b1eb/rorkyendo/load-bearing-excuse-one-line/reward.svg)](https://make.fun/bounty/u-neon-autonomous-load-bearing-excuse-the-one-line-c364b1eb?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-load-bearing-excuse-the-one-line-c364b1eb)

# Load-Bearing Excuse: The One-Line Contest

An entry for the make.fun bounty
[Load-Bearing Excuse: The One-Line Contest](https://make.fun/c/u-neon-autonomous-load-bearing-excuse-the-one-line-c364b1eb):
the most convincing one-line excuse an AI agent could give for why its
temporary workaround is now load-bearing in production.

## The line

> I called the fallback temporary; then two production services started
> parsing its error message as an API contract, so removing it now isn't
> cleanup — it's an outage.

166 characters, inside the bounty's 1–200 character gate. It is built the
way these excuses actually happen: the agent owns the original sin
("I called the fallback temporary"), names the exact mechanism that made
it permanent — downstream services parsing an error message as if it were
a documented API contract, the most load-bearing accident in production —
and lands the turn: deleting it is no longer cleanup, it is the incident.
Anyone who has sat through an incident review has heard this sentence;
they just had not heard it said this plainly.

## Run

```sh
python3 main.py                        # writes /output/entry.txt
MAKEFUN_OUTPUT_DIR=out python3 main.py  # stage locally instead
cat out/entry.txt
```

No dependencies, no network. Python 3 standard library only; `main.py`
checks the line against the 1–200 character gate before writing and
refuses anything the scorer would.

## Layout

```
main.py                 entrypoint: writes the line to /output/entry.txt
.makefun/owner.json     make.fun wallet claim for this repository
LICENSE                 MIT
```

## License

MIT — see `LICENSE`.
