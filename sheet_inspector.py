from pprint import pprint

def print_worksheet_data(
    worksheet_data: dict[str, list[list[str]]], company_name: str
) -> None:
    """Print only the Company Mastersheet rows matching the configured company."""
    if not company_name.strip():
        raise ValueError("The configured company name must not be empty.")

    company_rows = worksheet_data.get("Company Mastersheet", [])
    if not company_rows:
        raise ValueError("Google Sheet has no data in the Company Mastersheet tab.")

    company_column = next(
        (
            index
            for index, header in enumerate(company_rows[0])
            if " ".join(header.split()).casefold() == "company name"
        ),
        None,
    )
    if company_column is None:
        raise ValueError(
            "Google Sheet's Company Mastersheet tab has no 'Company Name' column."
        )

    expected_company = " ".join(company_name.split()).casefold()
    matching_rows = [
        row
        for row in company_rows[1:]
        if company_column < len(row)
        and " ".join(row[company_column].split()).casefold() == expected_company
    ]
    if not matching_rows:
        raise ValueError(
            "The company in credentials.json does not match any company "
            "in the Google Sheet's Company Mastersheet tab."
        )

    password_column = next(
        (
            index
            for index, header in enumerate(company_rows[0])
            if " ".join(header.split()).casefold() == "password"
        ),
        None,
    )
    for row in matching_rows:
        display_row = row.copy()
        if password_column is not None and password_column < len(display_row):
            display_row[password_column] = "[REDACTED]"
        pprint(display_row, sort_dicts=False)
