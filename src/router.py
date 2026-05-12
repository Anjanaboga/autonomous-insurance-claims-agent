def route_claim(data, missing_fields):

    description = str(data.get("description", "")).lower()

    claim_type = str(data.get("claim_type", "")).lower()

    try:
        damage = int(data.get("estimated_damage", 0))
    except:
        damage = 0

    # Rule 1 → Investigation
    suspicious_words = ["fraud", "inconsistent", "staged"]

    if any(word in description for word in suspicious_words):

        return (
            "Investigation Flag",
            "Suspicious keywords found in description"
        )

    # Rule 2 → Missing fields
    if missing_fields:

        return (
            "Manual Review",
            "Mandatory fields are missing"
        )

    # Rule 3 → Injury
    if claim_type == "injury":

        return (
            "Specialist Queue",
            "Injury claims require specialist handling"
        )

    # Rule 4 → Fast-track
    if damage < 25000:

        return (
            "Fast-track",
            "Estimated damage is below ₹25,000"
        )

    # Default
    return (
        "Standard Processing",
        "No special routing rules triggered"
    )