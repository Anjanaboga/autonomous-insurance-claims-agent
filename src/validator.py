mandatory_fields = [
    "policy_number",
    "policyholder_name",
    "incident_date",
    "claim_type",
    "estimated_damage"
]

def validate_fields(data):

    missing_fields = []

    for field in mandatory_fields:

        if not data.get(field):
            missing_fields.append(field)

    return missing_fields