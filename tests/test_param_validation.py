"""Unit tests for pdf_viewer parameter validation logic.

These tests verify the validation in pdf_viewer() without needing
a browser or Streamlit server - they just test that invalid parameters
raise the correct exceptions.
"""
import os
import pytest
from pathlib import Path

from tests import ROOT_DIRECTORY

PDF_PATH = os.path.join(ROOT_DIRECTORY, "resources", "test.pdf")


@pytest.fixture
def pdf_bytes():
    with open(PDF_PATH, "rb") as f:
        return f.read()


class TestWidthValidation:
    def test_width_integer_valid(self, pdf_bytes, monkeypatch):
        """Integer width should be accepted."""
        from streamlit_pdf_viewer import pdf_viewer
        # Mock the component function to avoid needing Streamlit runtime
        import streamlit_pdf_viewer as mod
        monkeypatch.setattr(mod, "_component_func", lambda **kwargs: None)
        pdf_viewer(pdf_bytes, width=700)

    def test_width_percentage_valid(self, pdf_bytes, monkeypatch):
        """Percentage string width should be accepted."""
        from streamlit_pdf_viewer import pdf_viewer
        import streamlit_pdf_viewer as mod
        monkeypatch.setattr(mod, "_component_func", lambda **kwargs: None)
        pdf_viewer(pdf_bytes, width="90%")

    def test_width_digit_string_valid(self, pdf_bytes, monkeypatch):
        """Digit-only string width should be accepted."""
        from streamlit_pdf_viewer import pdf_viewer
        import streamlit_pdf_viewer as mod
        monkeypatch.setattr(mod, "_component_func", lambda **kwargs: None)
        pdf_viewer(pdf_bytes, width="700")

    def test_width_invalid_string_raises(self, pdf_bytes):
        """Non-percentage, non-digit string width should raise ValueError."""
        from streamlit_pdf_viewer import pdf_viewer
        with pytest.raises(ValueError, match="Width must be an integer or a percentage string"):
            pdf_viewer(pdf_bytes, width="abc")

    def test_width_invalid_type_raises(self, pdf_bytes):
        """Non-int, non-string width should raise TypeError."""
        from streamlit_pdf_viewer import pdf_viewer
        with pytest.raises(TypeError, match="Width must be an integer or a string"):
            pdf_viewer(pdf_bytes, width=3.14)


class TestHeightValidation:
    def test_height_none_valid(self, pdf_bytes, monkeypatch):
        """None height should be accepted."""
        from streamlit_pdf_viewer import pdf_viewer
        import streamlit_pdf_viewer as mod
        monkeypatch.setattr(mod, "_component_func", lambda **kwargs: None)
        pdf_viewer(pdf_bytes, height=None)

    def test_height_integer_valid(self, pdf_bytes, monkeypatch):
        """Integer height should be accepted."""
        from streamlit_pdf_viewer import pdf_viewer
        import streamlit_pdf_viewer as mod
        monkeypatch.setattr(mod, "_component_func", lambda **kwargs: None)
        pdf_viewer(pdf_bytes, height=500)

    def test_height_string_raises(self, pdf_bytes):
        """String height should raise TypeError."""
        from streamlit_pdf_viewer import pdf_viewer
        with pytest.raises(TypeError, match="Height must be an integer or None"):
            pdf_viewer(pdf_bytes, height="500")


class TestPagesToRenderValidation:
    def test_pages_to_render_valid(self, pdf_bytes, monkeypatch):
        """List of ints should be accepted."""
        from streamlit_pdf_viewer import pdf_viewer
        import streamlit_pdf_viewer as mod
        monkeypatch.setattr(mod, "_component_func", lambda **kwargs: None)
        pdf_viewer(pdf_bytes, pages_to_render=[1, 2, 3])

    def test_pages_to_render_empty_valid(self, pdf_bytes, monkeypatch):
        """Empty list/tuple should be accepted."""
        from streamlit_pdf_viewer import pdf_viewer
        import streamlit_pdf_viewer as mod
        monkeypatch.setattr(mod, "_component_func", lambda **kwargs: None)
        pdf_viewer(pdf_bytes, pages_to_render=())

    def test_pages_to_render_non_int_raises(self, pdf_bytes):
        """List with non-integer values should raise TypeError."""
        from streamlit_pdf_viewer import pdf_viewer
        with pytest.raises(TypeError, match="pages_to_render must be a list of integers"):
            pdf_viewer(pdf_bytes, pages_to_render=[1, "2", 3])


class TestResolutionBoostValidation:
    def test_resolution_boost_valid(self, pdf_bytes, monkeypatch):
        """Valid resolution boost (1-10) should be accepted."""
        from streamlit_pdf_viewer import pdf_viewer
        import streamlit_pdf_viewer as mod
        monkeypatch.setattr(mod, "_component_func", lambda **kwargs: None)
        pdf_viewer(pdf_bytes, resolution_boost=5)

    def test_resolution_boost_min_valid(self, pdf_bytes, monkeypatch):
        """Resolution boost of 1 should be accepted."""
        from streamlit_pdf_viewer import pdf_viewer
        import streamlit_pdf_viewer as mod
        monkeypatch.setattr(mod, "_component_func", lambda **kwargs: None)
        pdf_viewer(pdf_bytes, resolution_boost=1)

    def test_resolution_boost_max_valid(self, pdf_bytes, monkeypatch):
        """Resolution boost of 10 should be accepted."""
        from streamlit_pdf_viewer import pdf_viewer
        import streamlit_pdf_viewer as mod
        monkeypatch.setattr(mod, "_component_func", lambda **kwargs: None)
        pdf_viewer(pdf_bytes, resolution_boost=10)

    def test_resolution_boost_too_low_raises(self, pdf_bytes):
        """Resolution boost below 1 should raise ValueError."""
        from streamlit_pdf_viewer import pdf_viewer
        with pytest.raises(ValueError, match="resolution_boost must be greater than 1"):
            pdf_viewer(pdf_bytes, resolution_boost=0)

    def test_resolution_boost_too_high_raises(self, pdf_bytes):
        """Resolution boost above 10 should raise ValueError."""
        from streamlit_pdf_viewer import pdf_viewer
        with pytest.raises(ValueError, match="resolution_boost must be lower than 10"):
            pdf_viewer(pdf_bytes, resolution_boost=11)


class TestZoomLevelValidation:
    def test_zoom_level_none_valid(self, pdf_bytes, monkeypatch):
        """None zoom_level should be accepted."""
        from streamlit_pdf_viewer import pdf_viewer
        import streamlit_pdf_viewer as mod
        monkeypatch.setattr(mod, "_component_func", lambda **kwargs: None)
        pdf_viewer(pdf_bytes, zoom_level=None)

    def test_zoom_level_auto_valid(self, pdf_bytes, monkeypatch):
        """'auto' zoom_level should be accepted."""
        from streamlit_pdf_viewer import pdf_viewer
        import streamlit_pdf_viewer as mod
        monkeypatch.setattr(mod, "_component_func", lambda **kwargs: None)
        pdf_viewer(pdf_bytes, zoom_level="auto")

    def test_zoom_level_auto_height_valid(self, pdf_bytes, monkeypatch):
        """'auto-height' zoom_level should be accepted."""
        from streamlit_pdf_viewer import pdf_viewer
        import streamlit_pdf_viewer as mod
        monkeypatch.setattr(mod, "_component_func", lambda **kwargs: None)
        pdf_viewer(pdf_bytes, zoom_level="auto-height")

    def test_zoom_level_float_valid(self, pdf_bytes, monkeypatch):
        """Float zoom_level between 0.1 and 10 should be accepted."""
        from streamlit_pdf_viewer import pdf_viewer
        import streamlit_pdf_viewer as mod
        monkeypatch.setattr(mod, "_component_func", lambda **kwargs: None)
        pdf_viewer(pdf_bytes, zoom_level=1.5)

    def test_zoom_level_float_too_low_raises(self, pdf_bytes):
        """Float zoom_level below 0.1 should raise ValueError."""
        from streamlit_pdf_viewer import pdf_viewer
        with pytest.raises(ValueError, match="zoom_level is a float, it must be between 0.1 and 10"):
            pdf_viewer(pdf_bytes, zoom_level=0.05)

    def test_zoom_level_float_too_high_raises(self, pdf_bytes):
        """Float zoom_level above 10 should raise ValueError."""
        from streamlit_pdf_viewer import pdf_viewer
        with pytest.raises(ValueError, match="zoom_level is a float, it must be between 0.1 and 10"):
            pdf_viewer(pdf_bytes, zoom_level=11.0)

    def test_zoom_level_invalid_string_raises(self, pdf_bytes):
        """Invalid string zoom_level should raise ValueError."""
        from streamlit_pdf_viewer import pdf_viewer
        with pytest.raises(ValueError, match="zoom_level is a string, it must be 'auto' or 'auto-height'"):
            pdf_viewer(pdf_bytes, zoom_level="zoom-in")


class TestViewerAlignValidation:
    def test_viewer_align_center_valid(self, pdf_bytes, monkeypatch):
        from streamlit_pdf_viewer import pdf_viewer
        import streamlit_pdf_viewer as mod
        monkeypatch.setattr(mod, "_component_func", lambda **kwargs: None)
        pdf_viewer(pdf_bytes, viewer_align="center")

    def test_viewer_align_left_valid(self, pdf_bytes, monkeypatch):
        from streamlit_pdf_viewer import pdf_viewer
        import streamlit_pdf_viewer as mod
        monkeypatch.setattr(mod, "_component_func", lambda **kwargs: None)
        pdf_viewer(pdf_bytes, viewer_align="left")

    def test_viewer_align_right_valid(self, pdf_bytes, monkeypatch):
        from streamlit_pdf_viewer import pdf_viewer
        import streamlit_pdf_viewer as mod
        monkeypatch.setattr(mod, "_component_func", lambda **kwargs: None)
        pdf_viewer(pdf_bytes, viewer_align="right")

    def test_viewer_align_invalid_raises(self, pdf_bytes):
        """Invalid viewer_align should raise ValueError."""
        from streamlit_pdf_viewer import pdf_viewer
        with pytest.raises(ValueError, match="viewer_align must be one of"):
            pdf_viewer(pdf_bytes, viewer_align="top")


class TestScrollValidation:
    def test_scroll_to_page_and_annotation_raises(self, pdf_bytes):
        """Using both scroll_to_page and scroll_to_annotation should raise ValueError."""
        from streamlit_pdf_viewer import pdf_viewer
        with pytest.raises(ValueError, match="scroll_to_page and scroll_to_annotation cannot be used together"):
            pdf_viewer(pdf_bytes, scroll_to_page=1, scroll_to_annotation=1)

    def test_scroll_to_page_valid(self, pdf_bytes, monkeypatch):
        from streamlit_pdf_viewer import pdf_viewer
        import streamlit_pdf_viewer as mod
        monkeypatch.setattr(mod, "_component_func", lambda **kwargs: None)
        pdf_viewer(pdf_bytes, scroll_to_page=3)

    def test_scroll_to_annotation_valid(self, pdf_bytes, monkeypatch):
        from streamlit_pdf_viewer import pdf_viewer
        import streamlit_pdf_viewer as mod
        monkeypatch.setattr(mod, "_component_func", lambda **kwargs: None)
        pdf_viewer(pdf_bytes, scroll_to_annotation=2)


class TestAnnotationsValidation:
    def test_annotations_valid_list(self, pdf_bytes, monkeypatch):
        from streamlit_pdf_viewer import pdf_viewer
        import streamlit_pdf_viewer as mod
        monkeypatch.setattr(mod, "_component_func", lambda **kwargs: None)
        pdf_viewer(pdf_bytes, annotations=[{"page": 1, "x": 0, "y": 0, "width": 100, "height": 50}])

    def test_annotations_empty_list_valid(self, pdf_bytes, monkeypatch):
        from streamlit_pdf_viewer import pdf_viewer
        import streamlit_pdf_viewer as mod
        monkeypatch.setattr(mod, "_component_func", lambda **kwargs: None)
        pdf_viewer(pdf_bytes, annotations=[])

    def test_annotations_not_list_raises(self, pdf_bytes):
        """Non-list annotations should raise TypeError."""
        from streamlit_pdf_viewer import pdf_viewer
        with pytest.raises(TypeError, match="annotations must be a list of dictionaries"):
            pdf_viewer(pdf_bytes, annotations="not a list")

    def test_annotations_non_dict_items_raises(self, pdf_bytes):
        """List with non-dict items should raise TypeError."""
        from streamlit_pdf_viewer import pdf_viewer
        with pytest.raises(TypeError, match="annotations must be a list of dictionaries"):
            pdf_viewer(pdf_bytes, annotations=[{"page": 1}, "not a dict"])


class TestInputValidation:
    def test_input_file_path(self, monkeypatch):
        """File path input should work."""
        from streamlit_pdf_viewer import pdf_viewer
        import streamlit_pdf_viewer as mod
        monkeypatch.setattr(mod, "_component_func", lambda **kwargs: None)
        pdf_viewer(PDF_PATH)

    def test_input_path_object(self, monkeypatch):
        """Path object input should work."""
        from streamlit_pdf_viewer import pdf_viewer
        import streamlit_pdf_viewer as mod
        monkeypatch.setattr(mod, "_component_func", lambda **kwargs: None)
        pdf_viewer(Path(PDF_PATH))

    def test_input_bytes(self, pdf_bytes, monkeypatch):
        """Bytes input should work."""
        from streamlit_pdf_viewer import pdf_viewer
        import streamlit_pdf_viewer as mod
        monkeypatch.setattr(mod, "_component_func", lambda **kwargs: None)
        pdf_viewer(pdf_bytes)

    def test_input_nonexistent_file_raises(self):
        """Non-existent file path should raise FileNotFoundError."""
        from streamlit_pdf_viewer import pdf_viewer
        with pytest.raises(FileNotFoundError):
            pdf_viewer("/nonexistent/path/to/file.pdf")
