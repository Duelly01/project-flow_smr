# Python Playwright starter

A minimal Python script using Playwright's synchronous API.

## Set up (Windows PowerShell)

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install gspread playwright
.\.venv\Scripts\python.exe -m playwright install chromium
```

Using the virtual environment's executable directly avoids relying on the
Windows `python` command or PowerShell script activation policies.

## Run

```powershell
.\.venv\Scripts\python.exe main.py
```

Edit the URL and browser actions in `main.py` to automate your page. Set
`headless=False` in `playwright.chromium.launch()` to watch the browser while it
runs. Update the SMR form defaults and reporting period in `variables.py`.

## Google Sheets data

1. Set `google_sheet_id` in `credentials.json` to the spreadsheet ID.
2. The script reads the `Company Mastersheet`
3. Modules 1–5 tabs are transferred into `google_sheet_data` in `main()'
3. The program prints the matching company's fetched row from each tab into the console.
4. before starting Playwright. Blank data cells are treated as
`N/A`, except date columns, which use `2000-01-01`, Module 3 water-pollution,
conventional/other-pollutant, and air-emission fields, Module 4
pollution-control-facility fields, and Module 5 water-quality fields, which are
left blank except for the Module 5 water-quality date, which uses
`2000-01-01`. Password, secret, token, credential, and API-key columns are
redacted.
3. Service-account credentials and `google_sheet_id` default to
`credentials.json`; set `GOOGLE_APPLICATION_CREDENTIALS` to use a different file.
4. After matching the company, Module 1's mapped columns
populate the corresponding form variables; date values are normalized to
`YYYY-MM-DD`. Module 2 reads the importer and hazardous-waste-treater Boolean
columns by header from the matching company row to select the corresponding
radio answers. It also reads `Hazardous Waste Count` and fills one to ten
hazardous-waste rows from their numbered columns, plus three site-inspection
entries from the numbered `Date Conducted`, `Premises/Area Inspected`,
`Findings and Observations`, and `Corrective Action Taken` columns. The
Module 3 water-pollution values and numbered conventional/other pollutant
reports are also read from the matching company row; each report count controls
how many form rows are created. Other-pollutant reports use a date column plus
numbered `Name`, `Unit`, and `Value` columns. Distinct names across report dates
are aligned into shared form columns, and a repeated pollutant must keep the
same unit. Duplicate names in reports dated `2000-01-01` are kept as separate
columns. Module 4 process-equipment and fuel-burning equipment counts
likewise control their form rows, with equipment values read from their
numbered columns. The CCO/importer report section is filled only
when the matching company is marked as an importer. A non-empty `Notes` value
from the matching Company Mastersheet row is entered after selecting the report
quarter; an empty Notes cell leaves the form field untouched.
5. Module 5's `Count of Ambient Air Quality Monitoring Stations` value controls
how many ambient-air monitoring rows are created; blank or `N/A` counts default
to one row. Each row reads its station description, date, noise level, and TSP
value from the matching numbered columns. Numbered `Enhancement/Mitigation
Measure` and `Actions Taken` columns populate the Other ECC Conditions section,
with one website row created for each numbered pair. Module 5 solid-waste
quantity, collecting-entity, and management-plan columns populate their
corresponding fields; blank or `N/A` values are left blank.