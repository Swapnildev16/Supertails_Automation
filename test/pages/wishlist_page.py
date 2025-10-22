from test.resources.locators import WishlistLocators
from core.utilitiesApp.CommonFunctions import CommonFunctions

class WishlistPage(CommonFunctions):
    def __init__(self, driver):
        super().__init__(driver)

    def open_wishlist(self):
        self.click_element(WishlistLocators.WISHLIST_ICON)

    def is_wishlist_page_displayed(self):
        return self.is_element_present(WishlistLocators.WISHLIST_PAGE_TITLE)

    def get_products(self):
        return self.find_element(WishlistLocators.WISHLIST_PRODUCTS)

    def is_empty_wishlist(self):
        return self.is_element_present(WishlistLocators.EMPTY_TEXT)

    def remove_all_items(self):
       remove_button = self.find_element(WishlistLocators.REMOVE_BUTTON)
       if remove_button:
          remove_button.click() 
        

