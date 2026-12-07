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
    pd984_ac_no_permits = "N/A"
    pd984_ac_no_issue_date = "2000-01-01"
    pd984_ac_no_expiry_date = "2000-01-01"
    
    pd984_po_no_permits = "N/A"
    pd984_po_no_issue_date = "2000-01-01"
    pd984_po_no_expiry_date = "2000-01-01"

    pd1586_ecc_permits = "N/A"
    pd1586_ecc_issue_date = "2000-01-01"
    pd1586_ecc_expiry_date = "2000-01-01"

    ra6969_denr_reg_id_permits = "N/A"
    ra6969_denr_reg_id_issue_date = "2000-01-01"
    ra6969_denr_reg_id_expiry_date = "2000-01-01"

    ra6969_trans_reg_permits = "N/A"
    ra6969_trans_reg_issue_date = "2000-01-01"
    ra6969_trans_reg_expiry_date = "2000-01-01"

    ra6969_tsd_reg_permits = "N/A"
    ra6969_tsd_reg_issue_date = "2000-01-01"
    ra6969_tsd_reg_expiry_date = "2000-01-01"

    ra6969_cco_permits = "N/A"
    ra6969_cco_issue_date = "2000-01-01"
    ra6969_cco_expiry_date = "2000-01-01"

    ra6969_icn_permits = "N/A"
    ra6969_icn_issue_date = "2000-01-01"
    ra6969_icn_expiry_date = "2000-01-01"

    ra6969_ptt_permits = "N/A"
    ra6969_ptt_issue_date = "2000-01-01"
    ra6969_ptt_expiry_date = "2000-01-01"

    ra6969_sqi_permits = "N/A"
    ra6969_sqi_issue_date = "2000-01-01"
    ra6969_sqi_expiry_date = "2000-01-01"

    ra6969_pcl_permits = "N/A"
    ra6969_pcl_issue_date = "2000-01-01"
    ra6969_pcl_expiry_date = "2000-01-01"
    
    ra6969_piccs_permits = "N/A"
    ra6969_piccs_issue_date = "2000-01-01"
    ra6969_piccs_expiry_date = "2000-01-01"
    ra6969_pmpin_permits = "N/A"
    ra6969_pmpin_issue_date = "2000-01-01"
    ra6969_pmpin_expiry_date = "2000-01-01"
    ra8749_ac_no_permits = "N/A"
    ra8749_ac_no_issue_date = "2000-01-01"
    ra8749_ac_no_expiry_date = "2000-01-01"
    ra8749_pnp_permits = "N/A"
    ra8749_pnp_issue_date = "2000-01-01"
    ra8749_pnp_expiry_date = "2000-01-01"
    avg_operating_hours_day = "N/A"
    avg_operating_days_week = "N/A"
    avg_operating_shift_day = "N/A"
    max_operating_hours_day = "N/A"
    max_operating_days_week = "N/A"
    max_operating_shift_day = "N/A"
    avg_prod_output = "N/A"
    total_prod_output_quarter = "N/A"
    total_water_quarter = "N/A"
    total_electric_quarter = "N/A"

    cco_report_row_1 = "HFCs"
    cco_cas_name = "N/A"
    cco_cas_no = "N/A"
    cco_trade_name = "N/A"
    cco_intended_use = "N/A"
    cco_quantity_issued = "N/A"
    # Other available options: "Arsenic & As Compounds", "Asbestos",
    # "Cyanide & CN Compounds", "Mercury & Hg Compounds",
    # "Lead & Pb Compounds", "PCBs", "ODS", "Others",
    # "CCO Substance - HFCs"

    cco_no_importers = "N/A"
    import_clearance_no = "N/A"
    qty_requested = "N/A"
    qty_received = "N/A"
    arrival_date = "2000-01-01"
    entry_port = "N/A"
    origin_country = "N/A"
    manufacture_country = "N/A"
    hazardous_waste_code = "A101"
    # Other available codes: "B201", "B202", "B203", "B204", "B205",
    # "B206", "B207", "B208", "B299", "C301", "C302", "C303", "C304",
    # "C305", "C399", "D401", "D404", "D405", "D406"
    generation_hw_class = "N/A"
    generation_hw_nature = "Gas"
    # Other available options: "Liquid", "Sludge", "Solid"
    generation_hw_cataloguing = "Toxic (T)"
    # Other available options: "Corrosive (C)", "Reactive (R)", "Flammable (F)",
    # "T/C", "T/R", "T/F", "C/R", "C/F", "R/F", "T/C/R", "T/C/F",
    # "T/R/F", "C/R/F"
    generation_hw_prev_report_qty = "N/A"
    generation_hw_generated_qty = "N/A"
    wstd_hw_treated_qty = "N/A"
    wstd_tsd_location = "N/A"
    wstd_storage_name = "N/A"
    wstd_storage_method = "N/A"
    wstd_transporter_id = "N/A"
    wstd_transporter_name = "N/A"
    wstd_transporter_date = "N/A"
    wstd_treater_id = "N/A"
    wstd_treater_name = "N/A"
    wstd_treater_method = "N/A"
    wstd_treater_date = "N/A"
    wstd_disposal_id = "N/A"
    wstd_disposal_name = "N/A"
    wstd_disposal_method = "N/A"
    wstd_disposal_date = "N/A"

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
        page.locator('input[name="ra6969_pmpin_expiry_date[]"]').fill(ra6969_pmpin_expiry_date)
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
        page.get_by_role("button", name="SAVE PAGE").click()

        # Question before proceeding Module 2
        # Question 1
        page.get_by_role("radio", name="Yes     No").first.click()
        # Question 2
        page.get_by_role("radio").nth(3).click()
        page.get_by_role("button", name="Proceed to Module").click()

        # Module 2: RA 6969

        # A. CCO Report - Dependent if they are an importer or not
        page.locator("a:has(img#cco-report-add)").click()
        page.locator("#cco_report_row_1 [id=\"cco_substance[]\"]").select_option(cco_report_row_1)
        page.locator("#cco_report_row_1 input[name=\"cas_name[]\"]").fill(cco_cas_name)
        page.locator("#cco_report_row_1 input[name=\"cas_no[]\"]").fill(cco_cas_no)
        page.locator("#cco_report_row_1 input[name=\"trade_name[]\"]").fill(cco_trade_name)
        page.locator("#cco_report_row_1 input[name=\"intended_use[]\"]").fill(cco_intended_use)
        page.locator("#cco_report_row_1 input[name=\"quantity_issued[]\"]").fill(cco_quantity_issued)

        page.locator("a:has(img#cco-importers-add)").click()
        page.locator("input[name=\"cco_no_importers[]\"]").first.fill(cco_no_importers)
        page.locator("input[name=\"import_clearance_no[]\"]").first.fill(import_clearance_no)
        page.locator("input[name=\"qty_requested[]\"]").first.fill(qty_requested)
        page.locator("input[name=\"qty_received[]\"]").first.fill(qty_received)
        page.locator("input[name=\"arrival_date[]\"]").first.fill(arrival_date)
        page.locator("input[name=\"entry_port[]\"]").first.fill(entry_port)
        page.locator("input[name=\"origin_country[]\"]").first.fill(origin_country)
        page.locator("input[name=\"manufacture_country[]\"]").first.fill(manufacture_country)

        total_qty_requested = "N/A"
        total_qty_received = "N/A"
        page.locator("#total_qty_requested").fill(total_qty_requested)
        page.locator("#total_qty_received").fill(total_qty_received)


        # B. Hazardous Waste Generator - Constantly present
        page.locator("a:has(img#hw-generation-add)").click()
        page.locator("#hw_generation_row_1 [id=\"generation_hw_no[]\"]").select_option(hazardous_waste_code)
        page.locator("#hw_generation_row_1 input[name=\"generation_hw_class[]\"]").fill(generation_hw_class)
        page.locator("#hw_generation_row_1 [id=\"generation_hw_nature[]\"]").select_option(generation_hw_nature)
        page.locator("#hw_generation_row_1 [id=\"generation_hw_cataloguing[]\"]").select_option(generation_hw_cataloguing)
        page.locator("#hw_generation_row_1 input[name=\"generation_hw_prev_report_qty[]\"]").fill(generation_hw_prev_report_qty)
        page.locator("#hw_generation_row_1 input[name=\"generation_hw_generated_qty[]\"]").fill(generation_hw_generated_qty)

        # C. Hazardous Wastes Treater/Recycler - Dependent if they are a hazardous waste treater or recycler
        page.locator("a:has(img#hw-wstd-add)").click()
        page.locator('[id="wstd_hw_no[]"]').first.select_option(hazardous_waste_code)
        page.locator('input[name="wstd_hw_treated_qty[]"]').first.fill(wstd_hw_treated_qty)
        page.locator('input[name="wstd_tsd_location[]"]').first.fill(wstd_tsd_location)
        page.locator('input[name="wstd_storage_name[]"]').first.fill(wstd_storage_name)
        page.locator('input[name="wstd_storage_method[]"]').first.fill(wstd_storage_method)
        page.locator('input[name="wstd_transporter_id[]"]').first.fill(wstd_transporter_id)
        page.locator('input[name="wstd_transporter_name[]"]').first.fill(wstd_transporter_name)
        page.locator('input[name="wstd_transporter_date[]"]').first.fill(wstd_transporter_date)
        page.locator('input[name="wstd_treater_id[]"]').first.fill(wstd_treater_id)
        page.locator('input[name="wstd_treater_name[]"]').first.fill(wstd_treater_name)
        page.locator('input[name="wstd_treater_method[]"]').first.fill(wstd_treater_method)
        page.locator('input[name="wstd_treater_date[]"]').first.fill(wstd_treater_date)
        page.locator('input[name="wstd_disposal_id[]"]').first.fill(wstd_disposal_id)
        page.locator('input[name="wstd_disposal_name[]"]').first.fill(wstd_disposal_name)
        page.locator('input[name="wstd_disposal_method[]"]').first.fill(wstd_disposal_method)
        page.locator('input[name="wstd_disposal_date[]"]').first.fill(wstd_disposal_date)

        page.pause()

        browser.close()


if __name__ == "__main__":
    main()
