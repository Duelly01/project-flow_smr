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

Before running, put the account details in `credentials.txt`:

```text
email=your-email@example.com
password=your-password
```

Keep this file private. It is excluded from Git so the credentials are not
committed to the repository.

Edit the URL and browser actions in `main.py` to automate your page. Set
`headless=False` in `playwright.chromium.launch()` to watch the browser while it
runs.