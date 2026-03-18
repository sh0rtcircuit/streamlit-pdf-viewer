import os

import streamlit as st

from streamlit_pdf_viewer import pdf_viewer
from tests import ROOT_DIRECTORY

st.subheader("Test PDF Viewer with interactive zoom levels")

pdf_path = os.path.join(ROOT_DIRECTORY, "resources/test.pdf")

st.markdown("Viewer 1: Normal zoom (1.0)")
pdf_viewer(pdf_path, width=500, zoom_level=1.0, key="zoom_normal")

st.markdown("Viewer 2: High zoom (2.0)")
pdf_viewer(pdf_path, width=500, zoom_level=2.0, key="zoom_high")

st.markdown("Viewer 3: Low zoom (0.5)")
pdf_viewer(pdf_path, width=500, zoom_level=0.5, key="zoom_low")
