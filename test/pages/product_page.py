from core.utilitiesApp.CommonFunctions import CommonFunctions
from test.resources.locators import ProductLocators

class ProductPage(CommonFunctions):
    def __init__(self, driver):
        super().__init__(driver)

    def add_to_wishlist(self):
        self.click_element(ProductLocators.WISHLIST_ICON)

    def is_pdp_page_displayed(self):
        return self.is_element_present(ProductLocators.PDP_TITLE)
