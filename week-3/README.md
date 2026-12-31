# Week 3 – SauceDemo Automated UI Test Suite

Python + Playwright + pytest project with a lightweight Page Object Model.

## Scenarios (7)
1. Valid login opens inventory.
2. Invalid credentials show an error.
3. Locked-out user cannot log in.
4. Sort products by price, low to high.
5. Add backpack updates cart badge.
6. Remove backpack clears cart badge.
7. Checkout requires customer information.

## Run on Windows
```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r week-3/requirements.txt
python -m playwright install chromium
pytest week-3/tests --html=week-3/report_run_1.html --self-contained-html
pytest week-3/tests --html=week-3/report_run_2.html --self-contained-html
```

Run the tests twice and compare the two HTML reports. Results are not pre-filled; execute locally and record actual outcomes.

Demo credentials: standard_user / secret_sauce; locked_out_user / secret_sauce.
Target: https://www.saucedemo.com
