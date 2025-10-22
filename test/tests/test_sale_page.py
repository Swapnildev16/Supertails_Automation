import pytest
from test.pages.sale_page import SalePage

@pytest.mark.usefixtures("appium_driver")
class TestSaleFlow:

    def test_open_sale_and_add_item(self, appium_driver):
        sale = SalePage(appium_driver)
        sale.open_sale()
        assert sale.verify_sale_banner(), "Sale banner not visible"

        sale.select_first_item()
        sale.add_to_cart()

        header = sale.get_page_header()
        assert "Sale" in header or "Cart" in header, "Navigation failed after adding item"
