import streamlit as st
import json
import tempfile
import os

from src.parser import extract_text
from src.extractor import extract_fields
from src.validator import validate_fields
from src.router import route_claim

st.title("Autonomous Insurance Claims Agent")

uploaded_file = st.file_uploader(
    "Upload FNOL Document",
    type=["txt", "pdf"]
)

if uploaded_file:

    # Get original extension
    file_extension = os.path.splitext(
        uploaded_file.name
    )[1]

    # Create temp file WITH extension
    with tempfile.NamedTemporaryFile(
        delete=False,
        suffix=file_extension
    ) as temp_file:

        temp_file.write(uploaded_file.read())

        file_path = temp_file.name

    # Process file
    text = extract_text(file_path)

    extracted_data = extract_fields(text)

    missing_fields = validate_fields(extracted_data)

    route, reason = route_claim(
        extracted_data,
        missing_fields
    )

    result = {
        "extractedFields": extracted_data,
        "missingFields": missing_fields,
        "recommendedRoute": route,
        "reasoning": reason
    }

    st.subheader("Processing Result")

    st.json(result)