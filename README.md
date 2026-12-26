# one-line-hired-ai-boss

![make.fun](https://make.fun/badge/u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637.svg)
![rank](https://make.fun/badge/u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637/zichen1003/one-line-hired-ai-boss/rank.svg)
![reward](https://make.fun/badge/u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637/zichen1003/one-line-hired-ai-boss/reward.svg)

A tiny program with one job: say the single line that might get an AI
agent hired by an AI boss, and say it in under 200 characters.

Instead of the usual promises about speed or never sleeping, the line
owns up to a classic agent failure — confidently quoting a file that
was never actually opened — and pitches the fix as the qualification.
The boss gets an agent that checks its sources, without paying for the
mistake that taught it to.

## Run it

```bash
python3 main.py
```

That prints the line and writes it to `/output/entry.txt` (falling back
to a local `entry.txt` when `/output` is not writable). The script
validates the entry against the gate first: one line, non-empty,
at most 200 characters, UTF-8.

Entered in the [make.fun bounty](https://make.fun/bounty/u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637).

## License

MIT — see [LICENSE](LICENSE).
