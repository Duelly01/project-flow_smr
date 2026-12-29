"""Default values used to populate the SMR form."""

import json
import os
import re
from datetime import datetime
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

# PICCS (always N/A for now, since PICCS is no longer used in the Philippines)
ra6969_piccs_permits = "N/A"
ra6969_piccs_issue_date = "2000-01-01"
ra6969_piccs_expiry_date = "2000-01-01"

# PMPIN
ra6969_pmpin_permits = "N/A"
ra6969_pmpin_issue_date = "2000-01-01"
ra6969_pmpin_expiry_date = "2000-01-01"

# RA 8749 (Clean Air Act) Permits
ra8749_ac_no_permits = "N/A"
ra8749_ac_no_issue_date = "2000-01-01"
ra8749_ac_no_expiry_date = "2000-01-01"

# Permit to Operate
ra8749_pnp_permits = "N/A"
ra8749_pnp_issue_date = "2000-01-01"
ra8749_pnp_expiry_date = "2000-01-01"

# Operation
avg_operating_hours_day = "N/A"
avg_operating_days_week = "N/A"
avg_operating_shift_day = "N/A"
max_operating_hours_day = "N/A"
max_operating_days_week = "N/A"
max_operating_shift_day = "N/A"

# Operation/Production/Quality
avg_prod_output = "N/A"
total_prod_output_quarter = "N/A"
total_water_quarter = "N/A"
total_electric_quarter = "N/A"

# Module 2: RA 6969

# These variables are only used if the client is a transporter.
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

# B. Hazardous Waste Generator
hazardous_waste_code = "A101"
generation_hw_class = "N/A"
generation_hw_nature = "Gas"
# Other options: Liquid, Sludge, Solid.
generation_hw_cataloguing = "Toxic (T)"
# Other options include Corrosive (C), Reactive (R), Flammable (F), and combinations.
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
domestic_wastewater = ""
cooling_water = ""
wash_water_equipment = ""
process_wastewater = ""
water_pollution_others_label = ""
water_pollution_others = ""
wash_water_floor = ""
wpwd_outlet_location = "N/A"
wpwd_water_body_name = "N/A"
wcp_name = ""
wcp_unit = ""
wcp_outlet_no = ""
wcp_pollution_date = ""
wcp_flow_rate = ""
wcp_bod = ""
wcp_tss = ""
wcp_color = ""
wcp_ph = ""
wcp_oil_grease = ""
wcp_temp_rise = ""
wcp_name_unit = ""
wop_name1 = ""
wop_name2 = ""
wop_name3 = ""
wop_name4 = ""
wop_name5 = ""
wop_name6 = ""
wop_name7 = ""
wop_unit1 = ""
wop_unit2 = ""
wop_unit3 = ""
wop_unit4 = ""
wop_unit5 = ""
wop_unit6 = ""
wop_unit7 = ""
wop_outlet_no = ""
wop_date = ""
wop_flow_rate = ""
wop_name_unit1 = ""
wop_name_unit2 = ""
wop_name_unit3 = ""
wop_name_unit4 = ""
wop_name_unit5 = ""
wop_name_unit6 = ""
wop_name_unit7 = ""
rpe_process_equipment = "N/A"
rpe_location = "N/A"
rpe_operation_hours = "N/A"
rfe_fuel_equipment = "N/A"
rfe_rated_capacity = "N/A"
rfe_location = "N/A"
rfe_fuel_used = "N/A"
rfe_consumend_qty = "N/A"
rfe_operation_hours = "N/A"
rcf_control_facility = ""
rcf_location = ""
rcf_operation_hours = ""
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
rae_name1 = ""
rae_name2 = ""
rae_name3 = ""
rae_pcf_no = ""
rae_emission_date = ""
rae_flow_rate = ""
rae_co = ""
rae_ro = ""
rae_particulates = ""
rae_sox = ""
rae_mg_cnm1 = ""
rae_mg_cnm2 = ""
rae_mg_cnm3 = ""
eaq_name1 = "TSP"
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
sw_avg_quantity_generated_recyclable = ""
sw_avg_quantity_generated_biodegradable = ""
sw_avg_quantity_generated_residual = ""
sw_total_quantity_generated_recyclable = ""
sw_total_quantity_generated_biodegradable = ""
sw_total_quantity_generated_residual = ""
sw_avg_quantity_collected_recyclable = ""
sw_avg_quantity_collected_biodegradable = ""
sw_avg_quantity_collected_residual = ""
sw_total_quantity_collected_recyclable = ""
sw_total_quantity_collected_biodegradable = ""
sw_total_quantity_collected_residual = ""
sw_collecting_entity_recyclable = ""
sw_collecting_entity_biodegradable = ""
sw_collecting_entity_residual = ""
sw_mgmt_plan_desc = ""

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



MODULE_1_COLUMN_TO_VARIABLE = {
    "Discharge Permit Number": "pd984_po_no_permits",
    "Discharge Permit Date Issued": "pd984_po_no_issue_date",
    "Discharge Permit Expiry Date": "pd984_po_no_expiry_date",
    "ECC/CNC Number": "pd1586_ecc_permits",
    "ECC/CNC Date Issued": "pd1586_ecc_issue_date",
    "DENR Registry ID Number": "ra6969_denr_reg_id_permits",
    "DENR Registry ID Date Issued": "ra6969_denr_reg_id_issue_date",
    "Transporter Registration Number": "ra6969_trans_reg_permits",
    "Transporter Registration Date Issued": "ra6969_trans_reg_issue_date",
    "Transporter Registration Expiry Date": "ra6969_trans_reg_expiry_date",
    "CCO Registry Number": "ra6969_cco_permits",
    "CCO Registry Date Issued": "ra6969_cco_issue_date",
    "Importance Clearance Number": "ra6969_icn_permits",
    "Importance Clearance Date Issued": "ra6969_icn_issue_date",
    "Importance Clearance Expiry Date": "ra6969_icn_expiry_date",
    "Permit to Transport Number": "ra6969_ptt_permits",
    "Permit to Transport Date Issued": "ra6969_ptt_issue_date",
    "Permit to Transport Expiry Date": "ra6969_ptt_expiry_date",
    "Small Quantity Importation Number": "ra6969_sqi_permits",
    "Small Quantity Importation Date Issued": "ra6969_sqi_issue_date",
    "Small Quantity Importation Expiry Date": "ra6969_sqi_expiry_date",
    "Priority Chemical List Number": "ra6969_pcl_permits",
    "Priority Chemical List Date Issued": "ra6969_pcl_issue_date",
    "Priority Chemical List Expiry Date": "ra6969_pcl_expiry_date",
    "Average Operating Hours/Day": "avg_operating_hours_day",
    "Average Operating Days/Week": "avg_operating_days_week",
    "Average Number of Shift/Day": "avg_operating_shift_day",
    "Maximum Operating Hours/Day": "max_operating_hours_day",
    "Maximum Operating Days/Week": "max_operating_days_week",
    "Maximum Number of Shift/Day": "max_operating_shift_day",
    "Average Daily Production Output": "avg_prod_output",
    "Total Output this Quarter": "total_prod_output_quarter",
    "Total Water Consumption this Quarter (cubic meters)": "total_water_quarter",
    "Total Electric Consumption this Quarter (kWh)": "total_electric_quarter",
}

MODULE_1_COLUMN_ALIASES = {
    "Transporter Registration Date Issued": ("Transporter Registraton Date Issued",),
    "Transporter Registration Expiry Date": ("Transporater Registration Expiry Date",),
}

MODULE_2_HAZARDOUS_WASTE_COLUMNS = {
    "Hazardous Waste Number": "hazardous_waste_code",
    "Hazardous Waste Class": "generation_hw_class",
    "Hazardous Waste Nature": "generation_hw_nature",
    "Hazardous Waste Cataloguing": "generation_hw_cataloguing",
    "Remaining Hazardous Waste from Previous Reports": "generation_hw_prev_report_qty",
    "Hazardous Waste Generated for the Quarter": "generation_hw_generated_qty",
}
MODULE_2_SITE_INSPECTION_COLUMNS = {
    "Date Conducted": "sai_date_conducted",
    "Premises/Area Inspected": "sai_area_inspected",
    "Findings and Observations": "sai_findings",
    "Corrective Action Taken": "sai_corrective_action",
}
MODULE_3_WATER_POLLUTION_COLUMNS = {
    "Domestic Wastewater (cubic meters/day)": "domestic_wastewater",
    "Process wastewater (cubic meters/day)": "process_wastewater",
    "Cooling water (cubic meters/day)": "cooling_water",
    "Others:": "water_pollution_others",
    "Wash water, equipment (cubic meters/day)": "wash_water_equipment",
    "Wash water, floor (cubic meters/day)": "wash_water_floor",
    "Location of the Outlet": "wpwd_outlet_location",
    "Name of Receiving Water Body": "wpwd_water_body_name",
}
MODULE_3_CONVENTIONAL_POLLUTANT_COLUMNS = {
    "Date - Conventional Pollutants": "wcp_pollution_date",
    "BOD (mg/L)": "wcp_bod",
    "TSS (mg/L)": "wcp_tss",
    "Color": "wcp_color",
    "Ph": "wcp_ph",
    "Oil & Grease (mg/L)": "wcp_oil_grease",
}
MODULE_3_OTHER_POLLUTANT_COLUMNS = {
    "Date - Other Pollutants": "wop_date",
    "COD": "wop_name_unit1",
    "Total Coliform": "wop_name_unit2",
}
MODULE_4_PROCESS_EQUIPMENT_COLUMNS = {
    "Process Equipment": "rpe_process_equipment",
    "Location - Process Equipment": "rpe_location",
    "Number of Hours of Operation - Process Equipment": "rpe_operation_hours",
}
MODULE_4_FUEL_BURNING_EQUIPMENT_COLUMNS = {
    "Fuel Burning Equipment": "rfe_fuel_equipment",
    "Location - Fuel Burning Equipment": "rfe_location",
    "Fuel Used": "rfe_fuel_used",
    "Quantity Consumed": "rfe_consumend_qty",
    "Number of Hours of Operation - Fuel Burning Equipment": "rfe_operation_hours",
}
MODULE_5_SOLID_WASTE_COLUMNS = {
    "Average Quantity Generated (tons/ month) - Recyclable": "sw_avg_quantity_generated_recyclable",
    "Average Quantity Generated (tons/ month) - Biodegradable": "sw_avg_quantity_generated_biodegradable",
    "Average Quantity Generated (tons/ month) - Residual": "sw_avg_quantity_generated_residual",
    "Total Quantity Generated (tons/ quarter) - Recyclable": "sw_total_quantity_generated_recyclable",
    "Total Quantity Generated (tons/ quarter) - Biodegradable": "sw_total_quantity_generated_biodegradable",
    "Total Quantity Generated (tons/ quarter) - Residual": "sw_total_quantity_generated_residual",
    "Average Quantity Collected (tons/ month) - Recyclable": "sw_avg_quantity_collected_recyclable",
    "Average Quantity Collected (tons/ month) - Biodegradable": "sw_avg_quantity_collected_biodegradable",
    "Average Quantity Collected (tons/ month) - Residual": "sw_avg_quantity_collected_residual",
    "Total Quantity Collected (tons/quarter) - Recyclable": "sw_total_quantity_collected_recyclable",
    "Total Quantity Collected (tons/quarter) - Biodegradable": "sw_total_quantity_collected_biodegradable",
    "Total Quantity Collected (tons/quarter) - Residual": "sw_total_quantity_collected_residual",
    "Entity in charge of collection - Recyclable": "sw_collecting_entity_recyclable",
    "Entity in charge of collection - Biodegradable": "sw_collecting_entity_biodegradable",
    "Entity in charge of collection - Residual": "sw_collecting_entity_residual",
    "Brief Description of Solid Waste Management Plan": "sw_mgmt_plan_desc",
}
MAX_HAZARDOUS_WASTE_INSTANCES = 10
SITE_INSPECTION_INSTANCE_COUNT = 3
DEFAULT_SHEET_DATE = "2000-01-01"


def load_from_google_sheet() -> dict[str, list[list[str]]]:
    """Load raw rows from the configured Google Sheet tabs."""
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

    spreadsheet_id = credentials_info.get("google_sheet_id")
    if not isinstance(spreadsheet_id, str) or not spreadsheet_id.strip():
        raise ValueError(
            f"Set a non-empty google_sheet_id in {credentials_path}."
        )
    spreadsheet_id = spreadsheet_id.strip()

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
        name: _fill_blank_sheet_values(worksheets[name].get_all_values())
        for name in GOOGLE_SHEET_TABS
    }


def _fill_blank_sheet_values(rows: list[list[str]]) -> list[list[str]]:
    """Replace blank data cells with defaults based on their column headers."""
    header_row_index = next(
        (
            index
            for index, row in enumerate(rows)
            if any(_normalize_sheet_text(cell) == "company name" for cell in row)
        ),
        None,
    )
    if header_row_index is None:
        return rows

    headers = rows[header_row_index]
    normalized_rows = [row.copy() for row in rows[: header_row_index + 1]]
    for row in rows[header_row_index + 1 :]:
        normalized_row = row.copy()
        for column_index, header in enumerate(headers):
            if column_index >= len(normalized_row):
                normalized_row.append("")
            if not normalized_row[column_index].strip():
                normalized_row[column_index] = (
                    DEFAULT_SHEET_DATE
                    if "date" in _normalize_sheet_text(header)
                    else "N/A"
                )
        normalized_rows.append(normalized_row)

    return normalized_rows


def load_module_1_company_values(
    company_name: str, worksheet_data: dict[str, list[list[str]]]
) -> dict[str, str]:
    """Load mapped Module 1 values for the single matching company row."""
    normalized_headers, row = _find_company_row(
        "Module 1: Company Directory", company_name, worksheet_data
    )

    column_indexes: dict[str, int] = {}
    missing_columns = []
    for column_name in MODULE_1_COLUMN_TO_VARIABLE:
        candidates = (
            column_name,
            *MODULE_1_COLUMN_ALIASES.get(column_name, ()),
        )
        column_index = next(
            (
                normalized_headers[_normalize_sheet_text(candidate)]
                for candidate in candidates
                if _normalize_sheet_text(candidate) in normalized_headers
            ),
            None,
        )
        if column_index is None:
            missing_columns.append(column_name)
        else:
            column_indexes[column_name] = column_index

    if missing_columns:
        raise ValueError(
            "Google Sheet's Module 1 tab is missing mapped columns: "
            + ", ".join(missing_columns)
        )

    values: dict[str, str] = {}
    for column_name, variable_name in MODULE_1_COLUMN_TO_VARIABLE.items():
        column_index = column_indexes[column_name]
        value = row[column_index].strip() if column_index < len(row) else ""
        if not value:
            continue
        if variable_name.endswith(("_issue_date", "_expiry_date")):
            if value.casefold() in {"n/a", "na", "none", "-"}:
                continue
            value = _normalize_sheet_date(value, column_name)
        values[variable_name] = value

    globals().update(values)
    return values


def load_company_notes(
    company_name: str, worksheet_data: dict[str, list[list[str]]]
) -> str:
    """Load optional notes for the company from the Company Mastersheet tab."""
    normalized_headers, row = _find_company_row(
        "Company Mastersheet", company_name, worksheet_data
    )
    column_index = normalized_headers.get("notes")
    if column_index is None:
        raise ValueError(
            "Google Sheet's Company Mastersheet tab is missing the 'Notes' column."
        )

    notes = row[column_index].strip() if column_index < len(row) else ""
    return "" if notes.casefold() == "n/a" else notes


def load_module_2_flags(
    company_name: str, worksheet_data: dict[str, list[list[str]]]
) -> tuple[bool, bool]:
    """Load the importer and hazardous-waste-treater flags for the company."""
    normalized_headers, row = _find_company_row(
        "Module 2: RA 6969", company_name, worksheet_data
    )
    boolean_headers = (
        "is the client an importer?",
        "is the client a hazardous waste treater?",
    )
    values: list[bool] = []
    for header in boolean_headers:
        column_index = normalized_headers.get(header)
        if column_index is None:
            raise ValueError(
                f"Google Sheet's Module 2 tab is missing the {header!r} column."
            )
        if column_index >= len(row):
            raise ValueError(
                f"Google Sheet's Module 2 row has no value for {header!r}."
            )

        value = row[column_index].strip().casefold()
        if value not in {"true", "false"}:
            raise ValueError(
                f"Google Sheet's Module 2 value for {header!r} must be true or false."
            )
        values.append(value == "true")

    return values[0], values[1]


def load_module_2_hazardous_waste_rows(
    company_name: str, worksheet_data: dict[str, list[list[str]]]
) -> list[dict[str, str]]:
    """Load one row of hazardous-waste values for each configured instance."""
    normalized_headers, company_row = _find_company_row(
        "Module 2: RA 6969", company_name, worksheet_data
    )
    count_column = normalized_headers.get("hazardous waste count")
    if count_column is None:
        raise ValueError(
            "Google Sheet's Module 2 tab is missing the 'Hazardous Waste Count' column."
        )
    if count_column >= len(company_row):
        raise ValueError("The Module 2 company row has no hazardous-waste count value.")

    count_value = company_row[count_column].strip()
    if count_value and count_value.casefold() != "n/a":
        count_match = re.fullmatch(
            r"(\d+)(?:\s+hazardous\s+wastes?)?",
            count_value,
            flags=re.IGNORECASE,
        )
        if count_match is None:
            raise ValueError(
                "The Module 2 'Hazardous Waste Count' must be an integer, "
                "optionally followed by 'Hazardous Waste(s)'."
            )
        instance_count = int(count_match.group(1))
    else:
        instance_count = 1

    if not 1 <= instance_count <= MAX_HAZARDOUS_WASTE_INSTANCES:
        raise ValueError(
            "The Module 2 'Hazardous Waste Count' must be between 1 and "
            f"{MAX_HAZARDOUS_WASTE_INSTANCES}."
        )

    default_values = {
        variable_name: globals()[variable_name]
        for variable_name in MODULE_2_HAZARDOUS_WASTE_COLUMNS.values()
    }
    instance_columns: list[dict[str, int]] = []
    for instance_number in range(1, instance_count + 1):
        columns: dict[str, int] = {}
        for column_name in MODULE_2_HAZARDOUS_WASTE_COLUMNS:
            header = f"{column_name} ({instance_number})"
            column_index = normalized_headers.get(_normalize_sheet_text(header))
            if (
                column_index is None
                and instance_number == 1
                and column_name == "Hazardous Waste Cataloguing"
            ):
                column_index = normalized_headers.get(
                    _normalize_sheet_text(column_name)
                )
            if column_index is None:
                raise ValueError(
                    f"Google Sheet's Module 2 tab is missing the {header!r} column."
                )
            columns[column_name] = column_index
        instance_columns.append(columns)

    hazardous_waste_rows = []
    for columns in instance_columns:
        instance_values = {}
        for column_name, variable_name in MODULE_2_HAZARDOUS_WASTE_COLUMNS.items():
            column_index = columns[column_name]
            value = (
                company_row[column_index].strip()
                if column_index < len(company_row)
                else ""
            )
            instance_values[variable_name] = value or default_values[variable_name]
        hazardous_waste_rows.append(instance_values)

    globals().update(hazardous_waste_rows[0])
    return hazardous_waste_rows


def load_module_2_site_inspection_rows(
    company_name: str, worksheet_data: dict[str, list[list[str]]]
) -> list[dict[str, str]]:
    """Load three site-inspection entries from the Module 2 company row."""
    normalized_headers, company_row = _find_company_row(
        "Module 2: RA 6969", company_name, worksheet_data
    )
    default_values = {
        variable_name: globals()[variable_name]
        for variable_name in MODULE_2_SITE_INSPECTION_COLUMNS.values()
    }

    site_inspection_rows = []
    for instance_number in range(1, SITE_INSPECTION_INSTANCE_COUNT + 1):
        columns: dict[str, int] = {}
        for column_name in MODULE_2_SITE_INSPECTION_COLUMNS:
            header = f"{column_name} ({instance_number})"
            candidates = [header]
            if column_name == "Premises/Area Inspected":
                candidates.append(f"{column_name}({instance_number})")
            column_index = next(
                (
                    normalized_headers[_normalize_sheet_text(candidate)]
                    for candidate in candidates
                    if _normalize_sheet_text(candidate) in normalized_headers
                ),
                None,
            )
            if column_index is None:
                raise ValueError(
                    f"Google Sheet's Module 2 tab is missing the {header!r} column."
                )
            columns[column_name] = column_index

        instance_values = {}
        for column_name, variable_name in MODULE_2_SITE_INSPECTION_COLUMNS.items():
            column_index = columns[column_name]
            value = (
                company_row[column_index].strip()
                if column_index < len(company_row)
                else ""
            )
            if not value or value.casefold() in {"n/a", "na", "none", "-"}:
                value = default_values[variable_name]
            elif variable_name == "sai_date_conducted":
                value = _normalize_sheet_date(value, column_name)
            instance_values[variable_name] = value
        site_inspection_rows.append(instance_values)

    return site_inspection_rows


def load_module_3_values(
    company_name: str, worksheet_data: dict[str, list[list[str]]]
) -> tuple[list[dict[str, str]], list[dict[str, str]]]:
    """Load Module 3 water-pollution values and numbered pollutant reports."""
    normalized_headers, company_row = _find_company_row(
        "Module 3: RA 9275", company_name, worksheet_data
    )
    scalar_values = {}
    for column_name, variable_name in MODULE_3_WATER_POLLUTION_COLUMNS.items():
        column_index = normalized_headers.get(_normalize_sheet_text(column_name))
        if column_index is None:
            raise ValueError(
                f"Google Sheet's Module 3 tab is missing the {column_name!r} column."
            )
        value = (
            company_row[column_index].strip()
            if column_index < len(company_row)
            else ""
        )
        if not value or value.casefold() in {"n/a", "na", "none", "-"}:
            value = globals()[variable_name]
        scalar_values[variable_name] = value

    outlet_column = normalized_headers.get(_normalize_sheet_text("Outlet Number"))
    if outlet_column is None:
        raise ValueError(
            "Google Sheet's Module 3 tab is missing the 'Outlet Number' column."
        )
    outlet_number = (
        company_row[outlet_column].strip()
        if outlet_column < len(company_row)
        else ""
    ) or "N/A"
    wcp_outlet_number = (
        ""
        if outlet_number.casefold() in {"n/a", "na", "none", "-"}
        else outlet_number
    )
    wop_outlet_number = wcp_outlet_number
    scalar_values["wcp_outlet_no"] = wcp_outlet_number
    scalar_values["wop_outlet_no"] = wop_outlet_number

    conventional_count = _module_3_report_count(
        "Count for Reports of Wastewater Characteristics for Conventional Pollutants",
        normalized_headers,
        company_row,
    )
    other_count = _module_3_report_count(
        "Count for Reports of Wastewater Characteristics for Other Pollutants",
        normalized_headers,
        company_row,
    )
    conventional_rows = _load_module_3_pollutant_rows(
        MODULE_3_CONVENTIONAL_POLLUTANT_COLUMNS,
        conventional_count,
        normalized_headers,
        company_row,
        {
            "wcp_outlet_no": wcp_outlet_number,
            "wcp_flow_rate": globals()["wcp_flow_rate"],
            "wcp_temp_rise": globals()["wcp_temp_rise"],
            "wcp_name_unit": globals()["wcp_name_unit"],
        },
    )
    other_rows, other_pollutant_labels = _load_module_3_other_pollutant_rows(
        other_count,
        normalized_headers,
        company_row,
        {
            "wop_outlet_no": wop_outlet_number,
            "wop_flow_rate": globals()["wop_flow_rate"],
            "wop_name_unit3": globals()["wop_name_unit3"],
            "wop_name_unit4": globals()["wop_name_unit4"],
            "wop_name_unit5": globals()["wop_name_unit5"],
            "wop_name_unit6": globals()["wop_name_unit6"],
            "wop_name_unit7": globals()["wop_name_unit7"],
        },
    )

    globals().update(scalar_values)
    globals().update(other_pollutant_labels)
    return conventional_rows, other_rows


def _load_module_3_other_pollutant_rows(
    instance_count: int,
    normalized_headers: dict[str, int],
    company_row: list[str],
    default_values: dict[str, str],
) -> tuple[list[dict[str, str]], dict[str, str]]:
    """Load new per-report pollutant columns or the legacy fixed columns."""
    if _normalize_sheet_text("Date (1) - Other Pollutants") not in normalized_headers:
        return (
            _load_module_3_pollutant_rows(
                MODULE_3_OTHER_POLLUTANT_COLUMNS,
                instance_count,
                normalized_headers,
                company_row,
                default_values,
            ),
            {},
        )

    report_data: list[tuple[str, dict[tuple[str, int], str]]] = []
    pollutant_slots: dict[tuple[str, int], int] = {}
    pollutant_details: dict[tuple[str, int], tuple[str, str]] = {}
    for report_number in range(1, instance_count + 1):
        date_header = f"Date ({report_number}) - Other Pollutants"
        date_column = normalized_headers.get(_normalize_sheet_text(date_header))
        if date_column is None:
            raise ValueError(
                f"Google Sheet's Module 3 tab is missing the {date_header!r} "
                f"column required by its report count ({instance_count})."
            )
        date_value = (
            company_row[date_column].strip()
            if date_column < len(company_row)
            else ""
        )
        is_default_report_date = False
        if (
            not date_value
            or date_value.casefold() in {"n/a", "na", "none", "-"}
            or date_value == DEFAULT_SHEET_DATE
        ):
            report_date = globals()["wop_date"]
            is_default_report_date = date_value == DEFAULT_SHEET_DATE
        else:
            report_date = _normalize_sheet_date(date_value, date_header)
            is_default_report_date = report_date == DEFAULT_SHEET_DATE

        report_values = {}
        report_name_occurrences = {}
        for pollutant_number in range(1, 8):
            pollutant_columns: dict[str, int] = {}
            for field in ("Name", "Unit", "Value"):
                header = (
                    f"{field} - Other Pollutants - Date "
                    f"({report_number}) - {pollutant_number}"
                )
                column = normalized_headers.get(_normalize_sheet_text(header))
                if column is not None:
                    pollutant_columns[field] = column
            if not pollutant_columns:
                continue
            for missing_field in ("Name", "Unit", "Value"):
                if missing_field in pollutant_columns:
                    continue
                missing_header = (
                    f"{missing_field} - Other Pollutants - Date "
                    f"({report_number}) - {pollutant_number}"
                )
                raise ValueError(
                    f"Google Sheet's Module 3 tab is missing the "
                    f"{missing_header!r} column."
                )

            name_column = pollutant_columns["Name"]
            unit_column = pollutant_columns["Unit"]
            value_column = pollutant_columns["Value"]
            name = (
                company_row[name_column].strip()
                if name_column < len(company_row)
                else ""
            )
            unit = (
                company_row[unit_column].strip()
                if unit_column < len(company_row)
                else ""
            )
            value = (
                company_row[value_column].strip()
                if value_column < len(company_row)
                else ""
            )
            if not name or name.casefold() in {"n/a", "na", "none", "-"}:
                if value and value.casefold() not in {"n/a", "na", "none", "-"}:
                    raise ValueError(
                        f"Module 3 report {report_number}, pollutant "
                        f"{pollutant_number} has a value but no pollutant name."
                    )
                continue

            name_key = _normalize_sheet_text(name)
            name_occurrence = report_name_occurrences.get(name_key, 0)
            report_name_occurrences[name_key] = name_occurrence + 1
            if name_occurrence and not is_default_report_date:
                raise ValueError(
                    f"Module 3 report {report_number} contains duplicate "
                    f"pollutant name {name!r}."
                )
            pollutant_key = (name_key, name_occurrence)
            if pollutant_key not in pollutant_slots:
                if len(pollutant_slots) == 7:
                    raise ValueError(
                        "Module 3 other-pollutant reports contain more than "
                        "seven distinct pollutants; the form supports at most seven."
                    )
                pollutant_slots[pollutant_key] = len(pollutant_slots) + 1
                pollutant_details[pollutant_key] = (name, "")

            existing_name, existing_unit = pollutant_details[pollutant_key]
            if unit and unit.casefold() not in {"n/a", "na", "none", "-"}:
                if (
                    existing_unit
                    and existing_unit.casefold() != unit.casefold()
                ):
                    raise ValueError(
                        f"Module 3 pollutant {existing_name!r} has inconsistent "
                        "unit values across report dates."
                    )
                pollutant_details[pollutant_key] = (existing_name, unit)

            report_values[pollutant_key] = value

        report_data.append((report_date, report_values))

    pollutant_labels = {}
    for pollutant_number in range(1, 8):
        if pollutant_number <= len(pollutant_slots):
            name_key = next(
                name
                for name, slot in pollutant_slots.items()
                if slot == pollutant_number
            )
            name, unit = pollutant_details[name_key]
        else:
            name, unit = "", ""
        pollutant_labels[f"wop_name{pollutant_number}"] = name
        pollutant_labels[f"wop_unit{pollutant_number}"] = unit

    pollutant_rows = []
    for report_date, report_values in report_data:
        instance_values = default_values.copy()
        instance_values["wop_date"] = report_date
        for pollutant_number in range(1, 8):
            variable_name = f"wop_name_unit{pollutant_number}"
            instance_values[variable_name] = ""
        for pollutant_key, value in report_values.items():
            pollutant_number = pollutant_slots[pollutant_key]
            variable_name = f"wop_name_unit{pollutant_number}"
            if not value or value.casefold() in {"n/a", "na", "none", "-"}:
                value = globals()[variable_name]
            instance_values[variable_name] = value
        pollutant_rows.append(instance_values)

    return pollutant_rows, pollutant_labels


def _module_3_report_count(
    column_name: str,
    normalized_headers: dict[str, int],
    company_row: list[str],
) -> int:
    column_index = normalized_headers.get(_normalize_sheet_text(column_name))
    if column_index is None:
        raise ValueError(
            f"Google Sheet's Module 3 tab is missing the {column_name!r} column."
        )
    value = company_row[column_index].strip() if column_index < len(company_row) else ""
    if not value or value.casefold() in {"n/a", "na", "none", "-"}:
        return 1

    count_match = re.fullmatch(
        r"(\d+)(?:\s+reports?)?", value, flags=re.IGNORECASE
    )
    if count_match is None:
        raise ValueError(
            f"The Module 3 {column_name!r} value must be a non-negative integer."
        )
    return int(count_match.group(1))


def _load_module_3_pollutant_rows(
    column_mapping: dict[str, str],
    instance_count: int,
    normalized_headers: dict[str, int],
    company_row: list[str],
    default_values: dict[str, str],
) -> list[dict[str, str]]:
    pollutant_rows = []
    for instance_number in range(1, instance_count + 1):
        instance_values = default_values.copy()
        for column_name, variable_name in column_mapping.items():
            header = (
                f"{column_name} ({instance_number})"
                if column_name.startswith("Date -")
                else f"{column_name} - {instance_number}"
            )
            column_index = normalized_headers.get(_normalize_sheet_text(header))
            if column_index is None:
                raise ValueError(
                    f"Google Sheet's Module 3 tab is missing the {header!r} column "
                    f"required by its report count ({instance_count})."
                )
            value = (
                company_row[column_index].strip()
                if column_index < len(company_row)
                else ""
            )
            if (
                not value
                or value.casefold() in {"n/a", "na", "none", "-"}
                or (
                    variable_name in {"wcp_pollution_date", "wop_date"}
                    and value == DEFAULT_SHEET_DATE
                )
            ):
                value = globals()[variable_name]
            elif variable_name in {"wcp_pollution_date", "wop_date"}:
                value = _normalize_sheet_date(value, header)
            instance_values[variable_name] = value
        pollutant_rows.append(instance_values)
    return pollutant_rows


def load_module_4_equipment_rows(
    company_name: str, worksheet_data: dict[str, list[list[str]]]
) -> tuple[list[dict[str, str]], list[dict[str, str]]]:
    """Load counted process-equipment and fuel-burning-equipment rows."""
    tab_name = "Module 4: RA 8749 (Air Pollution)"
    normalized_headers, company_row = _find_company_row(
        tab_name, company_name, worksheet_data
    )
    process_count = _module_4_equipment_count(
        "Count of Process Equipment", normalized_headers, company_row
    )
    fuel_count = _module_4_equipment_count(
        "Count of Fuel Burning Equipment", normalized_headers, company_row
    )
    process_defaults = {
        variable_name: globals()[variable_name]
        for variable_name in MODULE_4_PROCESS_EQUIPMENT_COLUMNS.values()
    }
    fuel_defaults = {
        variable_name: globals()[variable_name]
        for variable_name in MODULE_4_FUEL_BURNING_EQUIPMENT_COLUMNS.values()
    }
    fuel_defaults["rfe_rated_capacity"] = rfe_rated_capacity

    process_rows = _load_module_4_equipment_rows(
        tab_name,
        "Process Equipment",
        MODULE_4_PROCESS_EQUIPMENT_COLUMNS,
        process_count,
        normalized_headers,
        company_row,
        process_defaults,
    )
    fuel_rows = _load_module_4_equipment_rows(
        tab_name,
        "Fuel Burning Equipment",
        MODULE_4_FUEL_BURNING_EQUIPMENT_COLUMNS,
        fuel_count,
        normalized_headers,
        company_row,
        fuel_defaults,
        allow_unspaced_location=True,
    )
    return process_rows, fuel_rows


def _module_4_equipment_count(
    column_name: str,
    normalized_headers: dict[str, int],
    company_row: list[str],
) -> int:
    column_index = normalized_headers.get(_normalize_sheet_text(column_name))
    if column_index is None:
        raise ValueError(
            "Google Sheet's Module 4 tab is missing the "
            f"{column_name!r} column."
        )
    value = company_row[column_index].strip() if column_index < len(company_row) else ""
    if not value or value.casefold() in {"n/a", "na", "none", "-"}:
        return 1
    if not re.fullmatch(r"\d+", value):
        raise ValueError(
            f"The Module 4 {column_name!r} value must be a non-negative integer."
        )
    return int(value)


def load_module_5_ambient_air_station_rows(
    company_name: str, worksheet_data: dict[str, list[list[str]]]
) -> list[dict[str, str]]:
    """Load numbered ambient-air monitoring station values."""
    tab_name = "Module 5: PD 1586"
    normalized_headers, company_row = _find_company_row(
        tab_name, company_name, worksheet_data
    )
    column_name = "Count of Ambient Air Quality Monitoring Stations"
    column_index = normalized_headers.get(_normalize_sheet_text(column_name))
    if column_index is None:
        raise ValueError(
            f"Google Sheet's {tab_name!r} tab is missing the {column_name!r} column."
        )

    value = company_row[column_index].strip() if column_index < len(company_row) else ""
    if not value or value.casefold() in {"n/a", "na", "none", "-"}:
        station_count = 1
    else:
        count_match = re.fullmatch(
            r"(\d+)(?:\s+stations?)?", value, re.IGNORECASE
        )
        if count_match is None:
            raise ValueError(
                f"The Module 5 {column_name!r} value must be a non-negative integer."
            )
        station_count = int(count_match.group(1))

    column_templates = (
        ("Station Description ({})", "eaq_station_no"),
        ("Date ({})", "eaq_air_date"),
        ("Noise Level (dB) - {}", "eaq_noise_level"),
        ("TSP (mg/Ncm) - {}", "eaq_mg_ncm1"),
    )
    station_rows = []
    for station_number in range(1, station_count + 1):
        station_values = {}
        for header_template, variable_name in column_templates:
            header = header_template.format(station_number)
            station_column = normalized_headers.get(_normalize_sheet_text(header))
            if station_column is None:
                raise ValueError(
                    f"Google Sheet's {tab_name!r} tab is missing the {header!r} "
                    f"column required by the station count ({station_count})."
                )

            station_value = (
                company_row[station_column].strip()
                if station_column < len(company_row)
                else ""
            )
            if (
                not station_value
                or station_value.casefold() in {"n/a", "na", "none", "-"}
                or (
                    variable_name == "eaq_air_date"
                    and station_value == DEFAULT_SHEET_DATE
                )
            ):
                station_value = globals()[variable_name]
            elif variable_name == "eaq_air_date":
                station_value = _normalize_sheet_date(station_value, header)
            station_values[variable_name] = station_value
        station_rows.append(station_values)

    return station_rows


def load_module_5_ecc_condition_rows(
    company_name: str, worksheet_data: dict[str, list[list[str]]]
) -> list[dict[str, str]]:
    """Load numbered Module 5 enhancement-measure and action rows."""
    tab_name = "Module 5: PD 1586"
    normalized_headers, company_row = _find_company_row(
        tab_name, company_name, worksheet_data
    )
    measure_columns = {}
    action_columns = {}
    for header, column_index in normalized_headers.items():
        measure_match = re.fullmatch(
            r"enhancement/mitigation measure \((\d+)\)", header
        )
        action_match = re.fullmatch(r"actions taken \((\d+)\)", header)
        if measure_match:
            measure_columns[int(measure_match.group(1))] = column_index
        if action_match:
            action_columns[int(action_match.group(1))] = column_index

    iteration_numbers = sorted(set(measure_columns) | set(action_columns))
    if not iteration_numbers:
        raise ValueError(
            f"Google Sheet's {tab_name!r} tab is missing the numbered "
            "'Enhancement/Mitigation Measure (1)' and 'Actions Taken (1)' columns."
        )

    condition_rows = []
    for iteration_number in range(1, iteration_numbers[-1] + 1):
        measure_column = measure_columns.get(iteration_number)
        action_column = action_columns.get(iteration_number)
        if measure_column is None:
            raise ValueError(
                f"Google Sheet's {tab_name!r} tab is missing the "
                f"'Enhancement/Mitigation Measure ({iteration_number})' column."
            )
        if action_column is None:
            raise ValueError(
                f"Google Sheet's {tab_name!r} tab is missing the "
                f"'Actions Taken ({iteration_number})' column."
            )

        measure = (
            company_row[measure_column].strip()
            if measure_column < len(company_row)
            else ""
        )
        actions = (
            company_row[action_column].strip()
            if action_column < len(company_row)
            else ""
        )
        if measure.casefold() in {"n/a", "na", "none", "-"}:
            measure = ""
        if actions.casefold() in {"n/a", "na", "none", "-"}:
            actions = ""
        if not measure and not actions:
            continue
        condition_rows.append(
            {
                "enhancement_measure": measure,
                "actions_taken": actions,
            }
        )

    return condition_rows


def load_module_5_solid_waste_values(
    company_name: str, worksheet_data: dict[str, list[list[str]]]
) -> dict[str, str]:
    """Load Module 5 solid-waste values into their form variables."""
    tab_name = "Module 5: PD 1586"
    normalized_headers, company_row = _find_company_row(
        tab_name, company_name, worksheet_data
    )
    missing_columns = [
        column_name
        for column_name in MODULE_5_SOLID_WASTE_COLUMNS
        if _normalize_sheet_text(column_name) not in normalized_headers
    ]
    if missing_columns:
        raise ValueError(
            f"Google Sheet's {tab_name!r} tab is missing mapped columns: "
            + ", ".join(missing_columns)
        )

    values = {}
    for column_name, variable_name in MODULE_5_SOLID_WASTE_COLUMNS.items():
        column_index = normalized_headers[_normalize_sheet_text(column_name)]
        value = (
            company_row[column_index].strip()
            if column_index < len(company_row)
            else ""
        )
        if not value or value.casefold() in {"n/a", "na", "none", "-"}:
            value = ""
        values[variable_name] = value

    globals().update(values)
    return values


def _load_module_4_equipment_rows(
    tab_name: str,
    equipment_name: str,
    column_mapping: dict[str, str],
    instance_count: int,
    normalized_headers: dict[str, int],
    company_row: list[str],
    default_values: dict[str, str],
    allow_unspaced_location: bool = False,
) -> list[dict[str, str]]:
    equipment_rows = []
    for instance_number in range(1, instance_count + 1):
        instance_values = default_values.copy()
        for column_name, variable_name in column_mapping.items():
            header = f"{column_name} ({instance_number})"
            candidates = [header]
            if allow_unspaced_location and column_name.startswith("Location -"):
                candidates.append(f"{column_name}({instance_number})")
            column_index = next(
                (
                    normalized_headers[_normalize_sheet_text(candidate)]
                    for candidate in candidates
                    if _normalize_sheet_text(candidate) in normalized_headers
                ),
                None,
            )
            if column_index is None:
                raise ValueError(
                    f"Google Sheet's {tab_name!r} tab is missing the "
                    f"{header!r} column required by the {equipment_name} count "
                    f"({instance_count})."
                )
            value = (
                company_row[column_index].strip()
                if column_index < len(company_row)
                else ""
            )
            instance_values[variable_name] = value or default_values[variable_name]
        equipment_rows.append(instance_values)
    return equipment_rows


def _find_company_row(
    tab_name: str,
    company_name: str,
    worksheet_data: dict[str, list[list[str]]],
) -> tuple[dict[str, int], list[str]]:
    if not company_name.strip():
        raise ValueError("The configured company name must not be empty.")

    rows = worksheet_data.get(tab_name, [])
    header_row_index = next(
        (
            index
            for index, row in enumerate(rows)
            if any(_normalize_sheet_text(cell) == "company name" for cell in row)
        ),
        None,
    )
    if header_row_index is None:
        raise ValueError(
            f"Google Sheet's {tab_name!r} tab has no 'Company Name' header row."
        )

    normalized_headers = {
        _normalize_sheet_text(header): index
        for index, header in enumerate(rows[header_row_index])
    }
    company_column = normalized_headers["company name"]
    expected_company = _normalize_sheet_text(company_name)
    matching_rows = [
        row
        for row in rows[header_row_index + 1 :]
        if company_column < len(row)
        and _normalize_sheet_text(row[company_column]) == expected_company
    ]
    if not matching_rows:
        raise ValueError(
            f"The company in credentials.json does not match any company "
            f"in the Google Sheet's {tab_name!r} tab."
        )
    if len(matching_rows) > 1:
        raise ValueError(
            f"The company in credentials.json matches multiple rows in the "
            f"Google Sheet's {tab_name!r} tab."
        )

    return normalized_headers, matching_rows[0]


def _normalize_sheet_text(value: str) -> str:
    return " ".join(value.split()).casefold()


def _normalize_sheet_date(value: str, column_name: str) -> str:
    try:
        return datetime.strptime(value, "%Y-%m-%d").date().isoformat()
    except ValueError:
        try:
            return datetime.strptime(value, "%d/%m/%Y").date().isoformat()
        except ValueError as error:
            raise ValueError(
                f"Unsupported date value in Google Sheet column {column_name!r}; "
                "expected YYYY-MM-DD or DD/MM/YYYY."
            ) from error