from pathlib import Path

from playwright.sync_api import Page, sync_playwright

import variables
from sheet_inspector import print_worksheet_data


def load_credentials() -> tuple[str, str, str]:
    credentials_path = Path(__file__).with_name("credentials.json")
    if not credentials_path.is_file():
        raise FileNotFoundError(
            f"Create {credentials_path} with email and password fields."
        )

    import json

    with credentials_path.open(encoding="utf-8-sig") as credentials_file:
        credentials = json.load(credentials_file)

    email = credentials.get("email")
    password = credentials.get("password")
    company = credentials.get("company")
    if not email or not password:
        raise ValueError("Set both email and password in credentials.json.")
    if not isinstance(company, str) or not company.strip():
        raise ValueError("Set a non-empty company name in credentials.json.")

    return email, password, company


def fill_hazardous_waste_generation(
    page: Page, hazardous_waste_rows: list[dict[str, str]]
) -> None:
    for row_number, values in enumerate(hazardous_waste_rows, start=1):
        page.locator("a:has(img#hw-generation-add)").click()
        row_selector = f"#hw_generation_row_{row_number}"
        page.locator(
            f'{row_selector} [id="generation_hw_no[]"]'
        ).select_option(values["hazardous_waste_code"])
        page.locator(
            f'{row_selector} input[name="generation_hw_class[]"]'
        ).fill(values["generation_hw_class"])
        page.locator(
            f'{row_selector} [id="generation_hw_nature[]"]'
        ).select_option(values["generation_hw_nature"])
        page.locator(
            f'{row_selector} [id="generation_hw_cataloguing[]"]'
        ).select_option(values["generation_hw_cataloguing"])
        page.locator(
            f'{row_selector} input[name="generation_hw_prev_report_qty[]"]'
        ).fill(values["generation_hw_prev_report_qty"])
        page.locator(
            f'{row_selector} input[name="generation_hw_generated_qty[]"]'
        ).fill(values["generation_hw_generated_qty"])


def fill_hazardous_waste_treatment(
    page: Page, hazardous_waste_rows: list[dict[str, str]]
) -> None:
    for row_index, values in enumerate(hazardous_waste_rows):
        page.locator("a:has(img#hw-wstd-add)").click()
        page.locator('[id="wstd_hw_no[]"]').nth(row_index).select_option(
            values["hazardous_waste_code"]
        )
        page.locator('[id="wstd_hw_class[]"]').nth(row_index).fill(
            values["generation_hw_class"]
        )
        page.locator('input[name="wstd_hw_treated_qty[]"]').nth(row_index).fill(
            variables.wstd_hw_treated_qty
        )
        page.locator('input[name="wstd_tsd_location[]"]').nth(row_index).fill(
            variables.wstd_tsd_location
        )
        page.locator('input[name="wstd_storage_name[]"]').nth(row_index).fill(
            variables.wstd_storage_name
        )
        page.locator('input[name="wstd_storage_method[]"]').nth(row_index).fill(
            variables.wstd_storage_method
        )
        page.locator('input[name="wstd_transporter_id[]"]').nth(row_index).fill(
            variables.wstd_transporter_id
        )
        page.locator('input[name="wstd_transporter_name[]"]').nth(row_index).fill(
            variables.wstd_transporter_name
        )
        page.locator('input[name="wstd_transporter_date[]"]').nth(row_index).fill(
            variables.wstd_transporter_date
        )
        page.locator('input[name="wstd_treater_id[]"]').nth(row_index).fill(
            variables.wstd_treater_id
        )
        page.locator('input[name="wstd_treater_name[]"]').nth(row_index).fill(
            variables.wstd_treater_name
        )
        page.locator('input[name="wstd_treater_method[]"]').nth(row_index).fill(
            variables.wstd_treater_method
        )
        page.locator('input[name="wstd_treater_date[]"]').nth(row_index).fill(
            variables.wstd_treater_date
        )
        page.locator('input[name="wstd_disposal_id[]"]').nth(row_index).fill(
            variables.wstd_disposal_id
        )
        page.locator('input[name="wstd_disposal_name[]"]').nth(row_index).fill(
            variables.wstd_disposal_name
        )
        page.locator('input[name="wstd_disposal_method[]"]').nth(row_index).fill(
            variables.wstd_disposal_method
        )
        page.locator('input[name="wstd_disposal_date[]"]').nth(row_index).fill(
            variables.wstd_disposal_date
        )


def main() -> None:
    email, password, company = load_credentials()
    google_sheet_data = variables.load_from_google_sheet()
    print_worksheet_data(google_sheet_data, company)
    variables.load_module_1_company_values(company, google_sheet_data)
    is_importer, is_hazardous_waste_treater = variables.load_module_2_flags(
        company, google_sheet_data
    )
    hazardous_waste_rows = variables.load_module_2_hazardous_waste_rows(
        company, google_sheet_data
    )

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
        page.locator("#date_year").select_option(variables.report_year)
        page.locator("#date_quarter").select_option(variables.report_quarter)

        # Module 1: General Information
        page.locator("#pd984_ac_no_permits").fill(variables.pd984_ac_no_permits)
        page.locator("#pd984_ac_no_issue_date").fill(variables.pd984_ac_no_issue_date)
        page.locator("#pd984_ac_no_expiry_date").fill(variables.pd984_ac_no_expiry_date)

        page.locator("#pd984_po_no_permits").fill(variables.pd984_po_no_permits)
        page.locator("#pd984_po_no_issue_date").fill(variables.pd984_po_no_issue_date)
        page.locator("#pd984_po_no_expiry_date").fill(variables.pd984_po_no_expiry_date)

        # ECC/CNC Information Input
        page.locator('input[name="pd1586_ecc_permits[]"]').fill(variables.pd1586_ecc_permits)
        page.locator('input[name="pd1586_ecc_issue_date[]"]').fill(variables.pd1586_ecc_issue_date)
        page.locator('input[name="pd1586_ecc_expiry_date[]"]').fill(variables.pd1586_ecc_expiry_date)

        page.locator("#ra6969_denr_reg_id_permits").fill(variables.ra6969_denr_reg_id_permits)
        page.locator("#ra6969_denr_reg_id_issue_date").fill(variables.ra6969_denr_reg_id_issue_date)
        page.locator("#ra6969_denr_reg_id_expiry_date").fill(variables.ra6969_denr_reg_id_expiry_date)
        page.locator("#ra6969_trans_reg_permits").fill(variables.ra6969_trans_reg_permits)
        page.locator("#ra6969_trans_reg_issue_date").fill(variables.ra6969_trans_reg_issue_date)
        page.locator("#ra6969_trans_reg_expiry_date").fill(variables.ra6969_trans_reg_expiry_date)
        page.locator("#ra6969_tsd_reg_permits").fill(variables.ra6969_tsd_reg_permits)
        page.locator("#ra6969_tsd_reg_issue_date").fill(variables.ra6969_tsd_reg_issue_date)
        page.locator("#ra6969_tsd_reg_expiry_date").fill(variables.ra6969_tsd_reg_expiry_date)
        page.locator('input[name="ra6969_cco_permits[]"]').fill(variables.ra6969_cco_permits)
        page.locator('input[name="ra6969_cco_issue_date[]"]').fill(variables.ra6969_cco_issue_date)
        page.locator('input[name="ra6969_cco_expiry_date[]"]').fill(variables.ra6969_cco_expiry_date)
        page.locator('input[name="ra6969_icn_permits[]"]').fill(variables.ra6969_icn_permits)
        page.locator('input[name="ra6969_icn_issue_date[]"]').fill(variables.ra6969_icn_issue_date)
        page.locator('input[name="ra6969_icn_expiry_date[]"]').fill(variables.ra6969_icn_expiry_date)
        page.locator('input[name="ra6969_ptt_permits[]"]').fill(variables.ra6969_ptt_permits)
        page.locator('input[name="ra6969_ptt_issue_date[]"]').fill(variables.ra6969_ptt_issue_date)
        page.locator('input[name="ra6969_ptt_expiry_date[]"]').fill(variables.ra6969_ptt_expiry_date)
        page.locator('input[name="ra6969_sqi_permits[]"]').fill(variables.ra6969_sqi_permits)
        page.locator('input[name="ra6969_sqi_issue_date[]"]').fill(variables.ra6969_sqi_issue_date)
        page.locator('input[name="ra6969_sqi_expiry_date[]"]').fill(variables.ra6969_sqi_expiry_date)
        page.locator('input[name="ra6969_pcl_permits[]"]').fill(variables.ra6969_pcl_permits)
        page.locator('input[name="ra6969_pcl_issue_date[]"]').fill(variables.ra6969_pcl_issue_date)
        page.locator('input[name="ra6969_pcl_expiry_date[]"]').fill(variables.ra6969_pcl_expiry_date)
        
        page.locator(".row.ra6969-piccs-row > div:nth-child(3)").click()
        page.locator('input[name="ra6969_piccs_permits[]"]').fill(variables.ra6969_piccs_permits)
        page.locator('input[name="ra6969_piccs_issue_date[]"]').fill(variables.ra6969_piccs_issue_date)
        page.locator('input[name="ra6969_piccs_expiry_date[]"]').fill(variables.ra6969_piccs_expiry_date)
        page.locator('input[name="ra6969_pmpin_permits[]"]').fill(variables.ra6969_pmpin_permits)
        page.locator('input[name="ra6969_pmpin_issue_date[]"]').fill(variables.ra6969_pmpin_issue_date)
        page.locator('input[name="ra6969_pmpin_expiry_date[]"]').fill(variables.ra6969_pmpin_expiry_date)
        page.locator("#ra8749_ac_no_permits").fill(variables.ra8749_ac_no_permits)
        page.locator("#ra8749_ac_no_issue_date").fill(variables.ra8749_ac_no_issue_date)
        page.locator("#ra8749_ac_no_expiry_date").fill(variables.ra8749_ac_no_expiry_date)
        page.locator("#ra8749_pnp_permits").fill(variables.ra8749_pnp_permits)
        page.locator("#ra8749_pnp_issue_date").fill(variables.ra8749_pnp_issue_date)
        page.locator("#ra8749_pnp_expiry_date").fill(variables.ra8749_pnp_expiry_date)
        page.locator("#avg_operating_hours_day").fill(variables.avg_operating_hours_day)
        page.locator("#avg_operating_days_week").fill(variables.avg_operating_days_week)
        page.locator("#avg_operating_shift_day").fill(variables.avg_operating_shift_day)
        page.locator("#max_operating_hours_day").fill(variables.max_operating_hours_day)
        page.locator("#max_operating_days_week").fill(variables.max_operating_days_week)
        page.locator("#max_operating_shift_day").fill(variables.max_operating_shift_day)
        page.locator("#avg_prod_output").fill(variables.avg_prod_output)
        page.locator("#total_prod_output_quarter").fill(variables.total_prod_output_quarter)
        page.locator("#total_water_quarter").fill(variables.total_water_quarter)
        page.locator("#total_electric_quarter").fill(variables.total_electric_quarter)
        page.get_by_role("button", name="SAVE PAGE").click()

        # Question before proceeding Module 2
        # Question 1
        if is_importer:
            page.get_by_role("radio", name="Yes     No").first.click()
        else:
            page.get_by_role("radio").nth(1).click()
        # Question 2
        if is_hazardous_waste_treater:
            page.get_by_role("radio", name="Yes     No").nth(1).click()
        else:
            page.get_by_role("radio").nth(3).click()
        page.get_by_role("button", name="Proceed to Module").click()


        # Module 2: RA 6969

        # A. CCO Report - Dependent if they are an importer or not
        if is_importer:
            page.locator("a:has(img#cco-report-add)").click()
            page.locator("#cco_report_row_1 [id=\"cco_substance[]\"]").select_option(variables.cco_report_row_1)
            page.locator("#cco_report_row_1 input[name=\"cas_name[]\"]").fill(variables.cco_cas_name)
            page.locator("#cco_report_row_1 input[name=\"cas_no[]\"]").fill(variables.cco_cas_no)
            page.locator("#cco_report_row_1 input[name=\"trade_name[]\"]").fill(variables.cco_trade_name)
            page.locator("#cco_report_row_1 input[name=\"intended_use[]\"]").fill(variables.cco_intended_use)
            page.locator("#cco_report_row_1 input[name=\"quantity_issued[]\"]").fill(variables.cco_quantity_issued)

            page.locator("a:has(img#cco-importers-add)").click()
            page.locator("input[name=\"cco_no_importers[]\"]").first.fill(variables.cco_no_importers)
            page.locator("input[name=\"import_clearance_no[]\"]").first.fill(variables.import_clearance_no)
            page.locator("input[name=\"qty_requested[]\"]").first.fill(variables.qty_requested)
            page.locator("input[name=\"qty_received[]\"]").first.fill(variables.qty_received)
            page.locator("input[name=\"arrival_date[]\"]").first.fill(variables.arrival_date)
            page.locator("input[name=\"entry_port[]\"]").first.fill(variables.entry_port)
            page.locator("input[name=\"origin_country[]\"]").first.fill(variables.origin_country)
            page.locator("input[name=\"manufacture_country[]\"]").first.fill(variables.manufacture_country)

            page.locator("#total_qty_requested").fill(variables.total_qty_requested)
            page.locator("#total_qty_received").fill(variables.total_qty_received)


        # B. Hazardous Waste Generator - Constantly present
        fill_hazardous_waste_generation(page, hazardous_waste_rows)
        fill_hazardous_waste_treatment(page, hazardous_waste_rows)

        page.locator("a:has(img#hw-storage-add)").click()
        page.locator("input[name=\"sai_date_conducted[]\"]").first.fill(variables.sai_date_conducted)
        page.locator("input[name=\"sai_area_inspected[]\"]").first.fill(variables.sai_area_inspected)
        page.locator("input[name=\"sai_findings[]\"]").first.fill(variables.sai_findings)
        page.locator("input[name=\"sai_corrective_action[]\"]").first.fill(variables.sai_corrective_action)

        page.get_by_role("button", name="SAVE PAGE").click()

        # Module 3: RA 9275

        # Water Pollution Data
        page.locator("#domestic_wastewater").fill(variables.domestic_wastewater)
        page.locator("#cooling_water").fill(variables.cooling_water)
        page.locator("#wash_water_equipment").fill(variables.wash_water_equipment)
        page.locator("#process_wastewater").fill(variables.process_wastewater)
        page.locator("#water_pollution_others_lbl").fill(variables.water_pollution_others_label)
        page.locator("#water_pollution_others").fill(variables.water_pollution_others)
        page.locator("#wash_water_floor").fill(variables.wash_water_floor)

        # Record Cost of Treatment
        page.locator("#employed_person_count_m1").fill(variables.employed_person_count_m1)
        page.locator("#employed_person_count_m2").fill(variables.employed_person_count_m2)
        page.locator("#employed_person_count_m3").fill(variables.employed_person_count_m3)
        page.locator("#employed_person_cost_m1").fill(variables.employed_person_cost_m1)
        page.locator("#employed_person_cost_m2").fill(variables.employed_person_cost_m2)
        page.locator("#employed_person_cost_m3").fill(variables.employed_person_cost_m3)
        page.locator("#wtp_chemical_cost_m1").fill(variables.wtp_chemical_cost_m1)
        page.locator("#wtp_chemical_cost_m2").fill(variables.wtp_chemical_cost_m2)
        page.locator("#wtp_chemical_cost_m3").fill(variables.wtp_chemical_cost_m3)
        page.locator("#wtp_utility_cost_m1").fill(variables.wtp_utility_cost_m1)
        page.locator("#wtp_utility_cost_m2").fill(variables.wtp_utility_cost_m2)
        page.locator("#wtp_utility_cost_m3").fill(variables.wtp_utility_cost_m3)
        page.locator("#wtp_administrative_cost_m1").fill(variables.wtp_administrative_cost_m1)
        page.locator("#wtp_administrative_cost_m2").fill(variables.wtp_administrative_cost_m2)
        page.locator("#wtp_administrative_cost_m3").fill(variables.wtp_administrative_cost_m3)
        page.locator("#wtp_laboratory_cost_m1").fill(variables.wtp_laboratory_cost_m1)
        page.locator("#wtp_laboratory_cost_m2").fill(variables.wtp_laboratory_cost_m2)
        page.locator("#wtp_laboratory_cost_m3").fill(variables.wtp_laboratory_cost_m3)
        page.locator("#wtp_investments_m1").fill(variables.wtp_investments_m1)
        page.locator("#wtp_investments_m2").fill(variables.wtp_investments_m2)
        page.locator("#wtp_investments_m3").fill(variables.wtp_investments_m3)
        page.locator("#wtp_investment_cost_m1").fill(variables.wtp_investment_cost_m1)
        page.locator("#wtp_investment_cost_m2").fill(variables.wtp_investment_cost_m2)
        page.locator("#wtp_investment_cost_m3").fill(variables.wtp_investment_cost_m3)

        # WTP Discharge Location
        page.locator('input[name="wpwd_outlet_location[]"]').fill(variables.wpwd_outlet_location)
        page.locator('input[name="wpwd_water_body_name[]"]').fill(variables.wpwd_water_body_name)

        # Detailed Report of Wastewater Characteristics for Conventional Pollutants
        page.locator("#wcp_name").fill(variables.wcp_name)
        page.locator("#wcp_unit").fill(variables.wcp_unit)
        page.locator("input[name=\"wcp_outlet_no[]\"]").first.fill(variables.wcp_outlet_no)
        page.locator("input[name=\"wcp_pollution_date[]\"]").first.fill(variables.wcp_pollution_date)
        page.locator("input[name=\"wcp_flow_rate[]\"]").first.fill(variables.wcp_flow_rate)
        page.locator("input[name=\"wcp_bod[]\"]").first.fill(variables.wcp_bod)
        page.locator("input[name=\"wcp_tss[]\"]").first.fill(variables.wcp_tss)
        page.locator("input[name=\"wcp_color[]\"]").first.fill(variables.wcp_color)
        page.locator("input[name=\"wcp_ph[]\"]").first.fill(variables.wcp_ph)
        page.locator("input[name=\"wcp_oil_grease[]\"]").first.fill(variables.wcp_oil_grease)
        page.locator("input[name=\"wcp_temp_rise[]\"]").first.fill(variables.wcp_temp_rise)
        page.locator("input[name=\"wcp_name_unit[]\"]").first.fill(variables.wcp_name_unit)

        page.locator("a:has(img#wp-cp-add)").click()
        page.locator("input[name=\"wcp_outlet_no[]\"]").nth(1).fill(variables.wcp_outlet_no)
        page.locator("input[name=\"wcp_pollution_date[]\"]").nth(1).fill(variables.wcp_pollution_date)
        page.locator("input[name=\"wcp_flow_rate[]\"]").nth(1).fill(variables.wcp_flow_rate)
        page.locator("input[name=\"wcp_bod[]\"]").nth(1).fill(variables.wcp_bod)
        page.locator("input[name=\"wcp_tss[]\"]").nth(1).fill(variables.wcp_tss)
        page.locator("input[name=\"wcp_color[]\"]").nth(1).fill(variables.wcp_color)
        page.locator("input[name=\"wcp_ph[]\"]").nth(1).fill(variables.wcp_ph)
        page.locator("input[name=\"wcp_oil_grease[]\"]").nth(1).fill(variables.wcp_oil_grease)
        page.locator("input[name=\"wcp_temp_rise[]\"]").nth(1).fill(variables.wcp_temp_rise)
        page.locator("input[name=\"wcp_name_unit[]\"]").nth(1).fill(variables.wcp_name_unit)

        # Detailed Report of Wastewater Characteristics for Other Pollutants
        page.locator("#wop_name1").fill(variables.wop_name1)
        page.locator("#wop_name2").fill(variables.wop_name2)
        page.locator("#wop_name3").fill(variables.wop_name3)
        page.locator("#wop_name4").fill(variables.wop_name4)
        page.locator("#wop_name5").fill(variables.wop_name5)
        page.locator("#wop_name6").fill(variables.wop_name6)
        page.locator("#wop_name7").fill(variables.wop_name7)
        page.locator("#wop_unit1").fill(variables.wop_unit1)
        page.locator("#wop_unit2").fill(variables.wop_unit2)
        page.locator("#wop_unit3").fill(variables.wop_unit3)
        page.locator("#wop_unit4").fill(variables.wop_unit4)
        page.locator("#wop_unit5").fill(variables.wop_unit5)
        page.locator("#wop_unit6").fill(variables.wop_unit6)
        page.locator("#wop_unit7").fill(variables.wop_unit7)

        page.locator("input[name=\"wop_outlet_no[]\"]").fill(variables.wop_outlet_no)
        page.locator("input[name=\"wop_date[]\"]").fill(variables.wop_date)
        page.locator("input[name=\"wop_flow_rate[]\"]").fill(variables.wop_flow_rate)
        page.locator("input[name=\"wop_name_unit1[]\"]").fill(variables.wop_name_unit1)
        page.locator("input[name=\"wop_name_unit2[]\"]").fill(variables.wop_name_unit2)
        page.locator("input[name=\"wop_name_unit3[]\"]").fill(variables.wop_name_unit3)
        page.locator("input[name=\"wop_name_unit4[]\"]").fill(variables.wop_name_unit4)
        page.locator("input[name=\"wop_name_unit5[]\"]").fill(variables.wop_name_unit5)
        page.locator("input[name=\"wop_name_unit6[]\"]").fill(variables.wop_name_unit6)
        page.locator("input[name=\"wop_name_unit7[]\"]").fill(variables.wop_name_unit7)

        page.locator("a:has(img#wp-op-add)").click()
        page.locator("input[name=\"wop_outlet_no[]\"]").nth(1).fill(variables.wop_outlet_no)
        page.locator("input[name=\"wop_date[]\"]").nth(1).fill(variables.wop_date)
        page.locator("input[name=\"wop_flow_rate[]\"]").nth(1).fill(variables.wop_flow_rate)
        page.locator("input[name=\"wop_name_unit1[]\"]").nth(1).fill(variables.wop_name_unit1)
        page.locator("input[name=\"wop_name_unit2[]\"]").nth(1).fill(variables.wop_name_unit2)
        page.locator("input[name=\"wop_name_unit3[]\"]").nth(1).fill(variables.wop_name_unit3)
        page.locator("input[name=\"wop_name_unit4[]\"]").nth(1).fill(variables.wop_name_unit4)
        page.locator("input[name=\"wop_name_unit5[]\"]").nth(1).fill(variables.wop_name_unit5)
        page.locator("input[name=\"wop_name_unit6[]\"]").nth(1).fill(variables.wop_name_unit6)
        page.locator("input[name=\"wop_name_unit7[]\"]").nth(1).fill(variables.wop_name_unit7)

        page.get_by_role("button", name="SAVE PAGE").click()

        # Module 4: RA 8749
        # Summary of APSE/APCF
        # Process Equipment
        page.locator("input[name=\"rpe_process_equipment[]\"]").first.fill(variables.rpe_process_equipment)
        page.locator("input[name=\"rpe_location[]\"]").first.fill(variables.rpe_location)
        page.locator("input[name=\"rpe_operation_hours[]\"]").first.fill(variables.rpe_operation_hours)

        page.locator("a:has(img#ap-pe-add)").click()
        page.locator("input[name=\"rpe_process_equipment[]\"]").nth(1).fill(variables.rpe_process_equipment)
        page.locator("input[name=\"rpe_location[]\"]").nth(1).fill(variables.rpe_location)
        page.locator("input[name=\"rpe_operation_hours[]\"]").nth(1).fill(variables.rpe_operation_hours)

        # Fuel Burning Equipment
        page.locator("input[name=\"rfe_fuel_equipment[]\"]").first.fill(variables.rfe_fuel_equipment)
        page.locator("input[name=\"rfe_rated_capacity[]\"]").first.fill(variables.rfe_rated_capacity)
        page.locator("input[name=\"rfe_location[]\"]").first.fill(variables.rfe_location)
        page.locator("input[name=\"rfe_fuel_used[]\"]").first.fill(variables.rfe_fuel_used)
        page.locator("input[name=\"rfe_consumend_qty[]\"]").first.fill(variables.rfe_consumend_qty)
        page.locator("input[name=\"rfe_operation_hours[]\"]").first.fill(variables.rfe_operation_hours)

        page.locator("a:has(img#ap-fe-add)").click()
        page.locator("input[name=\"rfe_fuel_equipment[]\"]").nth(1).fill(variables.rfe_fuel_equipment)
        page.locator("input[name=\"rfe_rated_capacity[]\"]").nth(1).fill(variables.rfe_rated_capacity)
        page.locator("input[name=\"rfe_location[]\"]").nth(1).fill(variables.rfe_location)
        page.locator("input[name=\"rfe_fuel_used[]\"]").nth(1).fill(variables.rfe_fuel_used)
        page.locator("input[name=\"rfe_consumend_qty[]\"]").nth(1).fill(variables.rfe_consumend_qty)
        page.locator("input[name=\"rfe_operation_hours[]\"]").nth(1).fill(variables.rfe_operation_hours)

        # Pollution Control Facility
        page.locator("input[name=\"rcf_control_facility[]\"]").first.fill(
            variables.rcf_control_facility
        )
        page.locator("input[name=\"rcf_location[]\"]").first.fill(variables.rcf_location)
        page.locator("input[name=\"rcf_operation_hours[]\"]").first.fill(
            variables.rcf_operation_hours
        )

        page.locator("a:has(img#ap-pc-add)").click()
        page.locator("input[name=\"rcf_control_facility[]\"]").nth(1).fill(
            variables.rcf_control_facility
        )
        page.locator("input[name=\"rcf_location[]\"]").nth(1).fill(variables.rcf_location)
        page.locator("input[name=\"rcf_operation_hours[]\"]").nth(1).fill(
            variables.rcf_operation_hours
        )

        # Record Cost of Treatment

        page.locator("input[name=\"salary_cost_m1[]\"]").fill(variables.salary_cost_m1)
        page.locator("input[name=\"salary_cost_m2[]\"]").fill(variables.salary_cost_m2)
        page.locator("input[name=\"salary_cost_m3[]\"]").fill(variables.salary_cost_m3)
        page.locator("input[name=\"water_total_m1[]\"]").fill(variables.water_total_m1)
        page.locator("input[name=\"water_total_m2[]\"]").fill(variables.water_total_m2)
        page.locator("input[name=\"water_total_m3[]\"]").fill(variables.water_total_m3)
        page.locator("input[name=\"chemical_total_m1[]\"]").fill(variables.chemical_total_m1)
        page.locator("input[name=\"chemical_total_m2[]\"]").fill(variables.chemical_total_m2)
        page.locator("input[name=\"chemical_total_m3[]\"]").fill(variables.chemical_total_m3)
        page.locator("input[name=\"electricity_total_m1[]\"]").fill(variables.electricity_total_m1)
        page.locator("input[name=\"electricity_total_m2[]\"]").fill(variables.electricity_total_m2)
        page.locator("input[name=\"electricity_total_m3[]\"]").fill(variables.electricity_total_m3)
        page.locator("input[name=\"administrative_cost_m1[]\"]").fill(
            variables.administrative_cost_m1
        )
        page.locator("input[name=\"administrative_cost_m2[]\"]").fill(
            variables.administrative_cost_m2
        )
        page.locator("input[name=\"administrative_cost_m3[]\"]").fill(
            variables.administrative_cost_m3
        )
        page.locator("input[name=\"laboratory_cost_m1[]\"]").fill(variables.laboratory_cost_m1)
        page.locator("input[name=\"laboratory_cost_m2[]\"]").fill(variables.laboratory_cost_m2)
        page.locator("input[name=\"laboratory_cost_m3[]\"]").fill(variables.laboratory_cost_m3)
        page.locator("input[name=\"improvement_m1[]\"]").fill(variables.improvement_m1)
        page.locator("input[name=\"improvement_m2[]\"]").fill(variables.improvement_m2)
        page.locator("input[name=\"improvement_m3[]\"]").fill(variables.improvement_m3)
        page.locator("input[name=\"improvement_cost_m1[]\"]").fill(variables.improvement_cost_m1)
        page.locator("input[name=\"improvement_cost_m2[]\"]").fill(variables.improvement_cost_m2)
        page.locator("input[name=\"improvement_cost_m3[]\"]").fill(variables.improvement_cost_m3)

        # Detailed Report of Air Emission Characteristics

        page.locator("#rae_name1").fill(variables.rae_name1)
        page.locator("#rae_name2").fill(variables.rae_name2)
        page.locator("#rae_name3").fill(variables.rae_name3)
        page.locator("input[name=\"rae_pcf_no[]\"]").fill(variables.rae_pcf_no)
        page.locator("input[name=\"rae_emission_date[]\"]").fill(variables.rae_emission_date)
        page.locator("input[name=\"rae_flow_rate[]\"]").fill(variables.rae_flow_rate)
        page.locator("input[name=\"rae_co[]\"]").fill(variables.rae_co)
        page.locator("input[name=\"rae_ro[]\"]").fill(variables.rae_ro)
        page.locator("input[name=\"rae_particulates[]\"]").fill(variables.rae_particulates)
        page.locator("input[name=\"rae_sox[]\"]").fill(variables.rae_sox)
        page.locator("input[name=\"rae_mg_cnm1[]\"]").fill(variables.rae_mg_cnm1)
        page.locator("input[name=\"rae_mg_cnm2[]\"]").fill(variables.rae_mg_cnm2)
        page.locator("input[name=\"rae_mg_cnm3[]\"]").fill(variables.rae_mg_cnm3)

        page.get_by_role("button", name="SAVE PAGE").click()

        # Module 5: PD 1586

        page.locator("#eaq_name1").fill(variables.eaq_name1)
        page.locator("#eaq_name2").fill(variables.eaq_name2)
        page.locator("#eaq_name3").fill(variables.eaq_name3)
        page.locator("#eaq_name4").fill(variables.eaq_name4)
        page.locator("input[name=\"eaq_station_no[]\"]").first.fill(variables.eaq_station_no)
        page.locator("input[name=\"eaq_air_date[]\"]").first.fill(variables.eaq_air_date)
        page.locator("input[name=\"eaq_noise_level[]\"]").first.fill(variables.eaq_noise_level)
        page.locator("input[name=\"eaq_co_mg_ncm[]\"]").first.fill(variables.eaq_co_mg_ncm)
        page.locator("input[name=\"eaq_particulates_mg_ncm[]\"]").first.fill(variables.eaq_particulates_mg_ncm)
        page.locator("input[name=\"eaq_mg_ncm1[]\"]").first.fill(variables.eaq_mg_ncm1)
        page.locator("input[name=\"eaq_mg_ncm2[]\"]").first.fill(variables.eaq_mg_ncm2)
        page.locator("input[name=\"eaq_mg_ncm3[]\"]").first.fill(variables.eaq_mg_ncm3)
        page.locator("input[name=\"eaq_mg_ncm4[]\"]").first.fill(variables.eaq_mg_ncm4)

        page.locator("a:has(img#ecc-aq-add)").click()
        page.locator("input[name=\"eaq_station_no[]\"]").nth(1).fill(variables.eaq_station_no)
        page.locator("input[name=\"eaq_air_date[]\"]").nth(1).fill(variables.eaq_air_date)
        page.locator("input[name=\"eaq_noise_level[]\"]").nth(1).fill(variables.eaq_noise_level)
        page.locator("input[name=\"eaq_co_mg_ncm[]\"]").nth(1).fill(variables.eaq_co_mg_ncm)
        page.locator("input[name=\"eaq_no_mg_ncm[]\"]").nth(1).fill(variables.eaq_no_mg_ncm)
        page.locator("input[name=\"eaq_particulates_mg_ncm[]\"]").nth(1).fill(variables.eaq_particulates_mg_ncm)
        page.locator("input[name=\"eaq_mg_ncm1[]\"]").nth(1).fill(variables.eaq_mg_ncm1)
        page.locator("input[name=\"eaq_mg_ncm2[]\"]").nth(1).fill(variables.eaq_mg_ncm2)
        page.locator("input[name=\"eaq_mg_ncm3[]\"]").nth(1).fill(variables.eaq_mg_ncm3)
        page.locator("input[name=\"eaq_mg_ncm4[]\"]").nth(1).fill(variables.eaq_mg_ncm4)

        page.pause()

        browser.close()


if __name__ == "__main__":
    main()
