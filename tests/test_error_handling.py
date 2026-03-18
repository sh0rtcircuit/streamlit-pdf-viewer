import os
from pathlib import Path

import pytest
from playwright.sync_api import Page, expect

from tests import ROOT_DIRECTORY
from tests.e2e_utils import StreamlitRunner

BASIC_EXAMPLE_FILE = os.path.join(ROOT_DIRECTORY, "tests", "streamlit_apps", "example_error_handling.py")


@pytest.fixture(autouse=True, scope="module")
def streamlit_app():
    with StreamlitRunner(Path(BASIC_EXAMPLE_FILE)) as runner:
        yield runner


@pytest.fixture(autouse=True, scope="function")
def go_to_app(page: Page, streamlit_app: StreamlitRunner):
    page.goto(streamlit_app.server_url)
    page.get_by_role("img", name="Running...").is_hidden()


@pytest.mark.error_handling
def test_error_handling_with_invalid_file(page: Page):
    """Test that the PDF viewer handles invalid files gracefully."""
    expect(page.get_by_text("Test PDF Viewer error handling")).to_be_visible()

    # Check that error messages are displayed for invalid files
    expect(page.get_by_text("Testing with non-existent file:")).to_be_visible()
    expect(page.get_by_text("Testing with invalid file type:")).to_be_visible()

    # The valid PDF should still render
    expect(page.get_by_text("Testing with valid PDF:")).to_be_visible()

    # Only the valid PDF should render as an iframe
    iframe_components = page.locator('iframe[title="streamlit_pdf_viewer.streamlit_pdf_viewer"]')
    # At least 1 valid viewer, invalid content may also produce an iframe
    count = iframe_components.count()
    assert count >= 1, "At least one valid PDF viewer should be present"


@pytest.mark.error_handling
def test_error_handling_graceful_degradation(page: Page):
    """Test that the component degrades gracefully when encountering errors."""
    page.wait_for_timeout(2000)

    expect(page.get_by_text("Test PDF Viewer error handling")).to_be_visible()

    # Error messages should be shown for invalid inputs
    error_elements = page.locator('.stAlert')
    assert error_elements.count() >= 1, "Error messages should be displayed"


@pytest.mark.error_handling
def test_valid_pdf_still_renders_after_errors(page: Page):
    """Test that valid PDFs still render even when there are errors with other files."""
    page.wait_for_timeout(3000)

    # The valid PDF iframe should be present and visible
    iframe_components = page.locator('iframe[title="streamlit_pdf_viewer.streamlit_pdf_viewer"]')
    assert iframe_components.count() >= 1

    # Find the last iframe (valid PDF) and check it renders
    last_iframe = page.frame_locator('iframe[title="streamlit_pdf_viewer.streamlit_pdf_viewer"]').last
    pdf_container = last_iframe.locator('div[id="pdfContainer"]')
    expect(pdf_container).to_be_visible()

    pdf_viewer = last_iframe.locator('div[id="pdfViewer"]')
    expect(pdf_viewer).to_be_visible()
