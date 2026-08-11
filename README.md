# Saucedemo Test Automation Framework

![Python](https://img.shields.io/badge/Python-3.14-blue)
![Selenium](https://img.shields.io/badge/Selenium-4.45-green)
![PyTest](https://img.shields.io/badge/PyTest-9.1-orange)
![Tests](https://img.shields.io/badge/Tests-18%20passing-brightgreen)

Automation framework for [saucedemo.com](https://www.saucedemo.com) built with Python, Selenium, and PyTest, following the Page Object Model design pattern.

## Tech Stack
- Python 3.14
- Selenium 4.45
- PyTest 9.1 + pytest-html
- webdriver-manager
- Page Object Model (POM)

## Project Structure
saucedemo-automation/
├── pages/
│ ├── base_page.py # Base class with common methods
│ ├── login_page.py
│ ├── inventory_page.py
│ ├── cart_page.py
│ └── checkout_page.py
├── tests/
│ ├── test_login.py
│ ├── test_inventory.py
│ ├── test_cart.py
│ └── test_checkout.py
├── data/
│ └── login_data.json # Test data for data-driven testing
├── utils/
│ └── data_loader.py # JSON data loader
├── reports/ # HTML reports + screenshots
├── conftest.py # PyTest fixtures + screenshot on fail
├── config.py # Centralized configuration
├── pytest.ini # PyTest configuration
└── requirements.txt

## Features
- Page Object Model (POM) with BasePage inheritance
- Data-driven testing with JSON
- Explicit waits via WebDriverWait
- Screenshots on test failure
- HTML reports (pytest-html)
- Headless mode support
- Centralized configuration (config.py)
- Logging

## Test Coverage
| Module | Tests |
|--------|-------|
| Login | 6 |
| Inventory | 4 |
| Cart | 4 |
| Checkout | 4 |
| **Total** | **18** |

## How to Run

Install dependencies:
```bash
pip install -r requirements.txt
```

Run all tests:
```bash
pytest -v
```

Run with HTML report:
```bash
pytest -v --html=reports/report.html --self-contained-html
```

Run specific test file:
```bash
pytest tests/test_login.py -v
```

Run in headless mode:
Set `HEADLESS = True` in `config.py`, then run:
```bash
pytest -v
```