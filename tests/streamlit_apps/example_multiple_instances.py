import os

import streamlit as st

from streamlit_pdf_viewer import pdf_viewer
from tests import ROOT_DIRECTORY

st.subheader("Test PDF Viewer with multiple instances")

pdf_path = os.path.join(ROOT_DIRECTORY, "resources/test.pdf")

col1, col2 = st.columns(2)

with col1:
    st.markdown("Viewer 1: Auto zoom")
    pdf_viewer(pdf_path, width=400, zoom_level=None, key="viewer1")

with col2:
    st.markdown("Viewer 2: Fixed zoom 1.5x")
    pdf_viewer(pdf_path, width=400, zoom_level=1.5, key="viewer2")

st.markdown("Viewer 3: Right alignment")
pdf_viewer(pdf_path, width=400, viewer_align="right", key="viewer3")

st.markdown("Viewer 4: No page separator")
pdf_viewer(pdf_path, width=400, show_page_separator=False, key="viewer4")
