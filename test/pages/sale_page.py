from core.utilitiesApp.CommonFunctions import CommonFunctions
from test.resources.locators import SaleLocators

class SalePage(CommonFunctions):
    def __init__(self, driver):
        super().__init__(driver)

    def open_sale(self):
        self.click(SaleLocators.SALE_MENU)

    def verify_sale_banner(self):
        return self.is_displayed(SaleLocators.SALE_BANNER)

    def select_first_item(self):
        self.click(SaleLocators.FIRST_ITEM)

    def add_to_cart(self):
        self.click(SaleLocators.ADD_TO_CART)

    def get_page_header(self):
        return self.get_text(SaleLocators.PAGE_HEADER)
