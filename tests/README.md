# Selenium Automation Testing

## Project Overview
This project automates web application testing using Python, Selenium WebDriver and Pytest. It uses the SauceDemo demo website to test important e-commerce functionalities.

## Technologies Used
- Python 3.13
- Selenium WebDriver
- Pytest
- Google Chrome
- pytest-html

## Automated Test Cases

| Test ID | Test Scenario | Expected Result |
|---|---|---|
| TC_001 | Valid Login | User successfully logs in |
| TC_002 | Invalid Login | Error message is displayed |
| TC_003 | Empty Login | Validation message is displayed |
| TC_004 | Add Product to Cart | Cart count updates |
| TC_005 | Verify Cart Product | Selected product appears in cart |

## Project Structure

```text
Selenium-Automation-Testing/
├── tests/
│   ├── test_login.py
│   └── test_cart.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation

Clone the repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Run Automation Tests

```bash
python -m pytest -v
```

## Generate HTML Test Report

```bash
python -m pytest -v --html=report.html --self-contained-html
```

## Website Tested
https://www.saucedemo.com/

## Learning Outcomes
- Understanding Selenium WebDriver.
- Automating browser interactions.
- Writing test cases using Pytest.
- Validating login and shopping cart functionality.
- Generating HTML test reports.