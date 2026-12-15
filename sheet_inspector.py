def print_worksheet_data(
    worksheet_data: dict[str, list[list[str]]], company_name: str
) -> None:
    """Print fetched worksheet rows matching the configured company."""
    if not company_name.strip():
        raise ValueError("The configured company name must not be empty.")

    if not worksheet_data.get("Company Mastersheet"):
        raise ValueError("Google Sheet has no data in the Company Mastersheet tab.")

    expected_company = _normalize(company_name)
    printed_master_company = False
    print(f"\nGoogle Sheets data for {company_name}")
    print("=" * (24 + len(company_name)))

    for worksheet_name, rows in worksheet_data.items():
        if not rows:
            print(f"\n[{worksheet_name}] No data returned.")
            continue

        header_row_index = next(
            (
                index
                for index, row in enumerate(rows)
                if any(_normalize(header) == "company name" for header in row)
            ),
            None,
        )
        if header_row_index is None:
            if worksheet_name == "Company Mastersheet":
                raise ValueError(
                    "Google Sheet's Company Mastersheet tab has no "
                    "'Company Name' column."
                )
            print(f"\n[{worksheet_name}] No 'Company Name' header; skipped.")
            continue

        headers = rows[header_row_index]
        company_column = next(
            index
            for index, header in enumerate(headers)
            if _normalize(header) == "company name"
        )
        matching_rows = [
            row
            for row in rows[header_row_index + 1 :]
            if company_column < len(row)
            and _normalize(row[company_column]) == expected_company
        ]
        if worksheet_name == "Company Mastersheet" and not matching_rows:
            raise ValueError(
                "The company in credentials.json does not match any company "
                "in the Google Sheet's Company Mastersheet tab."
            )
        if worksheet_name == "Company Mastersheet":
            printed_master_company = True

        print(f"\n[{worksheet_name}]")
        if not matching_rows:
            print(f"  No row found for {company_name}.")
            continue

        for row_number, row in enumerate(matching_rows, start=1):
            if len(matching_rows) > 1:
                print(f"  Record {row_number}:")
            for column_index, header in enumerate(headers):
                label = header.strip() or f"Column {column_index + 1}"
                value = row[column_index].strip() if column_index < len(row) else ""
                if _is_sensitive_header(label):
                    value = "[REDACTED]"
                elif not value:
                    value = "[blank]"
                print(f"  {label}: {value}")

    if not printed_master_company:
        raise ValueError(
            "Google Sheet's Company Mastersheet tab has no matching company row."
        )

    print("\nEnd of Google Sheets data.\n")


def _normalize(value: str) -> str:
    return " ".join(value.split()).casefold()


def _is_sensitive_header(header: str) -> bool:
    normalized_header = _normalize(header)
    return any(
        sensitive_term in normalized_header
        for sensitive_term in ("password", "secret", "token", "credential", "api key")
    )
