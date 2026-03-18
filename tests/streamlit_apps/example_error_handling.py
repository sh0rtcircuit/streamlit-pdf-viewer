import os

import streamlit as st

from streamlit_pdf_viewer import pdf_viewer
from tests import ROOT_DIRECTORY

st.subheader("Test PDF Viewer error handling")

pdf_path = os.path.join(ROOT_DIRECTORY, "resources/test.pdf")

st.markdown("Testing with non-existent file:")
try:
    pdf_viewer("/nonexistent/path/to/file.pdf", key="invalid_file")
except FileNotFoundError:
    st.error("FileNotFoundError: File not found")

st.markdown("Testing with invalid file type:")
try:
    pdf_viewer(b"not a valid pdf", key="invalid_content")
except Exception as e:
    st.error(f"Error: {e}")

st.markdown("Testing with valid PDF:")
pdf_viewer(pdf_path, key="valid_pdf")
