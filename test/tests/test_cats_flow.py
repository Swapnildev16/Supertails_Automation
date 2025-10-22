import pytest
from test.pages.cats_page import CatsPage

@pytest.mark.usefixtures("appium_driver")
class TestCatsFlow:

    def test_open_cats_section(self, appium_driver):
        cats = CatsPage(appium_driver)
        cats.open_cats_section()
        assert "Cats" in cats.get_page_header()

    def test_select_cat_category(self, appium_driver):
        cats = CatsPage(appium_driver)
        cats.open_cats_section()
        cats.select_cat_category()
        assert "Cat Category" in cats.get_page_header()
