import re

patterns = {
    "policy_number": r"Policy Number:\s*(.*)",
    "policyholder_name": r"Policyholder Name:\s*(.*)",
    "effective_dates": r"Effective Dates:\s*(.*)",
    "incident_date": r"Date:\s*(.*)",
    "incident_time": r"Time:\s*(.*)",
    "location": r"Location:\s*(.*)",
    "description": r"Description:\s*([\s\S]*?)Claimant:",
    "claimant": r"Claimant:\s*(.*)",
    "third_parties": r"Third Parties:\s*(.*)",
    "contact_details": r"Contact Details:\s*(.*)",
    "asset_type": r"Asset Type:\s*(.*)",
    "asset_id": r"Asset ID:\s*(.*)",
    "estimated_damage": r"Estimated Damage:\s*(.*)",
    "claim_type": r"Claim Type:\s*(.*)",
    "attachments": r"Attachments:\s*(.*)",
    "initial_estimate": r"Initial Estimate:\s*(.*)"
}

def extract_fields(text):

    extracted_data = {}

    for field, pattern in patterns.items():

        match = re.search(pattern, text)

        if match:
            extracted_data[field] = match.group(1).strip()
        else:
            extracted_data[field] = None

    return extracted_data