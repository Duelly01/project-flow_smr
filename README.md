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

## Google Sheets data

Set `GOOGLE_SHEETS_ID` to the spreadsheet ID. The script reads the
`Company Mastersheet` and Modules 1–5 tabs into `google_sheet_data` in `main()`,
then prints the matching company's fetched row from each tab in readable
key-value format before starting Playwright. Blank data cells are treated as
`N/A`, except date columns, which use `2000-01-01`. Password, secret, token,
credential, and API-key columns are redacted.
Service-account credentials default to `credentials.json`; set
`GOOGLE_APPLICATION_CREDENTIALS` to use a different file. After matching the
company, Module 1's mapped columns
populate the corresponding form variables; date values are normalized to
`YYYY-MM-DD`. Module 2 reads the importer and hazardous-waste-treater Boolean
columns by header from the matching company row to select the corresponding
radio answers. It also reads `Hazardous Waste Count` and fills one to ten
hazardous-waste rows from their numbered columns. The CCO/importer report
section is filled only when the matching company is marked as an importer.