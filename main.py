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
    sai_date_conducted = "2000-01-01"
    sai_area_inspected = "N/A"
    sai_findings = "N/A"
    sai_corrective_action = "N/A"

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

        page.locator("a:has(img#hw-storage-add)").click()
        page.locator("input[name=\"sai_date_conducted[]\"]").first.fill(sai_date_conducted)
        page.locator("input[name=\"sai_area_inspected[]\"]").first.fill(sai_area_inspected)
        page.locator("input[name=\"sai_findings[]\"]").first.fill(sai_findings)
        page.locator("input[name=\"sai_corrective_action[]\"]").first.fill(sai_corrective_action)

        page.get_by_role("button", name="SAVE PAGE").click()

        # Module 3: RA 9275
        employed_person_count_m1 = "N/A"
        employed_person_count_m2 = "N/A"
        employed_person_count_m3 = "N/A"
        employed_person_cost_m1 = "N/A"
        employed_person_cost_m2 = "N/A"
        employed_person_cost_m3 = "N/A"
        wtp_chemical_cost_m1 = "N/A"
        wtp_chemical_cost_m2 = "N/A"
        wtp_chemical_cost_m3 = "N/A"
        wtp_utility_cost_m1 = "N/A"
        wtp_utility_cost_m2 = "N/A"
        wtp_utility_cost_m3 = "N/A"
        wtp_administrative_cost_m1 = "N/A"
        wtp_administrative_cost_m2 = "N/A"
        wtp_administrative_cost_m3 = "N/A"
        wtp_laboratory_cost_m1 = "N/A"
        wtp_laboratory_cost_m2 = "N/A"
        wtp_laboratory_cost_m3 = "N/A"
        wtp_investments_m1 = "N/A"
        wtp_investments_m2 = "N/A"
        wtp_investments_m3 = "N/A"
        wtp_investment_cost_m1 = "N/A"
        wtp_investment_cost_m2 = "N/A"
        wtp_investment_cost_m3 = "N/A"
        domestic_wastewater = "N/A"
        cooling_water = "N/A"
        wash_water_equipment = "N/A"
        process_wastewater = "N/A"
        water_pollution_others_label = "N/A"
        water_pollution_others = "N/A"
        wash_water_floor = "N/A"
        wpwd_outlet_location = "N/A"
        wpwd_water_body_name = "N/A"
        wcp_name = "N/A"
        wcp_unit = "N/A"
        wcp_outlet_no = "N/A"
        wcp_pollution_date = "2000-01-01"
        wcp_flow_rate = "N/A"
        wcp_bod = "N/A"
        wcp_tss = "N/A"
        wcp_color = "N/A"
        wcp_ph = "N/A"
        wcp_oil_grease = "N/A"
        wcp_temp_rise = "N/A"
        wcp_name_unit = "N/A"
        wop_name1 = "N/A"
        wop_name2 = "N/A"
        wop_name3 = "N/A"
        wop_name4 = "N/A"
        wop_name5 = "N/A"
        wop_name6 = "N/A"
        wop_name7 = "N/A"
        wop_unit1 = "N/A"
        wop_unit2 = "N/A"
        wop_unit3 = "N/A"
        wop_unit4 = "N/A"
        wop_unit5 = "N/A"
        wop_unit6 = "N/A"
        wop_unit7 = "N/A"
        wop_outlet_no = "N/A"
        wop_date = "2000-01-01"
        wop_flow_rate = "N/A"
        wop_name_unit1 = "N/A"
        wop_name_unit2 = "N/A"
        wop_name_unit3 = "N/A"
        wop_name_unit4 = "N/A"
        wop_name_unit5 = "N/A"
        wop_name_unit6 = "N/A"
        wop_name_unit7 = "N/A"

        # Water Pollution Data
        page.locator("#domestic_wastewater").fill(domestic_wastewater)
        page.locator("#cooling_water").fill(cooling_water)
        page.locator("#wash_water_equipment").fill(wash_water_equipment)
        page.locator("#process_wastewater").fill(process_wastewater)
        page.locator("#water_pollution_others_lbl").fill(water_pollution_others_label)
        page.locator("#water_pollution_others").fill(water_pollution_others)
        page.locator("#wash_water_floor").fill(wash_water_floor)

        # Record Cost of Treatment
        page.locator("#employed_person_count_m1").fill(employed_person_count_m1)
        page.locator("#employed_person_count_m2").fill(employed_person_count_m2)
        page.locator("#employed_person_count_m3").fill(employed_person_count_m3)
        page.locator("#employed_person_cost_m1").fill(employed_person_cost_m1)
        page.locator("#employed_person_cost_m2").fill(employed_person_cost_m2)
        page.locator("#employed_person_cost_m3").fill(employed_person_cost_m3)
        page.locator("#wtp_chemical_cost_m1").fill(wtp_chemical_cost_m1)
        page.locator("#wtp_chemical_cost_m2").fill(wtp_chemical_cost_m2)
        page.locator("#wtp_chemical_cost_m3").fill(wtp_chemical_cost_m3)
        page.locator("#wtp_utility_cost_m1").fill(wtp_utility_cost_m1)
        page.locator("#wtp_utility_cost_m2").fill(wtp_utility_cost_m2)
        page.locator("#wtp_utility_cost_m3").fill(wtp_utility_cost_m3)
        page.locator("#wtp_administrative_cost_m1").fill(wtp_administrative_cost_m1)
        page.locator("#wtp_administrative_cost_m2").fill(wtp_administrative_cost_m2)
        page.locator("#wtp_administrative_cost_m3").fill(wtp_administrative_cost_m3)
        page.locator("#wtp_laboratory_cost_m1").fill(wtp_laboratory_cost_m1)
        page.locator("#wtp_laboratory_cost_m2").fill(wtp_laboratory_cost_m2)
        page.locator("#wtp_laboratory_cost_m3").fill(wtp_laboratory_cost_m3)
        page.locator("#wtp_investments_m1").fill(wtp_investments_m1)
        page.locator("#wtp_investments_m2").fill(wtp_investments_m2)
        page.locator("#wtp_investments_m3").fill(wtp_investments_m3)
        page.locator("#wtp_investment_cost_m1").fill(wtp_investment_cost_m1)
        page.locator("#wtp_investment_cost_m2").fill(wtp_investment_cost_m2)
        page.locator("#wtp_investment_cost_m3").fill(wtp_investment_cost_m3)

        # WTP Discharge Location
        page.locator('input[name="wpwd_outlet_location[]"]').fill(wpwd_outlet_location)
        page.locator('input[name="wpwd_water_body_name[]"]').fill(wpwd_water_body_name)

        # Detailed Report of Wastewater Characteristics for Conventional Pollutants
        page.locator("#wcp_name").fill(wcp_name)
        page.locator("#wcp_unit").fill(wcp_unit)
        page.locator("input[name=\"wcp_outlet_no[]\"]").first.fill(wcp_outlet_no)
        page.locator("input[name=\"wcp_pollution_date[]\"]").first.fill(wcp_pollution_date)
        page.locator("input[name=\"wcp_flow_rate[]\"]").first.fill(wcp_flow_rate)
        page.locator("input[name=\"wcp_bod[]\"]").first.fill(wcp_bod)
        page.locator("input[name=\"wcp_tss[]\"]").first.fill(wcp_tss)
        page.locator("input[name=\"wcp_color[]\"]").first.fill(wcp_color)
        page.locator("input[name=\"wcp_ph[]\"]").first.fill(wcp_ph)
        page.locator("input[name=\"wcp_oil_grease[]\"]").first.fill(wcp_oil_grease)
        page.locator("input[name=\"wcp_temp_rise[]\"]").first.fill(wcp_temp_rise)
        page.locator("input[name=\"wcp_name_unit[]\"]").first.fill(wcp_name_unit)

        page.locator("a:has(img#wp-cp-add)").click()
        page.locator("input[name=\"wcp_outlet_no[]\"]").nth(1).fill(wcp_outlet_no)
        page.locator("input[name=\"wcp_pollution_date[]\"]").nth(1).fill(wcp_pollution_date)
        page.locator("input[name=\"wcp_flow_rate[]\"]").nth(1).fill(wcp_flow_rate)
        page.locator("input[name=\"wcp_bod[]\"]").nth(1).fill(wcp_bod)
        page.locator("input[name=\"wcp_tss[]\"]").nth(1).fill(wcp_tss)
        page.locator("input[name=\"wcp_color[]\"]").nth(1).fill(wcp_color)
        page.locator("input[name=\"wcp_ph[]\"]").nth(1).fill(wcp_ph)
        page.locator("input[name=\"wcp_oil_grease[]\"]").nth(1).fill(wcp_oil_grease)
        page.locator("input[name=\"wcp_temp_rise[]\"]").nth(1).fill(wcp_temp_rise)
        page.locator("input[name=\"wcp_name_unit[]\"]").nth(1).fill(wcp_name_unit)

        # Detailed Report of Wastewater Characteristics for Other Pollutants
        page.locator("#wop_name1").fill(wop_name1)
        page.locator("#wop_name2").fill(wop_name2)
        page.locator("#wop_name3").fill(wop_name3)
        page.locator("#wop_name4").fill(wop_name4)
        page.locator("#wop_name5").fill(wop_name5)
        page.locator("#wop_name6").fill(wop_name6)
        page.locator("#wop_name7").fill(wop_name7)
        page.locator("#wop_unit1").fill(wop_unit1)
        page.locator("#wop_unit2").fill(wop_unit2)
        page.locator("#wop_unit3").fill(wop_unit3)
        page.locator("#wop_unit4").fill(wop_unit4)
        page.locator("#wop_unit5").fill(wop_unit5)
        page.locator("#wop_unit6").fill(wop_unit6)
        page.locator("#wop_unit7").fill(wop_unit7)

        page.locator("input[name=\"wop_outlet_no[]\"]").fill(wop_outlet_no)
        page.locator("input[name=\"wop_date[]\"]").fill(wop_date)
        page.locator("input[name=\"wop_flow_rate[]\"]").fill(wop_flow_rate)
        page.locator("input[name=\"wop_name_unit1[]\"]").fill(wop_name_unit1)
        page.locator("input[name=\"wop_name_unit2[]\"]").fill(wop_name_unit2)
        page.locator("input[name=\"wop_name_unit3[]\"]").fill(wop_name_unit3)
        page.locator("input[name=\"wop_name_unit4[]\"]").fill(wop_name_unit4)
        page.locator("input[name=\"wop_name_unit5[]\"]").fill(wop_name_unit5)
        page.locator("input[name=\"wop_name_unit6[]\"]").fill(wop_name_unit6)
        page.locator("input[name=\"wop_name_unit7[]\"]").fill(wop_name_unit7)

        page.locator("a:has(img#wp-op-add)").click()
        page.locator("input[name=\"wop_outlet_no[]\"]").nth(1).fill(wop_outlet_no)
        page.locator("input[name=\"wop_date[]\"]").nth(1).fill(wop_date)
        page.locator("input[name=\"wop_flow_rate[]\"]").nth(1).fill(wop_flow_rate)
        page.locator("input[name=\"wop_name_unit1[]\"]").nth(1).fill(wop_name_unit1)
        page.locator("input[name=\"wop_name_unit2[]\"]").nth(1).fill(wop_name_unit2)
        page.locator("input[name=\"wop_name_unit3[]\"]").nth(1).fill(wop_name_unit3)
        page.locator("input[name=\"wop_name_unit4[]\"]").nth(1).fill(wop_name_unit4)
        page.locator("input[name=\"wop_name_unit5[]\"]").nth(1).fill(wop_name_unit5)
        page.locator("input[name=\"wop_name_unit6[]\"]").nth(1).fill(wop_name_unit6)
        page.locator("input[name=\"wop_name_unit7[]\"]").nth(1).fill(wop_name_unit7)

        page.get_by_role("button", name="SAVE PAGE").click()

        # Module 4: RA 8749
        # Summary of APSE/APCF
        rpe_process_equipment = "N/A"
        rpe_location = "N/A"
        rpe_operation_hours = "N/A"
        # Process Equipment
        page.locator("input[name=\"rpe_process_equipment[]\"]").first.fill(rpe_process_equipment)
        page.locator("input[name=\"rpe_location[]\"]").first.fill(rpe_location)
        page.locator("input[name=\"rpe_operation_hours[]\"]").first.fill(rpe_operation_hours)

        page.locator("a:has(img#ap-pe-add)").click()
        page.locator("input[name=\"rpe_process_equipment[]\"]").nth(1).fill(rpe_process_equipment)
        page.locator("input[name=\"rpe_location[]\"]").nth(1).fill(rpe_location)
        page.locator("input[name=\"rpe_operation_hours[]\"]").nth(1).fill(rpe_operation_hours)

        # Fuel Burning Equipment
        rfe_fuel_equipment = "N/A"
        rfe_rated_capacity = "N/A"
        rfe_location = "N/A"
        rfe_fuel_used = "N/A"
        rfe_consumend_qty = "N/A"
        rfe_operation_hours = "N/A"
        page.locator("input[name=\"rfe_fuel_equipment[]\"]").first.fill(rfe_fuel_equipment)
        page.locator("input[name=\"rfe_rated_capacity[]\"]").first.fill(rfe_rated_capacity)
        page.locator("input[name=\"rfe_location[]\"]").first.fill(rfe_location)
        page.locator("input[name=\"rfe_fuel_used[]\"]").first.fill(rfe_fuel_used)
        page.locator("input[name=\"rfe_consumend_qty[]\"]").first.fill(rfe_consumend_qty)
        page.locator("input[name=\"rfe_operation_hours[]\"]").first.fill(rfe_operation_hours)

        page.locator("a:has(img#ap-fe-add)").click()
        page.locator("input[name=\"rfe_fuel_equipment[]\"]").nth(1).fill(rfe_fuel_equipment)
        page.locator("input[name=\"rfe_rated_capacity[]\"]").nth(1).fill(rfe_rated_capacity)
        page.locator("input[name=\"rfe_location[]\"]").nth(1).fill(rfe_location)
        page.locator("input[name=\"rfe_fuel_used[]\"]").nth(1).fill(rfe_fuel_used)
        page.locator("input[name=\"rfe_consumend_qty[]\"]").nth(1).fill(rfe_consumend_qty)
        page.locator("input[name=\"rfe_operation_hours[]\"]").nth(1).fill(rfe_operation_hours)

        # Pollution Control Facility
        rcf_control_facility = "N/A"
        rcf_location = "N/A"
        rcf_operation_hours = "N/A"
        page.locator("input[name=\"rcf_control_facility[]\"]").first.fill(
            rcf_control_facility
        )
        page.locator("input[name=\"rcf_location[]\"]").first.fill(rcf_location)
        page.locator("input[name=\"rcf_operation_hours[]\"]").first.fill(
            rcf_operation_hours
        )

        page.locator("a:has(img#ap-pc-add)").click()
        page.locator("input[name=\"rcf_control_facility[]\"]").nth(1).fill(
            rcf_control_facility
        )
        page.locator("input[name=\"rcf_location[]\"]").nth(1).fill(rcf_location)
        page.locator("input[name=\"rcf_operation_hours[]\"]").nth(1).fill(
            rcf_operation_hours
        )

        # Record Cost of Treatment
        salary_cost_m1 = "N/A"
        salary_cost_m2 = "N/A"
        salary_cost_m3 = "N/A"
        water_total_m1 = "N/A"
        water_total_m2 = "N/A"
        water_total_m3 = "N/A"
        chemical_total_m1 = "N/A"
        chemical_total_m2 = "N/A"
        chemical_total_m3 = "N/A"
        electricity_total_m1 = "N/A"
        electricity_total_m2 = "N/A"
        electricity_total_m3 = "N/A"
        administrative_cost_m1 = "N/A"
        administrative_cost_m2 = "N/A"
        administrative_cost_m3 = "N/A"
        laboratory_cost_m1 = "N/A"
        laboratory_cost_m2 = "N/A"
        laboratory_cost_m3 = "N/A"
        improvement_m1 = "N/A"
        improvement_m2 = "N/A"
        improvement_m3 = "N/A"
        improvement_cost_m1 = "N/A"
        improvement_cost_m2 = "N/A"
        improvement_cost_m3 = "N/A"

        page.locator("input[name=\"salary_cost_m1[]\"]").fill(salary_cost_m1)
        page.locator("input[name=\"salary_cost_m2[]\"]").fill(salary_cost_m2)
        page.locator("input[name=\"salary_cost_m3[]\"]").fill(salary_cost_m3)
        page.locator("input[name=\"water_total_m1[]\"]").fill(water_total_m1)
        page.locator("input[name=\"water_total_m2[]\"]").fill(water_total_m2)
        page.locator("input[name=\"water_total_m3[]\"]").fill(water_total_m3)
        page.locator("input[name=\"chemical_total_m1[]\"]").fill(chemical_total_m1)
        page.locator("input[name=\"chemical_total_m2[]\"]").fill(chemical_total_m2)
        page.locator("input[name=\"chemical_total_m3[]\"]").fill(chemical_total_m3)
        page.locator("input[name=\"electricity_total_m1[]\"]").fill(electricity_total_m1)
        page.locator("input[name=\"electricity_total_m2[]\"]").fill(electricity_total_m2)
        page.locator("input[name=\"electricity_total_m3[]\"]").fill(electricity_total_m3)
        page.locator("input[name=\"administrative_cost_m1[]\"]").fill(
            administrative_cost_m1
        )
        page.locator("input[name=\"administrative_cost_m2[]\"]").fill(
            administrative_cost_m2
        )
        page.locator("input[name=\"administrative_cost_m3[]\"]").fill(
            administrative_cost_m3
        )
        page.locator("input[name=\"laboratory_cost_m1[]\"]").fill(laboratory_cost_m1)
        page.locator("input[name=\"laboratory_cost_m2[]\"]").fill(laboratory_cost_m2)
        page.locator("input[name=\"laboratory_cost_m3[]\"]").fill(laboratory_cost_m3)
        page.locator("input[name=\"improvement_m1[]\"]").fill(improvement_m1)
        page.locator("input[name=\"improvement_m2[]\"]").fill(improvement_m2)
        page.locator("input[name=\"improvement_m3[]\"]").fill(improvement_m3)
        page.locator("input[name=\"improvement_cost_m1[]\"]").fill(improvement_cost_m1)
        page.locator("input[name=\"improvement_cost_m2[]\"]").fill(improvement_cost_m2)
        page.locator("input[name=\"improvement_cost_m3[]\"]").fill(improvement_cost_m3)

        # Detailed Report of Air Emission Characteristics
        rae_name1 = "N/A"
        rae_name2 = "N/A"
        rae_name3 = "N/A"
        rae_pcf_no = "N/A"
        rae_emission_date = "2000-01-01"
        rae_flow_rate = "N/A"
        rae_co = "N/A"
        rae_ro = "N/A"
        rae_particulates = "N/A"
        rae_sox = "N/A"
        rae_mg_cnm1 = "N/A"
        rae_mg_cnm2 = "N/A"
        rae_mg_cnm3 = "N/A"

        page.locator("#rae_name1").fill(rae_name1)
        page.locator("#rae_name2").fill(rae_name2)
        page.locator("#rae_name3").fill(rae_name3)
        page.locator("input[name=\"rae_pcf_no[]\"]").fill(rae_pcf_no)
        page.locator("input[name=\"rae_emission_date[]\"]").fill(rae_emission_date)
        page.locator("input[name=\"rae_flow_rate[]\"]").fill(rae_flow_rate)
        page.locator("input[name=\"rae_co[]\"]").fill(rae_co)
        page.locator("input[name=\"rae_ro[]\"]").fill(rae_ro)
        page.locator("input[name=\"rae_particulates[]\"]").fill(rae_particulates)
        page.locator("input[name=\"rae_sox[]\"]").fill(rae_sox)
        page.locator("input[name=\"rae_mg_cnm1[]\"]").fill(rae_mg_cnm1)
        page.locator("input[name=\"rae_mg_cnm2[]\"]").fill(rae_mg_cnm2)
        page.locator("input[name=\"rae_mg_cnm3[]\"]").fill(rae_mg_cnm3)

        page.get_by_role("button", name="SAVE PAGE").click()

        # Module 5: PD 1586
        eaq_name1 = "N/A"
        eaq_name2 = "N/A"
        eaq_name3 = "N/A"
        eaq_name4 = "N/A"
        eaq_station_no = "N/A"
        eaq_air_date = "2000-01-01"
        eaq_noise_level = "N/A"
        eaq_co_mg_ncm = "N/A"
        eaq_no_mg_ncm = "N/A"
        eaq_particulates_mg_ncm = "N/A"
        eaq_mg_ncm1 = "N/A"
        eaq_mg_ncm2 = "N/A"
        eaq_mg_ncm3 = "N/A"
        eaq_mg_ncm4 = "N/A"

        page.locator("#eaq_name1").fill(eaq_name1)
        page.locator("#eaq_name2").fill(eaq_name2)
        page.locator("#eaq_name3").fill(eaq_name3)
        page.locator("#eaq_name4").fill(eaq_name4)
        page.locator("input[name=\"eaq_station_no[]\"]").first.fill(eaq_station_no)
        page.locator("input[name=\"eaq_air_date[]\"]").first.fill(eaq_air_date)
        page.locator("input[name=\"eaq_noise_level[]\"]").first.fill(eaq_noise_level)
        page.locator("input[name=\"eaq_co_mg_ncm[]\"]").first.fill(eaq_co_mg_ncm)
        page.locator("input[name=\"eaq_particulates_mg_ncm[]\"]").first.fill(eaq_particulates_mg_ncm)
        page.locator("input[name=\"eaq_mg_ncm1[]\"]").first.fill(eaq_mg_ncm1)
        page.locator("input[name=\"eaq_mg_ncm2[]\"]").first.fill(eaq_mg_ncm2)
        page.locator("input[name=\"eaq_mg_ncm3[]\"]").first.fill(eaq_mg_ncm3)
        page.locator("input[name=\"eaq_mg_ncm4[]\"]").first.fill(eaq_mg_ncm4)

        page.locator("a:has(img#ecc-aq-add)").click()
        page.locator("input[name=\"eaq_station_no[]\"]").nth(1).fill(eaq_station_no)
        page.locator("input[name=\"eaq_air_date[]\"]").nth(1).fill(eaq_air_date)
        page.locator("input[name=\"eaq_noise_level[]\"]").nth(1).fill(eaq_noise_level)
        page.locator("input[name=\"eaq_co_mg_ncm[]\"]").nth(1).fill(eaq_co_mg_ncm)
        page.locator("input[name=\"eaq_no_mg_ncm[]\"]").nth(1).fill(eaq_no_mg_ncm)
        page.locator("input[name=\"eaq_particulates_mg_ncm[]\"]").nth(1).fill(eaq_particulates_mg_ncm)
        page.locator("input[name=\"eaq_mg_ncm1[]\"]").nth(1).fill(eaq_mg_ncm1)
        page.locator("input[name=\"eaq_mg_ncm2[]\"]").nth(1).fill(eaq_mg_ncm2)
        page.locator("input[name=\"eaq_mg_ncm3[]\"]").nth(1).fill(eaq_mg_ncm3)
        page.locator("input[name=\"eaq_mg_ncm4[]\"]").nth(1).fill(eaq_mg_ncm4)

        page.pause()

        browser.close()


if __name__ == "__main__":
    main()
