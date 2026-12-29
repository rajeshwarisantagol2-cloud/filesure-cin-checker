
import re
from datetime import datetime

STATE_CODES = {
    "KA": "Karnataka",
    "MH": "Maharashtra",
    "DL": "Delhi",
    "TN": "Tamil Nadu",
    "AP": "Andhra Pradesh",
    "GJ": "Gujarat",
    "UP": "Uttar Pradesh",
    "WB": "West Bengal",
    "KL": "Kerala",
    "HR": "Haryana",
    "RJ": "Rajasthan",
    "PB": "Punjab",
    "BR": "Bihar",
    "CG": "Chhattisgarh",
    "JH": "Jharkhand",
    "MP": "Madhya Pradesh",
    "OD": "Odisha",
    "TS": "Telangana",
    "UK": "Uttarakhand",
    "HP": "Himachal Pradesh",
    "GA": "Goa",
    "AS": "Assam",
}

COMPANY_TYPES = {
    "PLC": "Public Limited Company",
    "PTC": "Private Limited Company",
    "OPC": "One Person Company",
    "GOI": "Union Government Company",
    "SGC": "State Government Company",
    "FLC": "Foreign Public Company",
    "FTC": "Foreign Private Company",
    "NPL": "Section 8 / Non-Profit Company",
}


def validate_identifier(value):

    value = value.strip().upper()

    if not value:
        return {
            "input": value,
            "valid": False,
            "entity_type": "Unknown",
            "errors": ["Input is empty."]
        }

    # Check LLPIN
    if re.fullmatch(r"[A-Z]{3}-?[0-9]{4}", value):
        return {
            "input": value,
            "valid": True,
            "entity_type": "LLP",
            "listing_status": "Not applicable",
            "state": "Not encoded in LLPIN",
            "year": "Not encoded in LLPIN",
            "company_type": "Limited Liability Partnership",
            "errors": [],
            "note": "Format checked only. MCA record not verified."
        }

    # Check CIN length
    if len(value) != 21:
        return {
            "input": value,
            "valid": False,
            "entity_type": "Unknown",
            "errors": [
                f"Expected 21 characters, received {len(value)}."
            ]
        }

    pattern = (
        r"^([LU])([0-9]{5})([A-Z]{2})"
        r"([0-9]{4})([A-Z]{3})([0-9]{6})$"
    )

    match = re.fullmatch(pattern, value)

    if not match:
        return {
            "input": value,
            "valid": False,
            "entity_type": "Company",
            "errors": ["Incorrect CIN structure."]
        }

    listing, industry, state, year, company_type, reg_no = (
        match.groups()
    )

    errors = []
    warnings = []

    if state not in STATE_CODES:
        errors.append(f"Unknown state code: {state}")

    current_year = datetime.now().year

    if not 1850 <= int(year) <= current_year:
        errors.append(f"Invalid incorporation year: {year}")

    if company_type not in COMPANY_TYPES:
        warnings.append(
            f"Unrecognized company type code: {company_type}"
        )

    return {
        "input": value,
        "valid": len(errors) == 0,
        "entity_type": "Company",
        "listing_status": (
            "Listed" if listing == "L" else "Unlisted"
        ),
        "industry_code": industry,
        "state": STATE_CODES.get(state, f"Unknown ({state})"),
        "year": int(year),
        "company_type": COMPANY_TYPES.get(
            company_type, f"Unknown ({company_type})"
        ),
        "registration_number": reg_no,
        "errors": errors,
        "warnings": warnings,
        "note": "Format checked only. MCA record not verified."
    }
