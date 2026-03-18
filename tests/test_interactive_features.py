import os
from pathlib import Path

import pytest
from playwright.sync_api import Page, expect

from tests import ROOT_DIRECTORY
from tests.e2e_utils import StreamlitRunner

BASIC_EXAMPLE_FILE = os.path.join(ROOT_DIRECTORY, "tests", "streamlit_apps", "example_interactive_zoom.py")


@pytest.fixture(autouse=True, scope="module")
def streamlit_app():
    with StreamlitRunner(Path(BASIC_EXAMPLE_FILE)) as runner:
        yield runner


@pytest.fixture(autouse=True, scope="function")
def go_to_app(page: Page, streamlit_app: StreamlitRunner):
    page.goto(streamlit_app.server_url)
    page.get_by_role("img", name="Running...").is_hidden()


@pytest.mark.interactive
def test_zoom_controls_visibility(page: Page):
    """Test that zoom controls are visible and functional."""
    expect(page.get_by_text("Test PDF Viewer with interactive zoom levels")).to_be_visible()

    iframe_components = page.locator('iframe[title="streamlit_pdf_viewer.streamlit_pdf_viewer"]')
    expect(iframe_components).to_have_count(3)

    # Check zoom controls on the first viewer
    iframe_frame = page.frame_locator('iframe[title="streamlit_pdf_viewer.streamlit_pdf_viewer"]').nth(0)
    zoom_button = iframe_frame.locator('button.zoom-button')
    expect(zoom_button).to_be_visible()


@pytest.mark.interactive
def test_different_zoom_levels_render(page: Page):
    """Test that different zoom levels render correctly."""
    iframe_components = page.locator('iframe[title="streamlit_pdf_viewer.streamlit_pdf_viewer"]')
    expect(iframe_components).to_have_count(3)

    for i in range(3):
        iframe_frame = page.frame_locator('iframe[title="streamlit_pdf_viewer.streamlit_pdf_viewer"]').nth(i)

        pdf_container = iframe_frame.locator('div[id="pdfContainer"]')
        expect(pdf_container).to_be_visible()

        pdf_viewer = iframe_frame.locator('div[id="pdfViewer"]')
        expect(pdf_viewer).to_be_visible()

        canvas = pdf_viewer.locator("canvas").first
        expect(canvas).to_be_visible()


@pytest.mark.interactive
def test_zoom_level_differences(page: Page):
    """Test that different zoom levels produce visually different results."""
    # Wait for all PDFs to fully render
    page.wait_for_timeout(3000)

    # Get the first viewer (zoom level 1.0)
    iframe_frame_1 = page.frame_locator('iframe[title="streamlit_pdf_viewer.streamlit_pdf_viewer"]').nth(0)
    canvas_1 = iframe_frame_1.locator("canvas").first
    expect(canvas_1).to_be_visible()
    canvas_1_box = canvas_1.bounding_box()

    # Get the second viewer (zoom level 2.0)
    iframe_frame_2 = page.frame_locator('iframe[title="streamlit_pdf_viewer.streamlit_pdf_viewer"]').nth(1)
    canvas_2 = iframe_frame_2.locator("canvas").first
    expect(canvas_2).to_be_visible()
    canvas_2_box = canvas_2.bounding_box()

    # Get the third viewer (zoom level 0.5)
    iframe_frame_3 = page.frame_locator('iframe[title="streamlit_pdf_viewer.streamlit_pdf_viewer"]').nth(2)
    canvas_3 = iframe_frame_3.locator("canvas").first
    expect(canvas_3).to_be_visible()
    canvas_3_box = canvas_3.bounding_box()

    # High zoom (2.0) should produce larger canvas than normal (1.0)
    assert canvas_2_box['width'] > canvas_1_box['width'], "High zoom should produce larger canvas"
    # Low zoom (0.5) should produce smaller canvas than normal (1.0)
    assert canvas_3_box['width'] < canvas_1_box['width'], "Low zoom should produce smaller canvas"


@pytest.mark.interactive
def test_interactive_features_responsiveness(page: Page):
    """Test that interactive features remain responsive."""
    page.wait_for_timeout(3000)

    iframe_components = page.locator('iframe[title="streamlit_pdf_viewer.streamlit_pdf_viewer"]')
    expect(iframe_components).to_have_count(3)

    for i in range(3):
        iframe_frame = page.frame_locator('iframe[title="streamlit_pdf_viewer.streamlit_pdf_viewer"]').nth(i)

        pdf_viewer = iframe_frame.locator('div[id="pdfViewer"]')
        expect(pdf_viewer).to_be_visible()

        canvas = pdf_viewer.locator("canvas").first
        expect(canvas).to_be_visible()

        canvas_box = canvas.bounding_box()
        assert canvas_box['width'] > 0, f"Canvas {i} should have positive width"
        assert canvas_box['height'] > 0, f"Canvas {i} should have positive height"
