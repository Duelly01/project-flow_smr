"""Default values used to populate the SMR form."""

import json
import os
from pathlib import Path

import gspread

# Module 1: DENR Permits/Licenses/Clearances
pd984_ac_no_permits = "N/A"
pd984_ac_no_issue_date = "2000-01-01"
pd984_ac_no_expiry_date = "2000-01-01"

# Discharge Permit
pd984_po_no_permits = "N/A"
pd984_po_no_issue_date = "2000-01-01"
pd984_po_no_expiry_date = "2000-01-01"

# ECC/CNC Permit
pd1586_ecc_permits = "N/A"
pd1586_ecc_issue_date = "2000-01-01"
pd1586_ecc_expiry_date = "2000-01-01"

# Hazardous Waste Generator ID
ra6969_denr_reg_id_permits = "N/A"
ra6969_denr_reg_id_issue_date = "2000-01-01"
ra6969_denr_reg_id_expiry_date = "2000-01-01"

# Transporter Registration
ra6969_trans_reg_permits = "N/A"
ra6969_trans_reg_issue_date = "2000-01-01"
ra6969_trans_reg_expiry_date = "2000-01-01"

# TSD Registration
ra6969_tsd_reg_permits = "N/A"
ra6969_tsd_reg_issue_date = "2000-01-01"
ra6969_tsd_reg_expiry_date = "2000-01-01"

# CCO Registry
ra6969_cco_permits = "N/A"
ra6969_cco_issue_date = "2000-01-01"
ra6969_cco_expiry_date = "2000-01-01"

# Importation Clearance Number (ICN)
ra6969_icn_permits = "N/A"
ra6969_icn_issue_date = "2000-01-01"
ra6969_icn_expiry_date = "2000-01-01"

# Permit to Transport (PTT)
ra6969_ptt_permits = "N/A"
ra6969_ptt_issue_date = "2000-01-01"
ra6969_ptt_expiry_date = "2000-01-01"

# Small Quantity Importation (SQI)
ra6969_sqi_permits = "N/A"
ra6969_sqi_issue_date = "2000-01-01"
ra6969_sqi_expiry_date = "2000-01-01"

# Priority Chemical List (PCL)
ra6969_pcl_permits = "N/A"
ra6969_pcl_issue_date = "2000-01-01"
ra6969_pcl_expiry_date = "2000-01-01"

#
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
# Other options include Arsenic & As Compounds, Asbestos, Cyanide & CN
# Compounds, Mercury & Hg Compounds, Lead & Pb Compounds, PCBs, ODS,
# Others, and CCO Substance - HFCs.
cco_cas_name = "N/A"
cco_cas_no = "N/A"
cco_trade_name = "N/A"
cco_intended_use = "N/A"
cco_quantity_issued = "N/A"
cco_no_importers = "N/A"
import_clearance_no = "N/A"
qty_requested = "N/A"
qty_received = "N/A"
arrival_date = "2000-01-01"
entry_port = "N/A"
origin_country = "N/A"
manufacture_country = "N/A"
hazardous_waste_code = "A101"
# Other available codes: B201-B208, B299, C301-C305, C399, D401, D404-D406.
generation_hw_class = "N/A"
generation_hw_nature = "Gas"
# Other options: Liquid, Sludge, Solid.
generation_hw_cataloguing = "Toxic (T)"
# Other options include Corrosive (C), Reactive (R), Flammable (F), and
# combinations of these classifications.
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
total_qty_requested = "N/A"
total_qty_received = "N/A"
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
rpe_process_equipment = "N/A"
rpe_location = "N/A"
rpe_operation_hours = "N/A"
rfe_fuel_equipment = "N/A"
rfe_rated_capacity = "N/A"
rfe_location = "N/A"
rfe_fuel_used = "N/A"
rfe_consumend_qty = "N/A"
rfe_operation_hours = "N/A"
rcf_control_facility = "N/A"
rcf_location = "N/A"
rcf_operation_hours = "N/A"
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

report_year = "2026"
report_quarter = "4th Quarter"


GOOGLE_SHEET_TABS = (
    "Company Mastersheet",
    "Module 1: Company Directory",
    "Module 2: RA 6969",
    "Module 3: RA 9275",
    "Module 4: RA 8749 (Air Pollution)",
    "Module 5: PD 1586",
)

DEFAULT_GOOGLE_SHEET_ID = "17rP5gMgMhnkvLpFeBKgzOGZmFRsOL6m5rwT41Surqh4"


def load_from_google_sheet() -> dict[str, list[list[str]]]:
    """Load raw rows from the configured Google Sheet tabs."""
    spreadsheet_id = os.environ.get("GOOGLE_SHEETS_ID") or DEFAULT_GOOGLE_SHEET_ID
    if not spreadsheet_id:
        return {}

    # Loads the Google Cloud API Account Credentials
    credentials_path = Path(
        os.environ.get(
            "GOOGLE_APPLICATION_CREDENTIALS",
            Path(__file__).with_name("credentials.json"),
        )
    )

    # Error handling if the google application credentials is not found
    if not credentials_path.is_file():
        raise FileNotFoundError(
            f"Google service-account credentials not found: {credentials_path}"
        )

    with credentials_path.open(encoding="utf-8-sig") as credentials_file:
        credentials_info = json.load(credentials_file)

    client = gspread.service_account_from_dict(
        credentials_info,
        scopes=["https://www.googleapis.com/auth/spreadsheets.readonly"],
    )
    spreadsheet = client.open_by_key(spreadsheet_id)

    worksheets = {worksheet.title: worksheet for worksheet in spreadsheet.worksheets()}
    missing_tabs = [name for name in GOOGLE_SHEET_TABS if name not in worksheets]
    if missing_tabs:
        raise ValueError(
            "Google Sheet is missing required tabs: " + ", ".join(missing_tabs)
        )

    return {
        name: worksheets[name].get_all_values()
        for name in GOOGLE_SHEET_TABS
    }