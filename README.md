# Python Playwright starter

A minimal Python script using Playwright's synchronous API.

## Set up (Windows PowerShell)

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m playwright install chromium
```

## Run

```powershell
python main.py
```

Edit the URL and browser actions in `main.py` to automate your page. Set
`headless=False` in `playwright.chromium.launch()` to watch the browser while it
runs. Update the SMR form defaults and reporting period in `variables.py`.