import json

from src.parser import extract_text
from src.extractor import extract_fields
from src.validator import validate_fields
from src.router import route_claim

# File path
file_path = "data/sample1.txt"

# Step 1 → Extract text
text = extract_text(file_path)

# Step 2 → Extract fields
extracted_data = extract_fields(text)

# Step 3 → Validate fields
missing_fields = validate_fields(extracted_data)

# Step 4 → Route claim
route, reason = route_claim(extracted_data, missing_fields)

# Final JSON
result = {
    "extractedFields": extracted_data,
    "missingFields": missing_fields,
    "recommendedRoute": route,
    "reasoning": reason
}

# Print output
print(json.dumps(result, indent=4))

# Save JSON
with open("output/result.json", "w") as file:
    json.dump(result, file, indent=4)

print("\nResult saved successfully!")