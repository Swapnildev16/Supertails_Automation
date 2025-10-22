import pytest
from test.pages.pharmacy_page import PharmacyPage

@pytest.mark.usefixtures("appium_driver")
class TestPharmacyFlow:

    def test_open_pharmacy_section(self, appium_driver):
        pharmacy = PharmacyPage(appium_driver)
        pharmacy.open_pharmacy_section()
        assert "Pharmacy" in pharmacy.get_page_header()

    def test_select_medicine_category(self, appium_driver):
        pharmacy = PharmacyPage(appium_driver)
        pharmacy.open_pharmacy_section()
        pharmacy.select_medicine_category()
        assert "Medicine" in pharmacy.get_page_header()
