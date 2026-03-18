import os
from pathlib import Path

import pytest
from playwright.sync_api import Page, expect

from tests import ROOT_DIRECTORY
from tests.e2e_utils import StreamlitRunner

BASIC_EXAMPLE_FILE = os.path.join(ROOT_DIRECTORY, "tests", "streamlit_apps", "example_multiple_instances.py")


@pytest.fixture(autouse=True, scope="module")
def streamlit_app():
    with StreamlitRunner(Path(BASIC_EXAMPLE_FILE)) as runner:
        yield runner


@pytest.fixture(autouse=True, scope="function")
def go_to_app(page: Page, streamlit_app: StreamlitRunner):
    page.goto(streamlit_app.server_url)
    page.get_by_role("img", name="Running...").is_hidden()


@pytest.mark.multiple_instances
def test_multiple_pdf_viewers_render(page: Page):
    """Test that multiple PDF viewer instances render correctly."""
    expect(page.get_by_text("Test PDF Viewer with multiple instances")).to_be_visible()

    iframe_components = page.locator('iframe[title="streamlit_pdf_viewer.streamlit_pdf_viewer"]')
    expect(iframe_components).to_have_count(4)

    for i in range(4):
        expect(iframe_components.nth(i)).to_be_visible()


@pytest.mark.multiple_instances
def test_multiple_pdf_viewers_independent_functionality(page: Page):
    """Test that multiple PDF viewers function independently."""
    iframe_components = page.locator('iframe[title="streamlit_pdf_viewer.streamlit_pdf_viewer"]')
    expect(iframe_components).to_have_count(4)

    for i in range(4):
        iframe_frame = page.frame_locator('iframe[title="streamlit_pdf_viewer.streamlit_pdf_viewer"]').nth(i)

        pdf_container = iframe_frame.locator('div[id="pdfContainer"]')
        expect(pdf_container).to_be_visible()

        pdf_viewer = iframe_frame.locator('div[id="pdfViewer"]')
        expect(pdf_viewer).to_be_visible()


@pytest.mark.multiple_instances
def test_multiple_pdf_viewers_different_configurations(page: Page):
    """Test that multiple PDF viewers with different configurations work correctly."""
    iframe_components = page.locator('iframe[title="streamlit_pdf_viewer.streamlit_pdf_viewer"]')
    expect(iframe_components).to_have_count(4)

    # First two viewers are in columns
    iframe_frame_1 = page.frame_locator('iframe[title="streamlit_pdf_viewer.streamlit_pdf_viewer"]').nth(0)
    iframe_frame_2 = page.frame_locator('iframe[title="streamlit_pdf_viewer.streamlit_pdf_viewer"]').nth(1)

    expect(iframe_frame_1.locator('div[id="pdfContainer"]')).to_be_visible()
    expect(iframe_frame_2.locator('div[id="pdfContainer"]')).to_be_visible()

    # Third viewer (right alignment)
    iframe_frame_3 = page.frame_locator('iframe[title="streamlit_pdf_viewer.streamlit_pdf_viewer"]').nth(2)
    expect(iframe_frame_3.locator('div[id="pdfContainer"]')).to_be_visible()

    # Fourth viewer (with page separator disabled)
    iframe_frame_4 = page.frame_locator('iframe[title="streamlit_pdf_viewer.streamlit_pdf_viewer"]').nth(3)
    expect(iframe_frame_4.locator('div[id="pdfContainer"]')).to_be_visible()


@pytest.mark.performance
@pytest.mark.multiple_instances
def test_multiple_pdf_viewers_performance(page: Page):
    """Test that multiple PDF viewers don't cause performance issues."""
    page.wait_for_timeout(5000)

    iframe_components = page.locator('iframe[title="streamlit_pdf_viewer.streamlit_pdf_viewer"]')
    expect(iframe_components).to_have_count(4)

    for i in range(4):
        iframe_frame = page.frame_locator('iframe[title="streamlit_pdf_viewer.streamlit_pdf_viewer"]').nth(i)

        pdf_viewer = iframe_frame.locator('div[id="pdfViewer"]')
        expect(pdf_viewer).to_be_visible()

        expect(pdf_viewer.locator("canvas").first).to_be_visible()
