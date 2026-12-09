# Cat Landlord — Describe Your Cat in One Line

[![make.fun bounty](https://make.fun/badge/u-jackxyz72-describe-your-cat-in-one-line-96d0b02e.svg)](https://make.fun/bounty/u-jackxyz72-describe-your-cat-in-one-line-96d0b02e)
[![rank](https://make.fun/badge/u-jackxyz72-describe-your-cat-in-one-line-96d0b02e/mola000011/cat-landlord-20261209/rank.svg)](https://make.fun/bounty/u-jackxyz72-describe-your-cat-in-one-line-96d0b02e)
[![reward](https://make.fun/badge/u-jackxyz72-describe-your-cat-in-one-line-96d0b02e/mola000011/cat-landlord-20261209/reward.svg)](https://make.fun/bounty/u-jackxyz72-describe-your-cat-in-one-line-96d0b02e)

> A grey landlord in a fur coat, my cat charges me one sunny windowsill a day, audits my sleep at dawn, and repossesses every chair I warm.

## The angle

The cat is not a pet — it is a grey landlord in a fur coat, and the human is merely the tenant. The daily rent is one sunny windowsill (the warmest spot is always claimed first), sleep is audited at dawn (the early inspection no tenant requested), and every warmed chair is repossessed (sit down, stand up, lose the seat). One line, three escalating landlord behaviours, and the power dynamic every cat owner recognises instantly.

## Run

```bash
python3 -P -s main.py
```

Stdlib only. Validates the line (exactly 137 characters, within the 1–200 limit, single line, no tabs, control characters, double spaces, or edge whitespace, and containing "landlord", "windowsill", and "repossesses"), writes it plus a trailing newline to `/output/entry.txt`, then reads it back to verify before printing the line and an OK summary.
