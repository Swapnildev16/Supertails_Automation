from test.resources.locators import SideMenuLocators
from core.utilitiesApp.CommonFunctions import CommonFunctions

class SideMenuPage(CommonFunctions):
    def __init__(self, driver):
        super().__init__(driver)

    def open_menu(self):
        self.click(SideMenuLocators.MENU_BUTTON)

    def navigate_to_profile(self):
        self.click(SideMenuLocators.PROFILE_OPTION)

    def navigate_to_orders(self):
        self.click(SideMenuLocators.ORDERS_OPTION)

    def navigate_to_wishlist(self):
        self.click(SideMenuLocators.WISHLIST_OPTION)

    def navigate_to_cart(self):
        self.click(SideMenuLocators.CART_OPTION)

    def navigate_to_settings(self):
        self.click(SideMenuLocators.SETTINGS_OPTION)

    def navigate_to_about_us(self):
        self.click(SideMenuLocators.ABOUT_US_OPTION)

    def logout(self):
        self.click(SideMenuLocators.LOGOUT_OPTION)

    def get_page_header(self):
        return self.get_text(SideMenuLocators.PAGE_HEADER)
