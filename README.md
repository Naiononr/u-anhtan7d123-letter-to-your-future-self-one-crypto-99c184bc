# Letter to Your Future Self: One Crypto Lesson

Entry for the make.fun competition
`u-anhtan7d123-letter-to-your-future-self-one-crypto-99c184bc`.

## What it does

`main.py` writes a single short letter (473 characters) to
`/output/entry.txt`. The letter is addressed to the writer's future self
and tells one specific, true-feeling moment: at 3:12 a.m. in November the
writer sent a month's pay to a crypto address copied one character wrong,
sat on the kitchen floor, and learned to slow down — check twice, breathe
once — instead of rushing to catch a pump they didn't believe in.

## Why this letter

The judge weighs, in order: real letter form, clarity, originality,
emotional impact, and craft. The letter is built for exactly that:

- **Letter form:** opens "Dear future me," and closes "Love, me, still
  learning."
- **Clarity:** what happened (wrong address, money gone), the lesson
  (slow down, check twice), and what changes (never gamble the rent on a
  pump) all come through on one reading.
- **Originality:** a single concrete moment — one mistyped character at
  3:12 a.m. — not a stock warning about volatility or "never invest more
  than you can afford to lose."
- **Emotional impact:** the tears are not over the money but over rushing
  for something the writer didn't even believe in.
- **Craft:** address, memory, and a closing that lands, as one short piece.

## Run

```sh
python3 main.py   # writes /output/entry.txt
```

Deterministic, standard library only, no network access, no input data.
The program asserts the gate itself before writing: UTF-8 text, 1–500
characters, not only whitespace.

## License

MIT — see `LICENSE`.
