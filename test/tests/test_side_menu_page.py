import pytest
from test.pages.side_menu_page import SideMenuPage

@pytest.mark.usefixtures("appium_driver")
class TestSideMenuNavigation:

    def test_open_side_menu(self, appium_driver):
        menu = SideMenuPage(appium_driver)
        menu.open_menu()
        assert menu.get_page_header() is not None, "Side menu should open"

    def test_navigate_to_profile(self, appium_driver):
        menu = SideMenuPage(appium_driver)
        menu.open_menu()
        menu.navigate_to_profile()
        assert "Profile" in menu.get_page_header()

    def test_navigate_to_orders(self, appium_driver):
        menu = SideMenuPage(appium_driver)
        menu.open_menu()
        menu.navigate_to_orders()
        assert "Orders" in menu.get_page_header()

    def test_navigate_to_wishlist(self, appium_driver):
        menu = SideMenuPage(appium_driver)
        menu.open_menu()
        menu.navigate_to_wishlist()
        assert "Wishlist" in menu.get_page_header()

    def test_navigate_to_cart(self, appium_driver):
        menu = SideMenuPage(appium_driver)
        menu.open_menu()
        menu.navigate_to_cart()
        assert "Cart" in menu.get_page_header()

    def test_navigate_to_settings(self, appium_driver):
        menu = SideMenuPage(appium_driver)
        menu.open_menu()
        menu.navigate_to_settings()
        assert "Settings" in menu.get_page_header()

    def test_navigate_to_about_us(self, appium_driver):
        menu = SideMenuPage(appium_driver)
        menu.open_menu()
        menu.navigate_to_about_us()
        assert "About Us" in menu.get_page_header()

    def test_logout(self, appium_driver):
        menu = SideMenuPage(appium_driver)
        menu.open_menu()
        menu.logout()
        assert "Login" in menu.get_page_header()
