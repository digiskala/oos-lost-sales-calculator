# OOS Lost Sales Calculator

A free, open-source estimator of what an out-of-stock (OOS) period costs a
marketplace listing. Open `index.html` in any browser — no build step, works
offline. The same logic is available as a Python module (`oos.py`).

This is the open-source version of the hosted tool:
**[OOS Lost Sales Calculator on digiskala.com](https://digiskala.com/oos-lost-sales-calculator/)**

## Questions and formulas

### How do you calculate lost sales from being out of stock?
Lost units = average daily units sold × out-of-stock days.
Lost GMV = lost units × selling price.
Lost contribution = lost GMV × contribution margin % ÷ 100.

### What is lost GMV vs lost contribution?
Lost GMV is the revenue that would have been booked. Lost contribution is the
share of that revenue you would have kept at your margin — the closer measure
of the actual profit impact. Both are estimates: they assume demand would have
continued at your normal daily rate.

### What daily units figure should I use?
Use the listing's normal in-stock daily sales rate over a recent, comparable
period — not a sale-day spike and not a period that already included stockouts.
If sales are seasonal, use the rate for the season in which the stockout
happened.

### Does an OOS period cost anything beyond the lost sales?
It can: a listing that is unavailable may also lose search visibility and
sales velocity that take time to rebuild after restocking, so the direct
lost-sales estimate here is best treated as a floor, not the full cost.

## Worked example

Price ₹499, average 20 units/day, 7 days out of stock, 25% margin:

- Lost units = 20 × 7 = **140 units**
- Lost GMV = 140 × ₹499 = **₹69,860**
- Lost contribution = ₹69,860 × 25% = **₹17,465**
- Each extra OOS day costs ₹9,980 GMV / ₹2,495 contribution at this rate.

## Usage

- **Browser:** open `index.html`, enter your numbers, press Calculate — or use
  the hosted [OOS Lost Sales Calculator](https://digiskala.com/oos-lost-sales-calculator/).
- **Python:** `from oos import calculate_oos_loss`.
- **Tests:** `python3 -m unittest` (also runs under `python3 -m pytest`).

## About

Built by [DigiSkala](https://digiskala.com), an ecommerce and marketplace
growth agency in Noida, India, helping brands stay in stock and grow on
Amazon, Flipkart and quick-commerce platforms.

## Licence

MIT — see [LICENSE](LICENSE). Copyright (c) 2026 DigiSkala.
