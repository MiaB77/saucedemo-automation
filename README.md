# Saucedemo Test Automation Framework

Automation framework for [saucedemo.com](https://www.saucedemo.com) built with Python, Selenium, and PyTest.

## Tech Stack
- Python 3.14
- Selenium 4.45
- PyTest 9.1
- pytest-html
- webdriver-manager
- Page Object Model (POM)

## Project Structure
saucedemo-automation/
├── pages/          # Page Object classes
├── tests/          # Test files
├── data/           # Test data (JSON)
├── utils/          # Helper functions
├── reports/        # HTML reports
├── conftest.py     # PyTest fixtures
└── requirements.txt

## Test Coverage
- Login (valid/invalid/empty fields) — 6 tests
- Inventory (products, add to cart) — 4 tests
- Cart (items, remove, navigation) — 4 tests
- Checkout (valid/invalid info) — 4 tests

## How to Run

Install dependencies:
```bash
pip install -r requirements.txt
```

Run all tests:
```bash
pytest tests/ -v
```

Run with HTML report:
```bash
pytest tests/ -v --html=reports/report.html --self-contained-html
```

Run specific test file:
```bash
pytest tests/test_login.py -v
```