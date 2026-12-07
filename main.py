from pathlib import Path

from playwright.sync_api import sync_playwright


def load_credentials() -> tuple[str, str]:
    credentials_path = Path(__file__).with_name("credentials.txt")
    if not credentials_path.is_file():
        raise FileNotFoundError(
            f"Create {credentials_path} with email=... and password=... lines."
        )

    lines = credentials_path.read_text(encoding="utf-8").splitlines()
    if (
        len(lines) != 2
        or not lines[0].startswith("email=")
        or not lines[1].startswith("password=")
    ):
        raise ValueError(
            "credentials.txt must contain email=... on the first line "
            "and password=... on the second line."
        )

    email = lines[0].partition("=")[2]
    password = lines[1].partition("=")[2]
    if not email or not password:
        raise ValueError("Set both email and password in credentials.txt.")

    return email, password


def main() -> None:
    email, password = load_credentials()

    # Module 1: General Information Variables
    # Environmental Laws
    pd984_ac_no_permits = ""
    pd984_ac_no_issue_date = "2000-01-01"
    pd984_ac_no_expiry_date = "2000-01-01"
    pd984_po_no_permits = ""
    pd984_po_no_issue_date = "2000-01-01"
    pd984_po_no_expiry_date = "2000-01-01"

    pd1586_ecc_permits = ""
    pd1586_ecc_issue_date = "2000-01-01"
    pd1586_ecc_expiry_date = "2000-01-01"
    ra6969_denr_reg_id_permits = ""
    ra6969_denr_reg_id_issue_date = "2000-01-01"
    ra6969_denr_reg_id_expiry_date = "2000-01-01"
    ra6969_trans_reg_permits = ""
    ra6969_trans_reg_issue_date = "2000-01-01"
    ra6969_trans_reg_expiry_date = "2000-01-01"
    ra6969_tsd_reg_permits = ""
    ra6969_tsd_reg_issue_date = "2000-01-01"
    ra6969_tsd_reg_expiry_date = "2000-01-01"
    ra6969_cco_permits = ""
    ra6969_cco_issue_date = "2000-01-01"
    ra6969_cco_expiry_date = "2000-01-01"
    ra6969_icn_permits = ""
    ra6969_icn_issue_date = "2000-01-01"
    ra6969_icn_expiry_date = "2000-01-01"
    ra6969_ptt_permits = ""
    ra6969_ptt_issue_date = "2000-01-01"
    ra6969_ptt_expiry_date = "2000-01-01"
    ra6969_sqi_permits = ""
    ra6969_sqi_issue_date = "2000-01-01"
    ra6969_sqi_expiry_date = "2000-01-01"
    ra6969_pcl_permits = ""
    ra6969_pcl_issue_date = "2000-01-01"
    ra6969_pcl_expiry_date = "2000-01-01"
    ra6969_piccs_permits = ""
    ra6969_piccs_issue_date = "2000-01-01"
    ra6969_piccs_expiry_date = "2000-01-01"
    ra6969_pmpin_permits = ""
    ra6969_pmpin_issue_date = "2000-01-01"
    ra6969_pmpin_expiry_date = "2000-01-01"
    ra8749_ac_no_permits = ""
    ra8749_ac_no_issue_date = "2000-01-01"
    ra8749_ac_no_expiry_date = "2000-01-01"
    ra8749_pnp_permits = ""
    ra8749_pnp_issue_date = "2000-01-01"
    ra8749_pnp_expiry_date = "2000-01-01"
    avg_operating_hours_day = ""
    avg_operating_days_week = ""
    avg_operating_shift_day = ""
    max_operating_hours_day = ""
    max_operating_days_week = ""
    max_operating_shift_day = ""
    avg_prod_output = ""
    total_prod_output_quarter = ""
    total_water_quarter = ""
    total_electric_quarter = ""

    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=False)
        page = browser.new_page()
        page.goto("https://register.emb.gov.ph/smr/login", wait_until="domcontentloaded")

        # User Login Page
        page.pause()
        page.locator("#user_type").first.click()
        page.get_by_role("textbox", name="Enter your username").fill(email)
        page.get_by_role("textbox", name="Enter your password").fill(password)
        page.get_by_role("button", name="LOGIN").click()
        
        # SMR Dashboard Page
        page.get_by_role("link", name="Create SMR").click()
        page.locator("#facility_id").select_option(index=1)
        page.locator("#date_year").select_option("2026")
        page.locator("#date_quarter").select_option("4th Quarter")

        # Module 1: General Information
        page.locator("#pd984_ac_no_permits").fill(pd984_ac_no_permits)
        page.locator("#pd984_ac_no_issue_date").fill(pd984_ac_no_issue_date)
        page.locator("#pd984_ac_no_expiry_date").fill(pd984_ac_no_expiry_date)
        page.locator("#pd984_po_no_permits").fill(pd984_po_no_permits)
        page.locator("#pd984_po_no_issue_date").fill(pd984_po_no_issue_date)
        page.locator("#pd984_po_no_expiry_date").fill(pd984_po_no_expiry_date)
        page.locator('input[name="pd1586_ecc_permits[]"]').fill(pd1586_ecc_permits)
        page.locator('input[name="pd1586_ecc_issue_date[]"]').fill(
            pd1586_ecc_issue_date
        )
        page.locator('input[name="pd1586_ecc_expiry_date[]"]').fill(
            pd1586_ecc_expiry_date
        )
        page.locator("#ra6969_denr_reg_id_permits").fill(ra6969_denr_reg_id_permits)
        page.locator("#ra6969_denr_reg_id_issue_date").fill(
            ra6969_denr_reg_id_issue_date
        )
        page.locator("#ra6969_denr_reg_id_expiry_date").fill(
            ra6969_denr_reg_id_expiry_date
        )
        page.locator("#ra6969_trans_reg_permits").fill(ra6969_trans_reg_permits)
        page.locator("#ra6969_trans_reg_issue_date").fill(ra6969_trans_reg_issue_date)
        page.locator("#ra6969_trans_reg_expiry_date").fill(
            ra6969_trans_reg_expiry_date
        )
        page.locator("#ra6969_tsd_reg_permits").fill(ra6969_tsd_reg_permits)
        page.locator("#ra6969_tsd_reg_issue_date").fill(ra6969_tsd_reg_issue_date)
        page.locator("#ra6969_tsd_reg_expiry_date").fill(ra6969_tsd_reg_expiry_date)
        page.locator('input[name="ra6969_cco_permits[]"]').fill(ra6969_cco_permits)
        page.locator('input[name="ra6969_cco_issue_date[]"]').fill(
            ra6969_cco_issue_date
        )
        page.locator('input[name="ra6969_cco_expiry_date[]"]').fill(
            ra6969_cco_expiry_date
        )
        page.locator('input[name="ra6969_icn_permits[]"]').fill(ra6969_icn_permits)
        page.locator('input[name="ra6969_icn_issue_date[]"]').fill(
            ra6969_icn_issue_date
        )
        page.locator('input[name="ra6969_icn_expiry_date[]"]').fill(
            ra6969_icn_expiry_date
        )
        page.locator('input[name="ra6969_ptt_permits[]"]').fill(ra6969_ptt_permits)
        page.locator('input[name="ra6969_ptt_issue_date[]"]').fill(
            ra6969_ptt_issue_date
        )
        page.locator('input[name="ra6969_ptt_expiry_date[]"]').fill(
            ra6969_ptt_expiry_date
        )
        page.locator('input[name="ra6969_sqi_permits[]"]').fill(ra6969_sqi_permits)
        page.locator('input[name="ra6969_sqi_issue_date[]"]').fill(
            ra6969_sqi_issue_date
        )
        page.locator('input[name="ra6969_sqi_expiry_date[]"]').fill(
            ra6969_sqi_expiry_date
        )
        page.locator('input[name="ra6969_pcl_permits[]"]').fill(ra6969_pcl_permits)
        page.locator('input[name="ra6969_pcl_issue_date[]"]').fill(
            ra6969_pcl_issue_date
        )
        page.locator('input[name="ra6969_pcl_expiry_date[]"]').fill(
            ra6969_pcl_expiry_date
        )
        page.locator(".row.ra6969-piccs-row > div:nth-child(3)").click()
        page.locator('input[name="ra6969_piccs_permits[]"]').fill(
            ra6969_piccs_permits
        )
        page.locator('input[name="ra6969_piccs_issue_date[]"]').fill(
            ra6969_piccs_issue_date
        )
        page.locator('input[name="ra6969_piccs_expiry_date[]"]').fill(
            ra6969_piccs_expiry_date
        )
        page.locator('input[name="ra6969_pmpin_permits[]"]').fill(
            ra6969_pmpin_permits
        )
        page.locator('input[name="ra6969_pmpin_issue_date[]"]').fill(
            ra6969_pmpin_issue_date
        )
        page.locator('input[name="ra6969_pmpin_expiry_date[]"]').fill(
            ra6969_pmpin_expiry_date
        )
        page.locator("#ra8749_ac_no_permits").fill(ra8749_ac_no_permits)
        page.locator("#ra8749_ac_no_issue_date").fill(ra8749_ac_no_issue_date)
        page.locator("#ra8749_ac_no_expiry_date").fill(ra8749_ac_no_expiry_date)
        page.locator("#ra8749_pnp_permits").fill(ra8749_pnp_permits)
        page.locator("#ra8749_pnp_issue_date").fill(ra8749_pnp_issue_date)
        page.locator("#ra8749_pnp_expiry_date").fill(ra8749_pnp_expiry_date)
        page.locator("#avg_operating_hours_day").fill(avg_operating_hours_day)
        page.locator("#avg_operating_days_week").fill(avg_operating_days_week)
        page.locator("#avg_operating_shift_day").fill(avg_operating_shift_day)
        page.locator("#max_operating_hours_day").fill(max_operating_hours_day)
        page.locator("#max_operating_days_week").fill(max_operating_days_week)
        page.locator("#max_operating_shift_day").fill(max_operating_shift_day)
        page.locator("#avg_prod_output").fill(avg_prod_output)
        page.locator("#total_prod_output_quarter").fill(total_prod_output_quarter)
        page.locator("#total_water_quarter").fill(total_water_quarter)
        page.locator("#total_electric_quarter").fill(total_electric_quarter)

        page.pause()

        browser.close()


if __name__ == "__main__":
    main()
