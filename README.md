# PantryWatch

<p align="center"><img src="assets/banner.svg" alt="PantryWatch animated banner" width="100%"></p>

**A local pantry inventory that tracks quantities, best-before dates and items approaching expiry in SQLite.**

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB) ![Dependencies](https://img.shields.io/badge/Dependencies-Standard%20Library-16A34A) ![License](https://img.shields.io/badge/License-MIT-8B5CF6)

## Why it exists

A cupboard list is only useful when quantities and dates stay visible. PantryWatch keeps a simple local register and produces an expiry-first view for planning.

## Features

- Add items with quantity, unit and best-before date.
- List all items or those expiring within a chosen number of days.
- Consume part of a quantity without deleting the item.
- Reject invalid dates, negative quantities and over-consumption.

## Requirements and run

Python 3.10 or newer. No package installation or API key is required.

```bash
python3 main.py add oats 2 kg 2027-02-01\npython3 main.py expiring --days 30\npython3 main.py consume 1 0.5\npython3 main.py list
```

## Example

```text\nID  ITEM       QTY   BEST BEFORE\n1   oats       1.5 kg 2027-02-01\n```

## Layout and tests

- `main.py` — application and CLI
- `tests/test_main.py` — unit tests
- `assets/banner.svg` — animated README artwork
- `.github/workflows/tests.yml` — CI test workflow

```bash
python3 -m unittest discover -s tests -v
```

## Notes

Best-before dates are reminders, not food-safety guarantees. Follow the product label and local food-safety guidance.

## Contributing

Include small, non-sensitive fixtures and tests for new behavior.

## License

MIT. See [LICENSE](LICENSE).
