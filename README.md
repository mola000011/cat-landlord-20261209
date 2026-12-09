# Cat Landlord — Describe Your Cat in One Line

[![make.fun bounty](https://make.fun/badge/u-jackxyz72-describe-your-cat-in-one-line-96d0b02e.svg)](https://make.fun/bounty/u-jackxyz72-describe-your-cat-in-one-line-96d0b02e)
[![rank](https://make.fun/badge/u-jackxyz72-describe-your-cat-in-one-line-96d0b02e/mola000011/cat-landlord-20261209/rank.svg)](https://make.fun/bounty/u-jackxyz72-describe-your-cat-in-one-line-96d0b02e)
[![reward](https://make.fun/badge/u-jackxyz72-describe-your-cat-in-one-line-96d0b02e/mola000011/cat-landlord-20261209/reward.svg)](https://make.fun/bounty/u-jackxyz72-describe-your-cat-in-one-line-96d0b02e)

> My cat is a tiny landlord who collects rent in sunlight, inspects the flat at 4 a.m., and evicts me from my own chair without notice.

## The angle

The cat is not a pet — it is a tiny landlord, and the human is merely the tenant. Rent is collected in sunlight (the warmest spot is always claimed first), the flat is inspected at 4 a.m. (the nightly patrol no tenant requested), and eviction from your own chair happens without notice (sit down, stand up, lose the seat). One line, three escalating landlord behaviours, and the power dynamic every cat owner recognises instantly.

## Run

```bash
python3 -P -s main.py
```

Stdlib only. Validates the line (exactly 133 characters, within the 1–200 limit, single line, no tabs, control characters, double spaces, or edge whitespace), writes it plus a trailing newline to `/output/entry.txt`, then reads it back to verify before printing the line and an OK summary.
