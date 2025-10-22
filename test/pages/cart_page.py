from test.resources.locators import CartLocators
from core.utilitiesApp.CommonFunctions import CommonFunctions

class CartPage(CommonFunctions):
    def __init__(self, driver):
        super().__init__(driver)

    def open_cart(self):
        self.click_element(CartLocators.CART_ICON)

    def is_cart_page_displayed(self):
        return self.is_element_present(CartLocators.CART_PAGE_TITLE)

    def get_products(self):
        return self.driver.find_elements(*CartLocators.CART_PRODUCTS)

    def is_empty_cart(self):
        return self.is_element_present(CartLocators.EMPTY_CART_TEXT)

    def continue_shopping(self):
        self.click_element(CartLocators.CONTINUE_SHOPPING)

    def remove_product(self):
        self.click_element(CartLocators.REMOVE_BTN)

    def increase_quantity(self):
        self.click_element(CartLocators.QUANTITY_INCREASE)

    def decrease_quantity(self):
        self.click_element(CartLocators.QUANTITY_DECREASE)
